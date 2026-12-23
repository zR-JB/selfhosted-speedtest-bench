import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
from argparse import ArgumentParser
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import fmean, median, quantiles
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import charts
import history

NO_LOADED_LATENCY = "graphite-meter-no-loaded-latency"
TERMINAL_NO_LOADED_LATENCY = "graphite-meter-client-no-loaded-latency"
TOOLS = {
    "graphite-meter": "Graphite Meter",
    NO_LOADED_LATENCY: "Graphite Meter without loaded latency",
    "librespeed-go": "LibreSpeed (Go)",
    "librespeed": "LibreSpeed (PHP)",
    "librespeed-rust": "LibreSpeed (Rust)",
    "openspeedtest": "OpenSpeedTest",
    "graphite-meter-client": "Graphite Meter Terminal",
    TERMINAL_NO_LOADED_LATENCY: "Graphite Meter Terminal without loaded latency",
    "librespeed-cli": "LibreSpeed CLI",
    "iperf3": "iperf3 (reference)",
}
TERMINAL = ("graphite-meter-client", TERMINAL_NO_LOADED_LATENCY, "librespeed-cli")
PLAIN = "accuracy-1000"
FAST = "accuracy-10000"
LOSS = "loss-100"
LIGHT_LOSS = "loss-1000"
SLOW = "accuracy-100"
PROXY = "proxy-1000"
FIFO = "bufferbloat-300-30"
UNCAPPED = "unshaped"
DOWNLOAD = "downloadMbit"
UPLOAD = "uploadMbit"
# Seconds of each transfer that count where its speed falls after the start: tools open their connections up to 1.5 s
# apart, which still shows in the rate until second 4, and the shortest transfers end after 6.6 s.
SAME_SECONDS = slice(4, 6)
PAYLOAD_SHARE = 1448 / 1514

parser = ArgumentParser()
parser.add_argument("run")
parser.add_argument("artifacts", type=Path, nargs="?")
parser.add_argument("--rerender", action="store_true", help="Render again when this run already headlines the README")
parser.add_argument("--from-archive", action="store_true", help="Read the published provenance and scalar measurements")
args = parser.parse_args()
run = args.run
if not run.isascii() or not run.isdecimal():
    parser.error("Expected a numeric GitHub Actions run ID")
if args.from_archive == bool(args.artifacts):
    parser.error("Pass either a job artifacts directory or --from-archive")

readme = Path("README.md")
original = readme.read_text()
start = original.index("## Latest GitHub runner results")
end = original.index("<!-- historic-trends-start -->", start) if "<!-- historic-trends-start -->" in original[start:original.index("## What runs", start)] else original.index("## What runs", start)
links = re.findall(r"results/(\d{4}-\d{2}-\d{2})-ci-run-(\d+)", original[start:end])
latest = int(links[0][1]) if links else 0
historical = int(run) < latest
if int(run) <= latest and not args.rerender:
    print("The README already shows this run or a newer one.")
    sys.exit(0)
previous = next((f"results/{day}-ci-run-{number}" for day, number in links if int(number) < int(run)), "")
if args.from_archive or historical:
    archives = list(Path("results").glob(f"*-ci-run-{run}"))
    if len(archives) != 1:
        sys.exit(f"Expected one published report for run {run}")
    report = archives[0]
    document = (report / "README.md").read_text()
    prior = re.search(r"\[Previous report\]\(\.\./(\d{4}-\d{2}-\d{2}-ci-run-\d+)\)", document)
    previous = f"results/{prior[1]}" if prior else ""
if args.from_archive:
    provenance = json.loads((report / "provenance.json").read_text())
    if provenance["runId"] != run:
        sys.exit(f"Archive run ID differs from {run}")
    summary = document.split("<!-- pooled-pass-tables -->\n", 1)[1]
    archive = gzip.decompress((report / "measurements.json.gz").read_bytes())
    if hashlib.sha256(archive).hexdigest() != provenance["measurementsSha256"]:
        sys.exit("Measurements archive does not match provenance")
else:
    jobs = sorted(args.artifacts.glob("job-*"))
    if len(jobs) != 15:
        sys.exit("Expected artifacts for all 15 benchmark jobs")
    manifests = [json.loads((job / "manifest.json").read_text()) for job in jobs]
    revision, pins = (manifests[0][key] for key in ("bench", "pins"))
    if not re.fullmatch(r"[a-f0-9]{7,40}", revision):
        sys.exit("Missing benchmark source revision")
    source = subprocess.check_output(["git", "rev-parse", "--verify", f"{revision}^{{commit}}"], text=True).strip()
    source_scenarios = subprocess.check_output(["git", "show", f"{source}:scenarios.json"], text=True)
    scenario_defs = json.loads(source_scenarios)
    scenario_ids = {s["id"] for s in scenario_defs}
    for job, manifest in zip(jobs, manifests, strict=True):
        planned = set(manifest["scenarios"])
        blocks = manifest["blocks"]
        expected = {(scenario, rep) for scenario in planned for rep in (1, 2)}
        if (manifest["reps"] != 2 or planned | set(manifest["skipped"]) != scenario_ids
                or len(blocks) != len(expected) or {(b["scenario"], b["rep"]) for b in blocks} != expected):
            print("The run did not cover the full two-pass benchmark. Skipping publication.")
            sys.exit(0)
        expected_files = {f"{block['scenario']}-{block['rep']}-{tool}-{browser if browser != 'null' else 'cli'}.json"
                          for block in blocks for tool, browser in map(lambda item: item.split("/"), block["order"])}
        if {file.name for file in (job / "runs").glob("*.json")} != expected_files:
            sys.exit(f"Missing measurements in {job.name}")
        if manifest["pins"] != pins or manifest["bench"] != revision:
            sys.exit("Benchmark jobs used different pins or source revisions")
    provenance = {
        "runId": run,
        "benchmarkRevision": source,
        "pins": pins,
        "scenarios": scenario_defs,
        "jobs": [{"job": job.name,
                  **{key: manifest[key] for key in ("host", "seed", "startedAt", "endedAt", "reps", "skipped")},
                  "blocks": [{key: block[key] for key in ("scenario", "rep", "order", "noise", "noiseAfter", "startedAt", "endedAt", "baseRttMs") if key in block}
                             for block in manifest["blocks"]]}
                 for job, manifest in zip(jobs, manifests, strict=True)],
    }
    with TemporaryDirectory() as temporary:
        data = Path(temporary) / "measurements.json"
        scenario_file = Path(temporary) / "scenarios.json"
        scenario_file.write_text(source_scenarios)
        env = {**os.environ, "SB_SCENARIOS": str(scenario_file)}
        summary = subprocess.check_output(
            ["node", "bench/summarize.js", *jobs], text=True, env={**env, "SB_REPORT_DATA": str(data)}
        )
        phases = subprocess.check_output(["node", "bench/phases.js", *jobs], text=True, env=env)
        archive = data.read_bytes()
    provenance["measurementsSha256"] = hashlib.sha256(archive).hexdigest()

