"""The README: which figures show a run, and who leads clearly."""

import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import fmean, median

import charts
import history

TOOLS = {"graphite-meter": "Graphite Meter", "librespeed-go": "LibreSpeed Go", "librespeed": "LibreSpeed PHP",
         "librespeed-rust": "LibreSpeed Rust", "openspeedtest": "OpenSpeedTest"}
IPERF = ("iperf3", None)
# Every speed is what the shaper delivered in these seconds of a transfer. Later starts have caught up by then and the shortest
# tests are still running.
WINDOW = slice(4, 6)
LEAD = 0.05
CLOSER = 0.5
COVERED = 0.9
SPLIT = "2026-12-22"


def speed(direction, unit=1e6):
    def rate(row):
        seconds = ((row.get("serverPhases") or {}).get(direction) or {}).get("secondBytes", [])[WINDOW]
        return fmean(seconds) * 8 / unit if len(seconds) == WINDOW.stop - WINDOW.start else None
    return rate


def reported(field, unit=1):
    return lambda row: row["reported"][field] / unit if row["reported"].get(field) is not None else None


def idle_error(row):
    idle = row["reported"].get("idleLatencyMs")
    return idle - row["baseRttMs"] if idle is not None and "baseRttMs" in row else None


def server_cpu(direction):
    def per_gb(row):
        phase = (row.get("serverPhases") or {}).get(direction) or {}
        return phase["cpuSeconds"] * 1e9 / phase["bytes"] if phase.get("bytes") and "cpuSeconds" in phase else None
    return per_gb


def client_cpu(row):
    seconds, moved = row["reported"].get("browserCpuSeconds"), sum(row["linkBytes"].values())
    return seconds * 1e9 / moved if seconds and moved else None


def memory(row):
    return row["serverMemoryPeakBytes"] / 1e6 if row.get("serverMemoryPeakBytes") else None


class Overview:
    def __init__(self, runs, position, folder):
        self.runs, self.run, self.position, self.folder = runs, runs[position], position, Path(folder)
        self.machines = len(self.run["cpus"])
        self.images = {}

    def vms(self, scenario, client, metric):
        return history.by_vm(self.run, scenario, client, metric)

    def typical(self, scenario, client, metric, corrected):
        if corrected:
            return history.standardised(self.runs, scenario, client, metric)[self.position]
        values = self.vms(scenario, client, metric).values()
        return median(values) if values else None

    def against_iperf(self, scenario, client, field):
        gaps = history.gaps(self.run, scenario, client, field)
        return lambda row: gaps.get((row["job"], row["rep"]))

    def clear(self, scenario, clients, metric, center, gain, margin):
        """The client that beats every rival by `margin` overall and, on the same machine, on all but two machines, and trails on no
        CPU model, or None. metric takes a client and gives its reader. Nobody leads unless the leader and each rival have values
        for COVERED of the passes run. Failed passes count as missing."""
        ran = {client: self.run["attempts"][scenario, client] for client in clients if self.run["attempts"][scenario, client]}
        values = {client: {(row["job"], row["rep"]): value for row in self.run["cells"][scenario, client]
                           if (value := metric(client)(row)) is not None} for client in ran}
        if len(ran) < 2 or not all(values.values()):
            return None
        center = {client: center(client) for client in ran}
        best = max(ran, key=lambda client: sum(gain(center[client], other) >= 0 for other in center.values()))
        models = {client: history.by_cpu(self.run, scenario, client, metric(client)) for client in ran}
        machines = set(self.run["cpus"])
        for rival in ran.keys() - {best}:
            gains, matched = defaultdict(list), values[best].keys() & values[rival].keys()
            if (len(matched) < COVERED * max(ran[best], ran[rival]) or gain(center[best], center[rival]) < margin
                    or any(gain(value, models[rival].get(cpu, value)) < 0 for cpu, value in models[best].items())):
                return None
            for each in matched:
                gains[each[0]].append(gain(values[best][each], values[rival][each]))
            machines &= {machine for machine, passes in gains.items() if median(passes) >= margin}
        return best if len(machines) >= self.machines - 2 else None

    def leader(self, scenario, clients, metric, better, corrected):
        sign = 1 if better == "higher" else -1
        gain = lambda own, other: sign * (own / other - 1 if other else math.inf if own else 0)
        return self.clear(scenario, clients, lambda client: metric, lambda client: self.typical(scenario, client, metric, corrected), gain, LEAD)

    def closest(self, scenario, clients, field):
        """The clear leader by distance from iperf3. The sign is dropped per test, so that readings above and below do not cancel out."""
        def size(client):
            gap = self.against_iperf(scenario, client, field)
            return lambda row: None if gap(row) is None else abs(gap(row))
        return self.clear(scenario, clients, size, lambda client: history.distance(self.run, scenario, client, field), lambda own, other: other - own, CLOSER)

    def number(self, value, digits, signed=False):
        if value is None:
            return "—"
        text = f"{value:{'+' if signed else ''},.{digits}f}"
        return (text if any(digit in text for digit in "123456789") else text.lstrip("+-")).replace("-", "−")

    def picture(self, name, folder=None):
        stem = f"{folder or self.folder}/{name}"
        return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{stem}-dark.svg">\n'
                f'  <img src="{stem}-light.svg" alt="{self.images[name]}" width="100%">\n</picture>')


