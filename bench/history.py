"""Published runs, and host-limited figures corrected for the CPU models GitHub happened to hand out."""

import gzip
import json
import math
import re
from collections import defaultdict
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
        cells = defaultdict(list)
        for row in rows:
            if row["reported"]["outcome"] == "complete":
                cells[row["scenario"], (row["tool"], row.get("browser"))].append(row)
        runs.append({"id": int(number), "day": day, "cells": cells,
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


def against(run, scenario, client, reference, metric):
    """Median over the run's machines of the difference in % from `reference` on the same machine."""
    own, theirs = (by_vm(run, scenario, each, metric) for each in (client, reference))
    gaps = [100 * (own[job] / theirs[job] - 1) for job in own.keys() & theirs.keys()]
    return median(gaps) if gaps else None


def by_cpu(run, scenario, client, metric):
    values = defaultdict(list)
    for job, value in by_vm(run, scenario, client, metric).items():
        values[run["cpus"][job]].append(value)
    return {cpu: median(vms) for cpu, vms in values.items()}


def standardised(runs, scenario, client, metric):
    """Geometric mean over CPU_MODELS for each run. A model the run did not get is filled in from how it compared with
    the run's other models, for the same client and measurement setup, in the remaining runs."""
    logs = [{cpu: math.log(value) for cpu, value in by_cpu(run, scenario, client, metric).items() if cpu in CPU_MODELS}
            for run in runs]
    result = []
    for run, own in zip(runs, logs, strict=True):
        filled = dict(own)
        for cpu in CPU_MODELS.keys() - own.keys():
            gaps = [other[cpu] + fmean(own[shared] - other[shared] for shared in own.keys() & other.keys())
                    for peer, other in zip(runs, logs, strict=True)
                    if peer["steered"] == run["steered"] and cpu in other and own.keys() & other.keys()]
            if gaps:
                filled[cpu] = median(gaps)
        result.append(math.exp(fmean(filled.values())) if filled else None)
    return result