source, pins, jobs = (provenance[key] for key in ("benchmarkRevision", "pins", "jobs"))
scenarios = {s["id"]: s for s in provenance["scenarios"]}
date = min(datetime.fromisoformat(job["startedAt"]) for job in jobs).date().isoformat()
report_date = datetime.fromisoformat(date).strftime("%d.%m.%Y")
releases = pins["tools"] | pins["clients"]
BROWSER = tuple(tool for tool in TOOLS if tool in pins["tools"])
CHROME = [(tool, "chrome") for tool in BROWSER]
FIREFOX = [(tool, "firefox") for tool in BROWSER]
NATIVE = [(tool, None) for tool in TERMINAL if tool in pins["clients"]]
REFERENCE = ("iperf3", None)
CLIENTS = [*CHROME, *NATIVE, REFERENCE]
reference_versions = {job["host"].get("iperf3") for job in jobs}
reference_version = "Unrecorded" if None in reference_versions else ", ".join(sorted(reference_versions))
report = Path(f"results/{date}-ci-run-{run}")
repo = "https://github.com/zR-JB/selfhosted-speedtest-bench"
run_url = f"{repo}/actions/runs/{run}"
report.mkdir(exist_ok=True)
if not args.from_archive:
    (report / "provenance.json").write_text(json.dumps(provenance, separators=(",", ":"), ensure_ascii=False) + "\n")
    (report / "measurements.json.gz").write_bytes(gzip.compress(archive, compresslevel=9, mtime=0))
    (report / "server-cpu.md").write_text(
        f"# Server CPU by phase, {report_date}\n\n[Full benchmark report and tested versions](README.md)\n\n"
        "These tables pool retained passes. The overview gives each VM equal weight.\n\n" + phases.split("\n\n", 1)[1]
    )
published = history.load_runs("results")
position = [entry["id"] for entry in published].index(int(run))
this = published[position]
measurements = json.loads(archive)
runs, noisy = measurements["runs"], measurements["noisy"]
completed = [row for row in runs if row["reported"]["outcome"] == "complete"]
groups = this["cells"]
baseline = {(row["scenario"], row["job"], row["rep"]): row for row in completed if row["tool"] == "iperf3"}
measured = [row for row in completed if row["scenario"] in (PLAIN, FAST, LOSS, FIFO, UNCAPPED)]
if not measured:
    sys.exit("No completed measurements for the overview comparisons")


def same_pass(row):
    return row["job"], row["rep"]


def paired(row, field):
    ref = baseline.get((row["scenario"], *same_pass(row)))
    value = row["reported"].get(field)
    base = ref["reported"].get(field) if ref else None
    return 100 * (value / base - 1) if value is not None and base is not None and base > 0 else None


def by_vm(scenario, client, metric):
    return history.by_vm(this, scenario, client, metric)


def measure(scenario, client, metric):
    return list(by_vm(scenario, client, metric).values())


def corrected(scenario, client, metric):
    return history.standardised(published, scenario, client, metric)[position]


def spread(values):
    if len(values) == 1:
        return (values[0],) * 3
    low, center, high = quantiles(values, n=4, method="inclusive")
    return center, low, high


def point(values):
    return median(values) if values else None


def number(value, digits=1, signed=False):
    if value is None:
        return "—"
    value = round(value, digits) or 0
    return f"{value:{'+' if signed and value else ''},.{digits}f}"


def rate(field, divisor=1):
    return lambda row: row["reported"][field] / divisor if field in row["reported"] else None


def phase_cpu(direction):
    def per_gb(row):
        phase = row.get("serverPhases", {}).get(direction, {})
        return phase["cpuSeconds"] * 1e9 / phase["bytes"] if phase.get("bytes") else None
    return per_gb


def phase_seconds(direction):
    def duration(row):
        ms = row["serverPhases"][direction].get("milliseconds")
        return ms / 1000 if ms is not None else None
    return duration


def peak_memory(row):
    peak = row.get("serverMemoryPeakBytes")
    return peak / 1e6 if peak is not None else None


def total_server_cpu(row):
    return row.get("serverCpuSeconds")


def client_cpu(row):
    cpu = row["reported"].get("browserCpuSeconds")
    if cpu is None:
        cpu = row["reported"].get("clientCpuSeconds")
    link = sum(row["linkBytes"].values())
    return cpu * 1e9 / link if cpu is not None and link else None


def server_rx(row):
    phase = row["serverPhases"]["up"]
    byte_count, ms = phase.get("directionBytes"), phase.get("milliseconds")
    return byte_count * 0.008 / ms if byte_count is not None and ms else None


def same_seconds(direction, divisor=1):
    def payload_rate(row):
        seconds = row.get("serverPhases", {}).get(direction, {}).get("secondBytes", [])[SAME_SECONDS]
        if len(seconds) < SAME_SECONDS.stop - SAME_SECONDS.start:
            return None
        # With offloads the counters see one header for many packets.
        share = 1 if scenarios[row["scenario"]].get("offloads") else PAYLOAD_SHARE
        return fmean(seconds) * 8e-6 * share / divisor
    return payload_rate


def unsteady(scenario, client, field):
    """The speed falls during a transfer, so a reported rate depends on the seconds a tool counts."""
    return bool(scenarios[scenario]["lossPct"]) or (scenario, client[1], field) == (UNCAPPED, "firefox", DOWNLOAD)


def whole_transfer(direction):
    def payload_rate(row):
        phase = row["serverPhases"][direction]
        return phase["directionBytes"] * 0.008 / phase["milliseconds"] * PAYLOAD_SHARE if phase.get("milliseconds") else None
    return payload_rate


def off_whole_transfer(direction, field):
    average = whole_transfer(direction)
    def difference(row):
        carried = average(row)
        return 100 * (row["reported"][field] / carried - 1) if carried and field in row["reported"] else None
    return difference


def idle_delta(row):
    reported = row["reported"].get("idleLatencyMs")
    return reported - row["baseRttMs"] if reported is not None and "baseRttMs" in row else None


def fifo_latency(direction):
    def expected(row):
        queue = row["queues"][direction].get("medianQueueMs")
        return row["baseRttMs"] + queue if queue is not None and "baseRttMs" in row else None
    return expected


def loaded_delta(field, direction):
    expected = fifo_latency(direction)
    def difference(row):
        value = row["reported"].get(field)
        estimate = expected(row)
        return value - estimate if value is not None and estimate is not None else None
    return difference


def above_reference(scenario, client):
    values = [delta for row in groups[scenario, client] if (delta := paired(row, UPLOAD)) is not None]
    return (sum(value > 0 for value in values), len(values)) if values and client != REFERENCE else None


def table(headers, rows):
    heading = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---", *(["---:"] * (len(headers) - 1))]) + " |"]
    return "\n".join([*heading, *("| " + " | ".join(row) + " |" for row in rows)])