CHROME, FIREFOX = ({(tool, name): label for tool, label in TOOLS.items()} for name in ("chrome", "firefox"))
WAYS = (("Download", "down"), ("Upload", "up"))
BROWSERS = (("Chrome", CHROME), ("Firefox", FIREFOX))
GIGABIT = "accuracy-1000"
CPU_BOUND = ("unshaped", "accuracy-10000")  # speeds the runner's CPU limits
KEY = {"machine": "one machine", "typical": "typical value", "iperf3": "iperf3", "band": "within 1 %", "below": "machines left of the axis", "lead": "clear lead", "split": "bench changed, not comparable"}


def missing(view, scenario, client):
    return charts.Cell(None, [], "no value", False) if view.run["attempts"][scenario, client] else None


def cell(view, scenario, client, clients, metric, digits, better, corrected=False, signed=False):
    value = view.typical(scenario, client, metric, corrected)
    if value is None:
        return missing(view, scenario, client)
    ran, valid = view.run["attempts"][scenario, client], sum(metric(row) is not None for row in view.run["cells"][scenario, client])
    lead = better and client == view.leader(scenario, clients, metric, better, corrected)
    return charts.Cell(value, list(view.vms(scenario, client, metric).values()), view.number(value, digits, signed), lead, f"{valid}/{ran}" if valid < ran else "")


def table(groups, readers):
    """groups: [(name, clients)]. readers: one (client, clients) -> Cell or None per column, or per group and column."""
    rows = []
    for index, (name, clients) in enumerate(groups):
        columns = readers[index] if isinstance(readers[0], list) else readers
        drawn = [(label, client[0], [read(client, list(clients)) for read in columns]) for client, label in clients.items()]
        rows.append((name, [row for row in drawn if any(row[2])]))
    return rows


def speeds(view, title, detail, scenario, unit, digits, groups=BROWSERS, *, reference=True, log=False):
    size, corrected = {"Gbit/s": 1e9, "Mbit/s": 1e6}[unit], scenario in CPU_BOUND
    metrics = [speed(direction, size) for _, direction in WAYS]
    columns = [charts.Column(f"{way}, {unit}", view.typical(scenario, IPERF, metric, corrected) if reference else None, log=log)
               for (way, _), metric in zip(WAYS, metrics, strict=True)]
    rivals = lambda clients: [client for client in clients if client != IPERF]
    readers = [lambda client, clients, metric=metric: cell(view, scenario, client, rivals(clients), metric, digits, "higher", corrected) for metric in metrics]
    rows = table(groups, readers)
    note = next((cell.note for _, lines in rows for _, _, cells in lines for cell in cells if cell and cell.note), None)
    foot = note and f"{note}: {note.replace('/', ' of ')} transfers lasted {WINDOW.stop} seconds or longer and are compared"
    return charts.Dots(title, detail, columns, rows, foot)


def costs(view, title, detail, columns, groups, foot=None):
    """columns: [(heading, metric, digits, corrected)]. groups: [(name, clients, scenario)]."""
    readers = [[lambda client, clients, scenario=scenario, metric=metric, digits=digits, corrected=corrected:
                cell(view, scenario, client, clients, metric, digits, "lower", corrected) for _, metric, digits, corrected in columns] for _, _, scenario in groups]
    return charts.Dots(title, detail, [charts.Column(heading) for heading, *_ in columns], table([group[:2] for group in groups], readers), foot)


