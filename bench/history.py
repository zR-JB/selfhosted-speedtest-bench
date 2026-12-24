"""Published runs, and host-limited figures corrected for the CPU models GitHub happened to hand out."""

import gzip
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import fmean, median

# The common runner models. Each counts equally in every run.
CPU_MODELS = {
    "Intel(R) Xeon(R) 6975P-C": "Xeon 6975P-C",
    "INTEL(R) XEON(R) PLATINUM 8573C": "Xeon 8573C",
    "AMD EPYC 9V45 96-Core Processor": "EPYC 9V45",
    "AMD EPYC 9V74 80-Core Processor": "EPYC 9V74",
    "AMD EPYC 7763 64-Core Processor": "EPYC 7763",
}


def load_runs(results):
    runs = []
    for folder in Path(results).glob("*-ci-run-*"):
        day, number = re.fullmatch(r"(.+)-ci-run-(\d+)", folder.name).groups()
        if (folder / "provenance.json").exists():
            provenance = json.loads((folder / "provenance.json").read_text())
            hosts = {job["job"]: job["host"] for job in provenance["jobs"]}
            pins = provenance["pins"]
            rows = json.loads(gzip.decompress((folder / "measurements.json.gz").read_bytes()))["runs"]
        else:
            hosts, pins, rows = _load_jobs(folder)
        cells, attempts = defaultdict(list), Counter()
        for row in rows:
            cell = row["scenario"], (row["tool"], row.get("browser"))
            attempts[cell] += 1
            if row["reported"]["outcome"] == "complete":
                cells[cell].append(row)
        runs.append({"id": int(number), "day": day, "cells": cells, "attempts": attempts,
                     "cpus": {job: host["cpu"] for job, host in hosts.items()},
                     "steered": all(host.get("steered") for host in hosts.values()),
                     "version": pins["tools"]["graphite-meter"]["version"]})
    return sorted(runs, key=lambda run: run["id"])


def _load_jobs(folder):
    hosts, rows = {}, []
    for job in sorted(folder.glob("job-*")):
        manifest = json.loads((job / "manifest.json").read_text())
        hosts[job.name], pins = manifest["host"], manifest["pins"]
        probes = {(block["scenario"], block["rep"]): block["noise"]["hashMs"] for block in manifest["blocks"]}
        cutoff = 1.25 * median(probes.values())
        for file in (job / "runs").glob("*.json"):
            row = json.loads(file.read_text()) | {"job": job.name}
            if probes[row["scenario"], row["rep"]] <= cutoff:
                rows.append(row)
    return hosts, pins, rows


def by_vm(run, scenario, client, metric):
    values = defaultdict(list)
    for row in run["cells"][scenario, client]:
        value = metric(row)
        if value is not None and math.isfinite(value):
            values[row["job"]].append(value)
    return {job: median(passes) for job, passes in values.items()}


def gaps(run, scenario, client, field):
    """Difference from iperf3 in % for every test with an iperf3 value from the same machine and pass."""
    base = {(row["job"], row["rep"]): row["reported"].get(field) for row in run["cells"][scenario, ("iperf3", None)]}
    return {(row["job"], row["rep"]): 100 * (row["reported"][field] / reference - 1) for row in run["cells"][scenario, client]
            if row["reported"].get(field) is not None and (reference := base.get((row["job"], row["rep"])))}


def distance(run, scenario, client, field):
    """Median size of those differences. The sign is dropped per test, so that readings above and below do not cancel out."""
    sizes = [abs(gap) for gap in gaps(run, scenario, client, field).values()]
    return median(sizes) if sizes else None


def whole_test(row):
    """Length in s, GB on the link, CPU seconds of browser, server and both, and both per GB. None if any part is missing.
    Runs up to 24.12.2026 stored an unreadable server counter as 0 or as a negative difference."""
    reported, link = row["reported"], row.get("linkBytes") or {}
    start, end, browser, server = reported.get("startedAt"), reported.get("endedAt"), reported.get("browserCpuSeconds"), row.get("serverCpuSeconds")
    if None in (start, end, browser, link.get("down"), link.get("up")) or server is None or server <= 0 or not link["down"] + link["up"]:
        return None
    size = (link["down"] + link["up"]) / 1e9
    return (end - start) / 1000, size, browser, server, browser + server, (browser + server) / size


def whole_test_medians(run, scenario, client):
    """How many tests have every value of `whole_test`, and each value's median over the machines."""
    machines = defaultdict(list)
    for row in run["cells"][scenario, client]:
        if values := whole_test(row):
            machines[row["job"]].append(values)
    typical = [[median(value) for value in zip(*passes)] for passes in machines.values()]
    return sum(map(len, machines.values())), [median(value) for value in zip(*typical)]


def by_cpu(run, scenario, client, metric):
    values = defaultdict(list)
    for job, value in by_vm(run, scenario, client, metric).items():
        values[run["cpus"][job]].append(value)
    return {cpu: median(vms) for cpu, vms in values.items()}


def standardised(runs, scenario, client, metric):
    """Geometric mean over CPU_MODELS for each run. A model the run did not get is filled in from how it compared with
    the run's other models, for the same client and measurement setup, in the remaining runs."""
    models = [{cpu: value for cpu, value in by_cpu(run, scenario, client, metric).items() if cpu in CPU_MODELS} for run in runs]
    logs = [{cpu: math.log(value) for cpu, value in values.items() if value > 0} for values in models]
    result = []
    for run, values, own in zip(runs, models, logs, strict=True):
        if len(own) < len(values):
            result.append(0)  # a stall on one model makes the geometric mean zero
            continue
        filled = dict(own)
        for cpu in CPU_MODELS.keys() - own.keys():
            gaps = [other[cpu] + fmean(own[shared] - other[shared] for shared in own.keys() & other.keys())
                    for peer, other in zip(runs, logs, strict=True)
                    if peer["steered"] == run["steered"] and cpu in other and own.keys() & other.keys()]
            if gaps:
                filled[cpu] = median(gaps)
        result.append(math.exp(fmean(filled.values())) if filled else None)
    return result