def client_name(client):
    tool, browser = client
    return TOOLS[tool] + (f" · {browser.capitalize()}" if browser else "")


def latest_value(scenario, client, metric, digits=1, signed=False):
    return number(point(measure(scenario, client, metric)), digits, signed)


def rate_pair(scenario, client, divisor, digits):
    return " / ".join(latest_value(scenario, client, rate(field, divisor), digits) for field in (DOWNLOAD, UPLOAD))


def picture(stem, alt):
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{stem}-dark.png">\n'
            f'  <img src="{stem}-light.png" alt="{alt}" width="700">\n</picture>')


def case_link(scenario):
    heading = re.sub(r"[^\w -]", "", scenarios[scenario]["title"].lower()).replace(" ", "-")
    return f"#{heading}"


def difference_in_minutes(row):
    ref = baseline.get((row["scenario"], row["job"], row["rep"]))
    started = row["reported"].get("startedAt")
    reference_start = ref["reported"].get("startedAt") if ref else None
    return abs(started - reference_start) / 60000 if started and reference_start else None


def paired_vms(scenario, client, other, metric):
    baseline = {same_pass(row): metric(row) for row in groups[scenario, other]}
    deltas = defaultdict(list)
    for row in groups[scenario, client]:
        value, reference = metric(row), baseline.get(same_pass(row))
        if value is not None and reference is not None:
            deltas[row["job"]].append(value - reference)
    return {job: median(values) for job, values in deltas.items()}


def results_range(scenario, clients, metric, digits=1, signed=False):
    values = [point(measure(scenario, client, metric)) for client in clients]
    if any(value is None for value in values):
        return "—"
    low, high = (number(value, digits, signed) for value in (min(values), max(values)))
    if signed:
        return f"{low} to {high} %" if low != high else f"{low} %"
    return low if low == high else f"{low}–{high}"


def leaders(values, digits, preference):
    if preference is None:
        return set()
    if preference == "closest":
        scores = {client: abs(round(value, digits)) for client, value in values.items()}
    else:
        direction = -1 if preference == "highest" else 1
        scores = {client: direction * round(value, digits) for client, value in values.items()}
    best = min(scores.values(), default=None)
    return {client for client, value in scores.items() if value == best}


resource_metrics = [
    ("Server CPU during download at 1 Gbit/s", "download-cpu", "CPU seconds per GB (lower is better)", phase_cpu("down"), 3, DOWNLOAD),
    ("Server CPU during upload at 1 Gbit/s", "upload-cpu", "CPU seconds per GB (lower is better)", phase_cpu("up"), 3, UPLOAD),
    ("Peak server memory at 1 Gbit/s", "peak-memory", "Peak container memory (MB, lower is better)", peak_memory, 1, None),
]

def group_leaders(values, digits, preference):
    return set().union(*(leaders({client: values[client] for client in group if values.get(client) is not None},
                                 digits, preference) for group in (CHROME, FIREFOX, NATIVE)))


def ranked_values(clients, scenario, metric, digits, preference, unranked=frozenset()):
    values = {client: point(measure(scenario, client, metric)) for client in clients}
    best = group_leaders(values, digits, preference) - unranked
    return {client: f"**{number(value, digits)}**" if client in best else number(value, digits)
            for client, value in values.items()}


def ranked_rates(clients, scenario, divisor, digits):
    down, up = (ranked_values(clients, scenario, rate(field, divisor), digits, "highest",
                              {client for client in clients if unsteady(scenario, client, field)}) for field in (DOWNLOAD, UPLOAD))
    return {client: f"{down[client]} / {up[client]}" for client in clients}


version_rows = [[TOOLS[tool], releases[tool]["version"]] for tool in TOOLS if tool in releases]
version_rows += [[browser.capitalize(), pin["version"]] for browser, pin in pins["browsers"].items()]
version_rows.append([TOOLS[REFERENCE[0]], reference_version])
tool_versions = table(["Tested release", "Version"], version_rows)
shape_rates = [ranked_rates(CLIENTS, scenario, divisor, digits)
               for scenario, divisor, digits in ((PLAIN, 1, 1), (FAST, 1000, 2), (LOSS, 1, 1))]
shape_rows = [[client_name(client), *(rates[client] for rates in shape_rates)] for client in CLIENTS]
shape_table = table(["Tool or client", "1 Gbit/s (Mbit/s)", "10 Gbit/s (Gbit/s)", "1% loss (Mbit/s)"], shape_rows)
all_clients = [*CHROME, *FIREFOX, *NATIVE, REFERENCE]
uncapped_rates = ranked_rates(all_clients, UNCAPPED, 1000, 1)
uncapped_table = table(
    ["Tool or client", "Median down / up (Gbit/s)", "Max down / up (Gbit/s)", "Client CPU (s/GB)"],
    [[client_name(client), uncapped_rates[client],
      " / ".join(number(max((row["reported"][field] / 1000 for row in groups[UNCAPPED, client]
                             if field in row["reported"]), default=None)) for field in (DOWNLOAD, UPLOAD)),
      latest_value(UNCAPPED, client, client_cpu, 2)]
     for client in all_clients],
)
resource_headers = ["Tool or client", "Down / up (Mbit/s)", "Down CPU (s/GB)", "Up CPU (s/GB)", "Peak RAM (MB)"]
resource_clients = [*CLIENTS, *FIREFOX]
resource_rankings = [ranked_values(resource_clients, PLAIN, metric, digits, "lowest")
                     for _, _, _, metric, digits, _ in resource_metrics]
resource_rows = [[client_name(client), rate_pair(PLAIN, client, 1, 1),
                  *(ranking[client] for ranking in resource_rankings)]
                 for client in resource_clients]
resource_table = table(resource_headers, resource_rows)

absolute_cpu = table(
    ["Tool or client", "Down / up time (s)", "Download (CPU s)", "Upload (CPU s)", "Test total (CPU s)"],
    [[client_name(client),
      " / ".join(latest_value(PLAIN, client, phase_seconds(direction), 1) for direction in ("down", "up")),
      *(latest_value(PLAIN, client, lambda row, d=direction: row["serverPhases"][d].get("cpuSeconds"), 2)
        for direction in ("down", "up")),
      latest_value(PLAIN, client, total_server_cpu, 2)]
     for client in [*CLIENTS, *FIREFOX]],
)

def interval_label(values, digits=1, signed=False, bold=False):
    if not values:
        return "—"
    center, low, high = spread(values)
    center_text = number(center, digits, signed)
    if bold:
        center_text = f"**{center_text}**"
    return f"{center_text} [{number(low, digits, signed)}, {number(high, digits, signed)}] (n={len(values)})"


start_gaps = [gap for client in [*CHROME, *FIREFOX, *NATIVE] for row in groups[PLAIN, client]
              if (gap := difference_in_minutes(row)) is not None]
match_timing = ""
if start_gaps:
    match_timing = (f"Tests ran sequentially. App and iperf3 start times were a median of "
                    f"{number(median(start_gaps))} minutes apart (maximum {number(max(start_gaps))}).")