def agreement(view, title, detail, scenario, fields, floor):
    def reader(field):
        def read(client, clients):
            metric = lambda each: view.against_iperf(scenario, each, field)
            gaps = history.gaps(view.run, scenario, client, field).values()
            if not gaps:
                return missing(view, scenario, client)
            return charts.Cell(view.typical(scenario, client, metric(client), False), list(view.vms(scenario, client, metric(client)).values()),
                               view.number(history.distance(view.run, scenario, client, field), 2), client == view.closest(scenario, clients, field),
                               f"{sum(abs(gap) <= 1 for gap in gaps)}/{len(gaps)}")
        return read
    return charts.Dots(title, detail, [charts.Column(heading, band=(-1, 1), floor=floor) for heading, _ in fields], table(BROWSERS, [reader(field) for _, field in fields]),
                       "Number: median difference without its sign. 30/30: tests within 1 % of iperf3")


def latency(view):
    read = lambda client, clients: cell(view, GIGABIT, client, clients, idle_error, 1, None, signed=True)
    return charts.Dots("Idle latency", "Reported minus ping, ms, 1 Gbit/s line", [charts.Column("")], table(BROWSERS, [read]))


def transfer(view, scenario, title, detail):
    def line(client, direction):
        each = [seconds for row in view.run["cells"][scenario, client] if (seconds := ((row.get("serverPhases") or {}).get(direction) or {}).get("secondBytes"))]
        shown = sorted(map(len, each))[len(each) // 2] if each else 0
        return [median(seconds[second] for seconds in each if len(seconds) > second) * 8 / 1e6 for second in range(shown)]
    columns = [(f"{way}, Mbit/s", [(client[0], line(client, direction)) for client in CHROME], line(IPERF, direction)) for way, direction in WAYS]
    return charts.Traces(title, detail, list(TOOLS.items()), columns, WINDOW)


def trend(view, title, detail, scenario, metric, digits):
    runs = view.runs[:view.position + 1]
    series = {client: [history.distance(run, scenario, client, metric) for run in runs] if isinstance(metric, str)
              else history.standardised(runs, scenario, client, metric) for client in CHROME}
    split = next((index for index, run in enumerate(runs) if run["day"] >= SPLIT), None)
    return charts.Lines(title, detail, [datetime.fromisoformat(run["day"]).strftime("%d.%m.") for run in runs], split,
                        [(label, client[0], series[client], view.number(series[client][-1], digits)) for client, label in CHROME.items() if any(value is not None for value in series[client])])


def build(runs, position, folder):
    view = Overview(runs, position, folder)

    def figure(stem, name, rows, *key):
        clipped = any(isinstance(card, charts.Dots) and card.clipped for row in rows for card in row)
        charts.figure(view.folder / stem, rows, [(kind, label) for kind, label in KEY.items() if kind in key or kind == "below" and clipped])
        values = []
        for card in (card for row in rows for card in row if isinstance(card, charts.Dots)):
            for group, lines in card.groups:
                for index, column in enumerate(card.columns):
                    values.append(f"{card.title}, {', '.join(filter(None, (group, column.heading)))}: " + ", ".join(
                        f"{label} {cells[index].text}{' (clear lead)' if cells[index].bold else ''}" for label, _, cells in lines if cells[index]))
        view.images[stem] = f"{name}. {'. '.join(values)}".strip()

    marks = ("machine", "typical")
    versions = [(name, {(f"{tool}{suffix}", "chrome"): label for tool, label in TOOLS.items()})
                for name, suffix in (("HTTP/1.1, no encryption", ""), ("HTTP/2, TLS", "-h2"), ("HTTP/3, TLS", "-h3"), ("WebTransport, TLS", "-wt"))]
    terminal = [(None, {("graphite-meter-client", None): "Graphite Meter", ("graphite-meter-client-h2", None): "… over HTTP/2",
                        ("graphite-meter-client-h3", None): "… over HTTP/3", ("librespeed-cli", None): "LibreSpeed CLI", IPERF: "iperf3"})]
    figure("speed", "Speed on fast lines", [
        [speeds(view, "No limit", "Server and browser on one machine, only the CPU limits the speed", "unshaped", "Gbit/s", 1, reference=False)],
        [speeds(view, "10 Gbit/s line", "2 ms ping, no packet loss", "accuracy-10000", "Gbit/s", 1)]], *marks, "iperf3", "lead")
    figure("loss", "Speed with packet loss", [
        [transfer(view, "loss-1000", "A transfer with 0.1 % packet loss", "Chrome, 1 Gbit/s line, 40 ms ping, median of all transfers, log scale")],
        [speeds(view, "0.1 % packet loss", "1 Gbit/s line, 40 ms ping", "loss-1000", "Mbit/s", 0)],
        [speeds(view, "1 % packet loss", "100 Mbit/s line, 40 ms ping", "loss-100", "Mbit/s", 1)]], *marks, "iperf3", "lead")
    share = lambda direction: lambda row: row["queues"][direction].get("medianOwnLinkMbit")
    figure("distance", "Long distance and a shared line", [
        [speeds(view, "160 ms ping", "300 Mbit/s line, no packet loss", "long-300", "Mbit/s", 0)],
        [charts.Dots("Line shared with another transfer", "Own share of a 100 Mbit/s line, 50 is an even split, more is not better",
                     [charts.Column(f"{way}, Mbit/s") for way, _ in WAYS],
                     table(BROWSERS, [lambda client, clients, metric=share(direction): cell(view, "compete-100", client, clients, metric, 0, None) for _, direction in WAYS]))]],
        *marks, "iperf3", "lead")
    both = (("Download", "downloadMbit"), ("Upload", "uploadMbit"))
    figure("agreement", "Reported speed and latency", [
        [agreement(view, "Reported speed on a 1 Gbit/s line", "Difference from iperf3 on the same machine and in the same pass in %, closer to 0 is better", GIGABIT, both, -8)],
        [agreement(view, "Upload with a long queue", "30 Mbit/s line, difference from iperf3 in %", "bufferbloat-300-30", (("", "uploadMbit"),), -8), latency(view)]],
        *marks, "band", "lead")
    gb = [(f"{way}, CPU s per GB", server_cpu(direction), 2, True) for way, direction in WAYS]
    encrypted = {(f"{tool}-h2", "chrome"): label for tool, label in TOOLS.items()}
    figure("server", "Server CPU and memory", [
        [costs(view, "Server CPU", "Chrome, 1 Gbit/s line, lower is better", gb, [("HTTP/1.1, no encryption", CHROME, GIGABIT),
               ("HTTP/2, TLS", encrypted, GIGABIT), ("HTTP/1.1 behind nginx, nginx included", CHROME, "proxy-1000")])],
        [costs(view, "Server memory, direct", "Peak in MB, lower is better", [("", memory, 0, False)], [(None, CHROME, GIGABIT)]),
         costs(view, "Server memory behind nginx", "Peak in MB with nginx, lower is better", [("", memory, 0, False)], [(None, CHROME, "proxy-1000")])]], *marks, "lead")
    whole = lambda row: row["reported"].get("browserCpuSeconds")
    pair = [("Whole test, CPU s", whole, 1, True), ("Per GB transferred, CPU s", client_cpu, 1, True)]
    lasted = lambda row: (row["reported"]["endedAt"] - row["reported"]["startedAt"]) / 1000
    lengths = lambda scenario: "Test length in Chrome: " + ", ".join(f"{label} {view.number(view.typical(scenario, client, lasted, False), 0)} s" for client, label in CHROME.items())
    figure("browser", "Browser CPU", [[costs(view, title, "All browser processes, lower is better", pair, [(name, clients, scenario) for name, clients in BROWSERS], lengths(scenario))]
                                      for title, scenario in (("100 Mbit/s line", "accuracy-100"), ("1 Gbit/s line", GIGABIT), ("No limit", "unshaped"))], *marks, "lead")
    figure("http", "HTTP versions", [
        [speeds(view, "10 Gbit/s line", "Chrome, 2 ms ping", "accuracy-10000", "Gbit/s", 1, versions)],
        [speeds(view, "0.1 % packet loss", "Chrome, 1 Gbit/s line, 40 ms ping, log scale", "loss-1000", "Mbit/s", 0, versions, log=True)]], *marks, "iperf3", "lead")
    figure("terminal", "Terminal clients", [
        [speeds(view, "No limit", "Server and client on one machine", "unshaped", "Gbit/s", 0, terminal, reference=False)],
        [speeds(view, "10 Gbit/s line", "2 ms ping, no packet loss", "accuracy-10000", "Gbit/s", 1, terminal, reference=False)],
        [speeds(view, "0.1 % packet loss", "1 Gbit/s line, 40 ms ping", "loss-1000", "Mbit/s", 0, terminal, reference=False)]], *marks, "lead")
    down, up = reported("downloadMbit", 1000), reported("uploadMbit", 1000)
    figure("history", "Every published run in Chrome", [
        [trend(view, "Download, no limit", "Reported, Gbit/s", "unshaped", down, 1), trend(view, "Upload, no limit", "Reported, Gbit/s", "unshaped", up, 1)],
        [trend(view, "Upload, 10 Gbit/s line", "Reported, Gbit/s", "accuracy-10000", up, 1),
         trend(view, "Upload, 1 Gbit/s line", "Median difference from iperf3 in %", GIGABIT, "uploadMbit", 2)],
        [trend(view, "Server CPU, upload", "1 Gbit/s line, CPU s per GB", GIGABIT, server_cpu("up"), 2),
         trend(view, "Server memory", "1 Gbit/s line, peak in MB", GIGABIT, memory, 0)]], "split")
    return view


STREAMS = {"graphite-meter": ("6 / 6", "up to 10 s"), "librespeed-go": ("5–6 / 3", "up to 15 s"), "librespeed": ("5–6 / 3", "up to 15 s"),
           "librespeed-rust": ("5–6 / 3", "up to 15 s"), "openspeedtest": ("6 / 6", "12 s"), "graphite-meter-client": ("6 / 6", "10 s"),
           "librespeed-cli": ("3 / 3", "15 s"), "iperf3": ("4 / 4", "10 s")}


def readme(view, provenance, tests):
    """The generated part of the README."""
    pins, folder = provenance["pins"], view.folder
    names = TOOLS | {"graphite-meter-client": "Graphite Meter Terminal", "librespeed-cli": "LibreSpeed CLI"}
    versions = pins["tools"] | pins["clients"]
    iperf = ", ".join(sorted({job["host"]["iperf3"] for job in provenance["jobs"] if job["host"].get("iperf3")}))
    rows = [f"| {name} | {versions[tool]['version']} | {STREAMS[tool][0]} | {STREAMS[tool][1]} |" for tool, name in names.items()]
    rows.append(f"| iperf3 (reference) | {iperf} | {' | '.join(STREAMS['iperf3'])} |")
    day = datetime.fromisoformat(view.run["day"]).strftime("%d.%m.%Y")
    browsers = " · ".join(f"{name.capitalize()} {pin['version'].split('.')[0]}" for name, pin in pins["browsers"].items())
    show = lambda *stems: "\n\n".join(map(view.picture, stems))
    repo = "https://github.com/zR-JB/selfhosted-speedtest-bench"
    return f"""**{day}** · **{tests:,} tests** · {view.machines} machines · {browsers} · [All tables]({folder}) · [Raw data]({folder}/measurements.json.gz) · [Workflow run]({repo}/actions/runs/{view.run["id"]})

A **clear lead** means at least 5 % better than every other tool, or 0.5 percentage points closer to iperf3: overall, on at least {view.machines - 2} of {view.machines} machines and behind on no CPU model.

## Speed

What the line delivered from second {WINDOW.start} to {WINDOW.stop} of every transfer.

{show("speed")}

## Packet loss

{show("loss")}

## Long distance and shared lines

{show("distance")}

## Reported speed and latency

{show("agreement")}

## Server CPU and memory

{show("server")}

## Browser CPU

{show("browser")}

## HTTP versions

{show("http")}

## Terminal clients

{show("terminal")}

## All {view.position + 1} runs

{show("history")}

## Tested versions

| Tool | Version | Connections down / up | Transfer length |
| --- | --- | --- | --- |
""" + "\n".join(rows) + "\n"