agreement_clients = [*CHROME, *FIREFOX, *NATIVE]
agreement_metrics = [lambda row, field=field: paired(row, field) for field in (DOWNLOAD, UPLOAD)]
agreement_leaders = [group_leaders({client: point(measure(PLAIN, client, metric)) for client in agreement_clients},
                                   1, "closest") for metric in agreement_metrics]
agreement_table = table(
    ["Tool or client", "Download difference (%)", "Upload difference (%)"],
    [[client_name(client), *(interval_label(measure(PLAIN, client, metric), signed=True, bold=client in best)
                             for metric, best in zip(agreement_metrics, agreement_leaders, strict=True))]
     for client in agreement_clients],
)
fast_upload_table = table(
    ["Tool or client", "Upload (Gbit/s)", "Paired difference from iperf3 (%)"],
    [[client_name(client), interval_label(measure(FAST, client, rate(UPLOAD, 1000)), 2),
      interval_label(measure(FAST, client, lambda row: paired(row, UPLOAD)), signed=True)
      if client != REFERENCE else "—"]
     for client in [*CHROME, *FIREFOX, *NATIVE, REFERENCE]],
)
idle_table = table(
    ["Tool or client", "20 ms path", "40 ms path", "160 ms path"],
    [[client_name(client), *(interval_label(measure(scenario, client, idle_delta), signed=True)
                             for scenario in (PLAIN, LOSS, "long-300"))]
     for client in [*CHROME, *FIREFOX, *NATIVE]],
)
loaded_fields = (("loadedLatencyDownMs", "down"), ("loadedLatencyUpMs", "up"))
loaded_clients = [client for client in [*CHROME, *FIREFOX, *NATIVE] if client[0].startswith("graphite-meter")]
fifo_table = table(
    ["Tool or client", "During download (ms)", "During upload (ms)"],
    [[client_name(client), *(
        f"{latest_value(FIFO, client, rate(field))} / {latest_value(FIFO, client, fifo_latency(direction))}"
        for field, direction in loaded_fields
    )] for client in loaded_clients],
)


fifo_deltas = table(
    ["Tool or client", "During download (ms)", "During upload (ms)"],
    [[client_name(client), *(interval_label(measure(FIFO, client, loaded_delta(field, direction)), signed=True)
                             for field, direction in loaded_fields)]
     for client in loaded_clients],
)


def shaper_upload(row):
    return row["queues"]["up"].get("medianOwnLinkMbit")


def upload_row(scenario, client):
    cells = [client_name(client), latest_value(scenario, client, rate(UPLOAD)), latest_value(scenario, client, shaper_upload)]
    if receiver_available[scenario]:
        cells.append(interval_label(measure(scenario, client, server_rx)))
    passes = above_reference(scenario, client)
    return [*cells, f"{passes[0]}/{passes[1]}" if passes else "—"]


def upload_check(scenario, clients):
    headers = ["Tool or client", "App rate", "Shaper"]
    if receiver_available[scenario]:
        headers.append("Server RX")
    return table([*headers, "Above iperf3"], [upload_row(scenario, client) for client in clients])


receiver_cases = [(PLAIN, "1 Gbit/s path"), (FIFO, "30 Mbit/s upload, deep FIFO")]
receiver_available = {scenario: any(server_rx(row) is not None for row in completed if row["scenario"] == scenario)
                      for scenario, _ in receiver_cases}
receiver_method = """All rates are in Mbit/s. The shaper reports the median over busy intervals, includes protocol
overhead and can show rates above the configured limit even for iperf3. “Above iperf3” counts passes
where the tool reported a higher rate than the same-VM, same-pass iperf3 receiver. Each VM runs
its two passes sequentially. The separate receiver smoke used the 1 Gbit/s path only."""
if any(receiver_available.values()):
    receiver_method += """
Server RX averages traffic during sustained upload intervals and shows the median, middle 50% and
number of VMs when available. Like the shaper, it includes protocol overhead and uses a separate
timing window. A payload accounting check would require matching bytes and timing to the app."""
else:
    receiver_method += """
This run predates passive server-interface timing. A payload accounting check would require
receiver payload bytes over the app’s reporting window."""
bench_count = (f"**{len(completed):,}/{len(runs):,}** retained runs completed across **{len(jobs)} runner jobs** "
               f"({noisy:,} runs excluded by the busy-host rule).")
skipped_by_all = set.intersection(*(set(job["skipped"]) for job in jobs))
cpu_skips = [s for s in scenarios.values()
             if s["id"] in skipped_by_all and s.get("minHostCpus") and s["downMbit"] is not None]
runner_scope = ""
if cpu_skips:
    speeds = " and ".join(f"{s['downMbit'] / 1000:g}" for s in cpu_skips)
    ceilings = ", ".join(str(count) for count in sorted({s["minHostCpus"] for s in cpu_skips}))
    hosts = ", ".join(str(count) for count in sorted({job["host"]["cpus"] for job in jobs}))
    runner_scope = (f"The {speeds} Gbit/s shaped scenarios are skipped on these {hosts}-vCPU runners. "
                    f"They require {ceilings}+ CPUs.")
vm_method = """Each machine counts once, with the median of up to two passes. The tables show plain medians across this run's
machines, so speeds above 1 Gbit/s and CPU figures shift with the CPUs a run was given. Use
[Figures by runner CPU](#figures-by-runner-cpu) to compare runs."""
latency_method = """The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference."""
uncapped_method = """Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand."""
has_native_client_cpu = any(
    row["reported"].get("clientCpuSeconds") is not None
    for client in [*NATIVE, REFERENCE] for row in groups[UNCAPPED, client]
)
resource_method = (
    "Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), "
    "or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. "
    + (
        "Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB."
        if has_native_client_cpu
        else "Client CPU measures the browser process tree per shaper GB; native client cgroup CPU was not yet collected in this run."
    )
)

gm_browser = ("graphite-meter", "chrome")
gm_terminal = ("graphite-meter-client", None)
ls_terminal = ("librespeed-cli", None)
browser_fast_deltas = list(paired_vms(FAST, gm_browser, ("openspeedtest", "chrome"), rate(UPLOAD, 1000)).values())
browser_fast_comparison = ""
if browser_fast_deltas:
    center, low, high = spread(browser_fast_deltas)
    above = sum(value > 0 for value in browser_fast_deltas)
    browser_fast_comparison = (
        f"Graphite Meter’s same-pass upload difference from OpenSpeedTest in Chrome was "
        f"**{number(center, 2, True)} Gbit/s** (middle 50% {number(low, 2, True)} to {number(high, 2, True)}). "
        f"Graphite Meter reported more on **{above}/{len(browser_fast_deltas)} matched VMs**."
    )
native_difference = paired_vms(UNCAPPED, gm_terminal, REFERENCE, rate(UPLOAD))
native_comparison = ""
if native_difference:
    above = sum(value > 0 for value in native_difference.values())
    native_comparison = (f"Graphite Meter Terminal had a higher upload rate than iperf3 on "
                         f"**{above} of {len(native_difference)} VMs** after matching passes.")
by_host = defaultdict(list)
provider_differences = defaultdict(list)
for job in jobs:
    host = job["host"]
    by_host[host["cpu"], host["kernel"]].append(job["job"])
    provider = "Azure-kernel" if host["kernel"].endswith("-azure") else "AWS-kernel" if host["kernel"].endswith("-aws") else "other"
    if job["job"] in native_difference:
        provider_differences[provider].append(native_difference[job["job"]])
if len(provider_differences) > 1:
    split = ", ".join(f"{sum(value > 0 for value in values)}/{len(values)} on {provider} VMs"
                      for provider, values in sorted(provider_differences.items()))
    native_comparison += f" The split was {split}."
hardware_rows = []
for (cpu, kernel), labels in sorted(by_host.items()):
    upload = []
    for client in [*NATIVE, REFERENCE]:
        values = by_vm(UNCAPPED, client, rate(UPLOAD, 1000))
        upload.append(number(point([values[job] for job in labels if job in values])))
    differences = [native_difference[job] for job in labels if job in native_difference]
    hardware_rows.append([f"{cpu} ({kernel})", str(len(labels)), *upload,
                          f"{sum(value > 0 for value in differences)}/{len(differences)}" if differences else "—"])
hardware_table = table(
    ["CPU and kernel", "VMs", *(client_name(client) for client in NATIVE), "iperf3", "GM above iperf3"],
    hardware_rows,
)
probes_comparison = ""
if NO_LOADED_LATENCY in releases or TERMINAL_NO_LOADED_LATENCY in releases:
    probe_metrics = [
        ("Download (Mbit/s)", rate(DOWNLOAD), 1),
        ("Upload (Mbit/s)", rate(UPLOAD), 1),
        ("Download server CPU (s/GB)", phase_cpu("down"), 3),
        ("Upload server CPU (s/GB)", phase_cpu("up"), 3),
        ("Total server CPU (s)", total_server_cpu, 2),
    ]
    probe_cases = [("1 Gbit/s", PLAIN, browser.capitalize(), (NO_LOADED_LATENCY, browser), ("graphite-meter", browser))
                   for browser in ("chrome", "firefox") if NO_LOADED_LATENCY in releases]
    if TERMINAL_NO_LOADED_LATENCY in releases:
        probe_cases.extend((path, scenario, "Terminal", (TERMINAL_NO_LOADED_LATENCY, None), gm_terminal)
                           for path, scenario in (("1 Gbit/s", PLAIN), ("10 Gbit/s", FAST), ("Unshaped", UNCAPPED)))
    probe_rows = [
        [path, label, *(interval_label(list(paired_vms(scenario, variant, default, metric).values()),
                                               digits, signed=True)
                                 for _, metric, digits in probe_metrics)]
        for path, scenario, label, variant, default in probe_cases
    ]
    probes_comparison = (
        "### Graphite Meter without loaded latency\n\n"
        "Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. "
        "The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, "
        "summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.\n\n"
        + table(["Path", "Client", *(label for label, _, _ in probe_metrics)], probe_rows) + "\n\n"
    )

DEFAULTS = {tool: TOOLS[tool] for tool in ("graphite-meter", "librespeed-go", "librespeed", "librespeed-rust", "openspeedtest")
            if tool in pins["tools"]}
WITH_REFERENCE = DEFAULTS | {"iperf3": "iperf3 (reference)"}
LOSS_CLIENTS = [(tool, "chrome") for tool in DEFAULTS] + [REFERENCE]
timed = all(measure(*case) for case in (
    *((scenario, client, same_seconds(direction))
      for scenario in (LIGHT_LOSS, LOSS) for client in LOSS_CLIENTS for direction in ("down", "up")),
    *((UNCAPPED, (tool, "firefox"), same_seconds("down")) for tool in DEFAULTS)))
SECONDS = f"second {SAME_SECONDS.start} to {SAME_SECONDS.stop}"


def loss_table(scenario, digits):
    metrics = [
        *([("Same seconds", same_seconds, digits, "highest")] if timed else []),
        ("Reported by the tool", lambda direction: rate({"down": DOWNLOAD, "up": UPLOAD}[direction]), digits, None),
        ("Whole transfer", whole_transfer, digits, None),
        ("Length (s)", phase_seconds, 1, None),
    ]
    columns = [[ranked_values(LOSS_CLIENTS, scenario, metric(direction), places, preference) for direction in ("down", "up")]
               for _, metric, places, preference in metrics]
    gaps = [off_whole_transfer("down", DOWNLOAD), off_whole_transfer("up", UPLOAD)]
    return table(
        ["Download / upload, Mbit/s", *(heading for heading, *_ in metrics), "Reported against whole transfer (%)"],
        [[TOOLS[client[0]], *(f"{down[client]} / {up[client]}" for down, up in columns),
          " / ".join(latest_value(scenario, client, gap, 0, signed=True) for gap in gaps)] for client in LOSS_CLIENTS],
    )


loss_reason = """A lost packet makes the sender slow down, so on these lines a transfer starts fast and gets slower for about four
seconds. Each test runs for its own length, opens its connections at its own times and leaves out its own part of the start. The
speed it reports therefore depends on that timing, not only on the server."""
loss_text = (f"""{loss_reason} The charts show what crossed the line from {SECONDS} of every transfer instead,
measured by the bench in the same way for every tool ("Same seconds" in the tables)."""
             if timed else
             f"""**These results are not a ranking.** {loss_reason} This run did not record what crossed the line in each second, so no
test is marked as best, for downloads or for uploads. Later runs record it and compare the same seconds of every transfer.""")
loss_text += """ Tests that open more
connections usually get more through on such a line, whatever the server.

"Whole transfer" is the average speed on the line from start to end, measured by the bench without packet headers. A tool that
leaves out the fast start reports less than that."""
firefox_text = "Downloads in Firefox can start fast and get slower after a few seconds, and each test counts different seconds. " + (
    f"The chart therefore shows what crossed the line from {SECONDS} of every download. The uploads are the reported speeds." if timed else
    "This run did not record what crossed the line in each second, so it does not rank them.")
loss_tables = "\n\n".join(f"**{title}**\n\n{loss_table(scenario, digits)}" for title, scenario, digits in (
    ("0.1 % of packets lost, 1 Gbit/s line, Chrome", LIGHT_LOSS, 0), ("1 % of packets lost, 100 Mbit/s line, Chrome", LOSS, 1)))

summary_heading = "\n\n".join([
    "### Shaped throughput",
    "Download / upload medians. Browser rows use Chrome. The loss test uses a 100 Mbit/s link, "
    "1% loss in each direction and 40 ms RTT. Its reported rates are not a ranking, see "
    "[Lines that lose packets](#lines-that-lose-packets).",
    shape_table,
    "### Lines that lose packets",
    loss_text,
    loss_tables,
    "### 10 Gbit/s upload spread",
    "Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched "
    "same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.",
    browser_fast_comparison,
    fast_upload_table,
    "### Matched 1 Gbit/s agreement",
    "Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median "
    "[25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. " + match_timing,
    agreement_table,
    "### Unshaped throughput and client CPU",
    uncapped_method + "\n" + firefox_text + "\n" + "Each maximum is the fastest retained pass in that direction. "
    "The two maxima can come from different passes. Client CPU divides browser process-tree CPU "
    "(browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.",
    uncapped_table,
    "#### Unshaped native upload by runner hardware",
    "Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. "
    "CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.",
    native_comparison,
    hardware_table,
    "### Server resources at 1 Gbit/s",
    resource_method,
    resource_table,
    "Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.",
    absolute_cpu,
    *([probes_comparison.rstrip()] if probes_comparison else []),
    "### Upload counter checks",
    receiver_method,
    *(f"**{title}**\n\n{upload_check(scenario, [*CHROME, *FIREFOX, *NATIVE, REFERENCE])}"
      for scenario, title in receiver_cases),
    "### Idle latency against ICMP",
    latency_method + "\n" + "Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.",
    idle_table,
    "### Latency under load on a FIFO",
    "Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.",
    fifo_table,
    "Paired app minus queue estimate in ms, summarized within VMs, then across VMs.",
    fifo_deltas,
])

COMMAND_LINE = {"graphite-meter-client": "Graphite Meter", "librespeed-cli": "LibreSpeed", "iperf3": "iperf3 (reference)"}
CORRECTED = "Corrected for CPU mix."
RATE, WORK = "Gbit/s, higher is faster.", "CPU seconds per GB, lower is better."


def both_ways(scenario, browser, metrics, digits, preference, place):
    return [(name, scenario, browser, metric, digits, preference, f"{name.lower()} {place}")
            for name, metric in zip(("Download", "Upload"), metrics, strict=True)]


GBIT = [rate(field, 1000) for field in (DOWNLOAD, UPLOAD)]
MBIT = [rate(field) for field in (DOWNLOAD, UPLOAD)]
SERVER_CPU = [phase_cpu(direction) for direction in ("down", "up")]


def loss_chart(scenario, share, line, digits):
    if timed:
        title, unit, metrics, preference = (f"How much gets through when {share} of packets get lost?",
                                            f"Mbit/s on the line, {SECONDS} of every transfer.",
                                            [same_seconds("down"), same_seconds("up")], "highest")
    else:
        title, unit, metrics, preference = (f"What do they report when {share} of packets get lost?",
                                            "Mbit/s. Not a ranking, tests count different seconds.", MBIT, None)
    return (title, f"{line} line, 40 ms ping, Chrome. {unit}", WITH_REFERENCE, "Mbit/s",
            both_ways(scenario, "chrome", metrics, digits, preference, f"at {share} packet loss"))


# stem: title, conditions, rows, unit, columns (heading, scenario, browser, metric, digits, best, name in prose)
CHARTS = {
    "speed-chrome": ("How fast a connection can each test measure in Chrome?", f"No speed limit on the line. {RATE} {CORRECTED}",
                     DEFAULTS, "Gbit/s", both_ways(UNCAPPED, "chrome", GBIT, 1, "highest", "without a speed limit in Chrome")),
    "speed-firefox": ("How fast a connection can each test measure in Firefox?", f"No speed limit on the line. {RATE} {CORRECTED}",
                      DEFAULTS, "Gbit/s", [
                          (f"Download, {SECONDS}", UNCAPPED, "firefox", same_seconds("down", 1000), 1, "highest", "download without a speed limit in Firefox")
                          if timed else ("Download, not ranked", UNCAPPED, "firefox", GBIT[0], 1, None, ""),
                          ("Upload", UNCAPPED, "firefox", GBIT[1], 1, "highest", "upload without a speed limit in Firefox")]),
    "speed-command-line": ("How fast are the command-line clients?", f"No speed limit on the line, no browser. {RATE} {CORRECTED}",
                           COMMAND_LINE, "Gbit/s", both_ways(UNCAPPED, None, GBIT, 0, "highest", "on the command line")),
    "speed-10-gigabit": ("How much of a 10 Gbit/s line do they reach in Chrome?",
                         f"The line carries 9.56 Gbit/s of payload. {RATE} {CORRECTED}",
                         WITH_REFERENCE, "Gbit/s", both_ways(FAST, "chrome", GBIT, 1, "highest", "on a 10 Gbit/s line")),
    "accuracy": ("How far is the upload result from the real speed?",
                 "1 Gbit/s line. Difference from iperf3 on the same machine, closer to 0 is better.",
                 DEFAULTS, "%", [(f"In {browser.capitalize()}", PLAIN, browser, lambda row: paired(row, UPLOAD), 1, "closest",
                                  f"upload accuracy in {browser.capitalize()}") for browser in ("chrome", "firefox")]),
    "loss-light": loss_chart(LIGHT_LOSS, "0.1 %", "1 Gbit/s", 0),
    "loss-heavy": loss_chart(LOSS, "1 %", "100 Mbit/s", 1),
    "server-cpu": ("How much work does the server have to do?", f"1 Gbit/s line, Chrome. {WORK} {CORRECTED}",
                   WITH_REFERENCE, "s/GB", both_ways(PLAIN, "chrome", SERVER_CPU, 2, "lowest", "server CPU")),
    "server-cpu-nginx": ("How much work is it behind an nginx reverse proxy?",
                         f"Server and nginx together, 1 Gbit/s line, Chrome. {WORK} {CORRECTED}",
                         DEFAULTS, "s/GB", both_ways(PROXY, "chrome", SERVER_CPU, 2, "lowest", "server CPU behind nginx")),
    "server-memory": ("How much memory does the server need?", "Highest use during a test, Chrome. MB, lower is better.",
                      WITH_REFERENCE, "MB", [(f"{line} line", scenario, "chrome", peak_memory, 1, "lowest", f"server memory on a {line} line")
                                             for line, scenario in (("100 Mbit/s", SLOW), ("1 Gbit/s", PLAIN))]),
    "browser-cpu": ("How hard does each test make Chrome work?",
                    f"{WORK} {CORRECTED} Each column has its own scale.",
                    DEFAULTS, "s/GB", [(heading, scenario, "chrome", client_cpu, digits, "lowest", f"browser CPU {place}")
                                       for heading, scenario, digits, place in (
                                           ("100 Mbit/s line", SLOW, 1, "on a 100 Mbit/s line"),
                                           ("No speed limit", UNCAPPED, 2, "without a speed limit"))]),
}


def chart_value(client, scenario, metric, note):
    if CORRECTED in note:
        return corrected(scenario, client, metric)
    return point(measure(scenario, client, metric))


drawn, results = {}, {}
for stem, (title, note, names, unit, columns) in CHARTS.items():
    plotted = []
    for heading, scenario, browser, metric, digits, preference, phrase in columns:
        values = {tool: value for tool in names
                  if (value := chart_value((tool, browser if tool in pins["tools"] else None), scenario, metric, note)) is not None}
        best = {tool for tool in leaders({tool: value for tool, value in values.items() if tool != "iperf3"}, digits, preference)}
        labels = {tool: number(value, digits, signed=unit == "%") + (" %" if unit == "%" else "") for tool, value in values.items()}
        plotted.append((heading, values, labels, best))
        results[stem, heading] = (values, labels, best, preference, unit, phrase, names)
    present = {tool: name for tool, name in names.items() if any(tool in column[1] for column in plotted)}
    if not DEFAULTS.keys() & present.keys() and stem != "speed-command-line":
        continue
    charts.bars(report / f"chart-{stem}", title, note, present, plotted, shared_scale="own scale" not in note)
    details = "; ".join(f"{name} {' / '.join(column[2].get(tool, '—') for column in plotted)}" for tool, name in present.items())
    drawn[stem] = f"{title} {' / '.join(column[0] for column in plotted)}, {unit}: {details}."


def shown(stem, base=report):
    return picture(f"{base}/chart-{stem}", drawn[stem]) if stem in drawn else ""


def standing(stem, heading):
    values, labels, best, preference, unit, _, names = results[stem, heading]
    rest = {tool: value for tool, value in values.items() if tool not in best and tool != "iperf3"}
    second = leaders(rest, 2, preference)
    unit = "" if unit == "%" else f" {unit}"
    text = f"{' and '.join(names[tool] for tool in names if tool in best)} **{labels[min(best)]}{unit}**"
    return text + (f", then {' and '.join(names[tool] for tool in names if tool in second)} {labels[min(second)]}" if second else "")


def lags():
    for (stem, _), (values, labels, best, _, unit, phrase, names) in results.items():
        own = next((tool for tool in ("graphite-meter", "graphite-meter-client") if tool in values), None)
        if own and best and own not in best:
            unit = "" if unit == "%" else f" {unit}"
            yield (f"{phrase}: {labels[own]}{unit}, "
                   f"{' and '.join(names[tool] for tool in names if tool in best)} {labels[min(best)]}")


behind = "".join(f"\n  - {lag}" for lag in lags()) or " no case below."
answers = f"""- **Fastest, no speed limit, Chrome:** download {standing("speed-chrome", "Download")}; upload {standing("speed-chrome", "Upload")}.
- **Closest to the real speed, 1 Gbit/s upload, Chrome:** {standing("accuracy", "In Chrome")}.
- **Least server CPU per GB, 1 Gbit/s:** download {standing("server-cpu", "Download")}; upload {standing("server-cpu", "Upload")}.
- **Least server memory, 1 Gbit/s:** {standing("server-memory", "1 Gbit/s line")}.
- **Where Graphite Meter is not first:**{behind}"""
if not timed:
    answers += """
- **Not ranked:** speeds on lines that lose packets and downloads in Firefox without a speed limit. [Each test counts different seconds](#lines-that-lose-packets)."""

counts = defaultdict(int)
for cpu in this["cpus"].values():
    counts[history.CPU_MODELS.get(cpu, "another model")] += 1
machine_mix = ", ".join(f"{count} × {cpu}" for cpu, count in sorted(counts.items(), key=lambda item: -item[1]))
correction = """GitHub hands out runners with different CPUs at random, and the fastest model moves roughly two to four times as
much data through a browser as the slowest. Figures that depend on the CPU are therefore given for the same machine mix in every
run: the median for each of the five common CPU models, then their geometric mean, each model counting equally. Every tool runs
on every machine and gets the same treatment."""


def by_cpu_table(title, scenario, metric, digits):
    present = [cpu for cpu in history.CPU_MODELS if cpu in this["cpus"].values()]
    rows = []
    for client in [*((tool, browser) for browser in ("chrome", "firefox") for tool in DEFAULTS), gm_terminal, ls_terminal, REFERENCE]:
        cells = history.by_cpu(this, scenario, client, metric)
        if cells:
            rows.append([client_name(client), *(number(cells.get(cpu), digits) for cpu in present),
                         f"**{number(corrected(scenario, client, metric), digits)}**"])
    header = ["Tool or client", *(f"{history.CPU_MODELS[cpu]} ({list(this['cpus'].values()).count(cpu)})" for cpu in present), "Corrected"]
    return f"**{title}**\n\n{table(header, rows)}"


cpu_tables = "\n\n".join(by_cpu_table(*case) for case in (
    ("Download without a speed limit (Gbit/s)", UNCAPPED, GBIT[0], 1),
    ("Upload without a speed limit (Gbit/s)", UNCAPPED, GBIT[1], 1),
    ("Download on a 10 Gbit/s line (Gbit/s)", FAST, GBIT[0], 2),
    ("Upload on a 10 Gbit/s line (Gbit/s)", FAST, GBIT[1], 2),
    ("Server CPU, download on a 1 Gbit/s line (s/GB)", PLAIN, SERVER_CPU[0], 3),
    ("Server CPU, upload on a 1 Gbit/s line (s/GB)", PLAIN, SERVER_CPU[1], 3),
    ("Client CPU on a 100 Mbit/s line (s/GB)", SLOW, client_cpu, 2),
    ("Client CPU without a speed limit (s/GB)", UNCAPPED, client_cpu, 2),
))
download_error = " and ".join(
    f"{results_range(PLAIN, [(tool, browser) for tool in DEFAULTS], lambda row: paired(row, DOWNLOAD), signed=True)} in {browser.capitalize()}"
    for browser in ("chrome", "firefox"))
queue_error = ", ".join(f"{name} {latest_value(FIFO, (tool, 'chrome'), lambda row: paired(row, UPLOAD), signed=True)} %"
                        for tool, name in DEFAULTS.items())
summary_heading += f"\n### Figures by runner CPU\n\n{correction}\n\nThe number of machines is in brackets. {machine_mix}.\n\n{cpu_tables}\n"

overview = f"""## Latest GitHub runner results

**{report_date}**, medians over **{len(jobs)} runner machines**, tools in alphabetical order, best value in bold.

{answers}

### Speed

{shown("speed-chrome")}

{shown("speed-firefox")}

{firefox_text} [Reported speeds]({report}/#unshaped-throughput-and-client-cpu)

{correction} This run had {machine_mix}. [Values for each CPU model]({report}/#figures-by-runner-cpu)

{shown("speed-10-gigabit")}

{shown("speed-command-line")}

There is no network card in this setup, so these speeds show what the software can handle, not what a real line delivers.

### Accuracy

{shown("accuracy")}

Download results differ from iperf3 by {download_error}. On a 30 Mbit/s upload line with a long queue, the Chrome uploads differ
by: {queue_error}. [All differences]({report}/#matched-1-gbits-agreement) · [Upload counter checks]({report}/#upload-counter-checks) · [Latency]({report}/#idle-latency-against-icmp)

### Lines that lose packets

{shown("loss-light")}

{shown("loss-heavy")}

{loss_text}

{loss_tables}

### Server load

{shown("server-cpu")}

{shown("server-memory")}

{shown("server-cpu-nginx")}

CPU time is divided by the data moved, so a longer test does not count as more work.
[Exact values]({report}/#server-resources-at-1-gbits) · [CPU in every scenario]({report}/server-cpu.md)

### Browser load

{shown("browser-cpu")}

### More detail

[Full report and tested versions]({report}) has every table, including HTTP/2, HTTP/3 and WebTransport, long distances and competing traffic.
**{len(completed):,} of {len(runs):,}** tests completed, {noisy:,} were dropped because the machine was busy. {runner_scope}

[Benchmark source]({repo}/tree/{source}) · [Workflow run and raw artifacts]({run_url}){f" · [Previous report]({previous})" if previous else ""}

"""
scenario_labels = {
    "accuracy-100": "100 Mbit/s", PLAIN: "1 Gbit/s", FAST: "10 Gbit/s",
    "accuracy-25000": "25 Gbit/s", "accuracy-40000": "40 Gbit/s", FIFO: "Deep FIFO",
    LOSS: "1% loss", "loss-1000": "0.1% loss", "long-300": "160 ms RTT",
    "compete-100": "Competing traffic", "proxy-1000": "Reverse proxy", "multi-200": "Two servers",
    UNCAPPED: "Unshaped",
}
retained_cases = {row["scenario"] for row in runs}
scenario_index = " · ".join(
    f"[{scenario_labels.get(scenario, scenarios[scenario]['title'])}]({case_link(scenario)})"
    for scenario in scenarios if scenario in retained_cases
)
archive_links = "\n".join([
    f"[Benchmark source at {source}]({repo}/tree/{source}) · [Workflow run and raw artifacts]({run_url})",
    "[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · "
    "[Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md)",
])
if previous:
    archive_links += f" · [Previous report](../{Path(previous).name})"
charts_block = "\n\n".join(shown(stem, ".") for stem in drawn)
(report / "README.md").write_text(f"""# GitHub runner benchmark, {report_date}

{bench_count}
{runner_scope}

{archive_links}

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py {run} --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py {run} /path/to/artifacts --rerender` while they remain available.

## Charts

{charts_block}

## Tested versions

{tool_versions}

## Overview data

{vm_method}

{summary_heading}

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

{scenario_index}

<!-- pooled-pass-tables -->
{summary}""")
if not historical:
    changed_at = next((index for index, entry in enumerate(published) if entry["steered"]), len(published))
    days = [entry["day"] for entry in published]
    clients = {tool: (tool, "chrome") for tool in DEFAULTS}

    def trend(stem, title, note, series, digits, unit, **style):
        charts.lines(f"results/history-{stem}", title, note, DEFAULTS, series, days, changed_at=changed_at, digits=digits, **style)
        rows = [[f"{datetime.fromisoformat(entry['day']):%d.%m.%Y}", entry["version"],
                 *(number(series[tool][index], digits) for tool in DEFAULTS)] for index, entry in enumerate(published)]
        return (f"{picture(f'results/history-{stem}', f'{title} {unit}, values in the table below.')}\n\n<details><summary>Values, {unit}</summary>\n\n"
                + table(["Run", "Graphite Meter version", *DEFAULTS.values()], rows) + "\n\n</details>")

    history_parts = [
        trend(stem, title, note, {tool: history.standardised(published, scenario, client, metric) if CORRECTED in note
                                  else [point(list(history.by_vm(entry, scenario, client, metric).values())) for entry in published]
                                  for tool, client in clients.items()}, digits, unit)
        for stem, title, note, scenario, metric, digits, unit in (
            ("download", "Has the fastest measurable download changed?", f"Chrome, no speed limit. {RATE} {CORRECTED}", UNCAPPED, GBIT[0], 1, "Gbit/s"),
            ("upload", "Has the fastest measurable upload changed?", f"Chrome, no speed limit. {RATE} {CORRECTED}", UNCAPPED, GBIT[1], 1, "Gbit/s"),
            ("server-cpu", "Has the server's work for an upload changed?", f"Chrome, 1 Gbit/s line. {WORK} {CORRECTED}", PLAIN, SERVER_CPU[1], 2, "s/GB"),
            ("memory", "Has the server's memory use changed?", "Chrome, 1 Gbit/s line. Highest use during a test, MB, lower is better.", PLAIN, peak_memory, 1, "MB"),
        )]
    relative_parts = [
        trend(f"relative-{stem}", title, f"{note} OpenSpeedTest on the same machine = 0 %.",
              {tool: [history.against(entry, scenario, client, clients["openspeedtest"], metric) for entry in published]
               for tool, client in clients.items()}, 0, "% from OpenSpeedTest", relative=True)
        for stem, title, note, scenario, metric in (
            ("download", "Who downloads faster on the same machine?", "Chrome, no speed limit. Higher is better.", UNCAPPED, GBIT[0]),
            ("upload", "Who uploads faster on the same machine?", "Chrome, 10 Gbit/s line. Higher is better.", FAST, GBIT[1]),
            ("download-cpu", "Whose server works less for a download?", "Chrome, 1 Gbit/s line. Lower is better.", PLAIN, SERVER_CPU[0]),
        )]
    history_block = f"""<!-- historic-trends-start -->
## History

**{len(published)} full runs** from {datetime.fromisoformat(days[0]):%d.%m.%Y} to {report_date}, one point each. The correction for the
[mix of runner CPUs](#speed) applies to every run and tool. If a run had no machine with one of the five CPU models, that value is
estimated from how the model compared with the others in the remaining runs.

**The dashed line marks a change in how the bench measures, not in the tools.** Since 22.12.2026 the simulated network runs on its own
CPU cores ([#31]({repo}/pull/31)). Before, part of its work, and of the servers' work, ran on the cores of the browser and slowed uploads.
That held back the other tools' uploads the most, and their upload rates rose a lot on that day. Do not compare speed or CPU values across the line.

{"\n\n".join(history_parts)}

### Compared on the same machine

Each machine runs every tool. Comparing a tool with OpenSpeedTest on the same machine removes much of the difference between machines, but
the gap itself can depend on the CPU, so the mix of a run still plays a part. Each point is the median of the differences. The line at #31
still applies: it changed the tools' results by different amounts.

{"\n\n".join(relative_parts)}
<!-- historic-trends-end -->"""
    h_end = original.index("<!-- historic-trends-end -->") + len("<!-- historic-trends-end -->")
    readme.write_text(original[:start] + overview + history_block + original[h_end:])
if (output := os.environ.get("GITHUB_OUTPUT")) and not args.from_archive and not historical:
    with Path(output).open("a") as stream:
        print(f"report={report}", file=stream)
