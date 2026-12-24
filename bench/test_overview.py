"""When a tool may be named the clear leader, that stalled transfers stay visible, and the CPU sums per test. python3 bench/test_overview.py"""

import gzip
import hashlib
import json
import math
import re
import subprocess
import sys
import unittest
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

import charts
import history
import overview

A, B, C = (("graphite-meter", "firefox"), ("librespeed", "firefox"), ("openspeedtest", "firefox"))
MODEL = next(iter(history.CPU_MODELS))
FAST, NEAR = {A: 100, B: 80, C: 70}, {A: 100, B: 98, C: 97}


def view(values, short=None, failed=(), cpus=None):
    """values: per client one value for every machine, or one per machine; iperf3 always reports 100.
    short: the passes of a client that ended before the compared seconds."""
    cells, attempts = defaultdict(list), Counter()
    for client, value in {**values, overview.IPERF: 100}.items():
        for index in range(30):
            attempts["s", client] += 1
            if client not in failed:
                rate = value[index % 15] if isinstance(value, list) else value
                seconds = [rate * 1e6 / 8] * (5 if index in (short or {}).get(client, ()) else 6)
                cells["s", client].append({"job": index % 15, "rep": index // 15, "reported": {"downloadMbit": rate},
                                           "serverPhases": {"down": {"secondBytes": seconds}}})
    run = {"cells": cells, "attempts": attempts, "cpus": dict.fromkeys(range(15), MODEL) | (cpus or {}), "day": "2026-12-24", "steered": True}
    return overview.Overview([run], 0, ".")


def fastest(*arguments, **options):
    return view(*arguments, **options).leader("s", [A, B, C], overview.speed("down"), "higher", False)


class ClearLead(unittest.TestCase):
    def test_coverage(self):
        for name, arguments, leader in (
            ("complete", (FAST,), A),
            ("a tool that never ran", ({A: 100, B: 80},), A),
            ("less than 5 % ahead", ({A: 100, B: 96, C: 70},), None),
            ("rival without a value", (FAST, {B: range(30)}), None),
            ("rival with 19 of 30", (FAST, {B: range(11)}), None),
            ("rival that always failed", (FAST, {}, [B]), None),
            ("best without a value", (FAST, {A: range(30)}), None),
            ("27 of 30", (FAST, {B: range(3)}), A),
            ("26 passes in common", (FAST, {A: (0, 1), B: (2, 3)}), None),
        ):
            with self.subTest(name):
                self.assertEqual(fastest(*arguments), leader)

    def test_rivals_share_the_machines(self):
        self.assertEqual(fastest({A: 100, B: [100] * 2 + [80] * 13, C: [100] * 2 + [70] * 13}), A)
        self.assertIsNone(fastest({A: 100, B: [100] * 2 + [80] * 13, C: [70] * 13 + [100] * 2}))

    def test_behind_on_one_cpu_model(self):
        self.assertIsNone(fastest({A: 100, B: [110] + [80] * 14, C: 70}, cpus={0: "other"}))

    def test_distance_from_iperf3(self):
        close = lambda values, clients=(A, B, C), **options: view(values, **options).closest("s", clients, "downloadMbit")
        self.assertEqual(close(NEAR), A)
        self.assertEqual(close({A: [99.9, 100.1] * 7 + [100], B: 102, C: 98}), A)
        self.assertIsNone(close({A: 99, B: 98.6}))
        self.assertIsNone(close({A: [99] + [100] * 14, B: [99.5] + [98] * 14, C: 97}, cpus={0: "other"}))
        tied = {A: [100] * 7 + [99] * 8, B: [99] * 7 + [98] * 6 + [99] * 2}
        self.assertIsNone(close(tied, (A, B)))
        self.assertIsNone(close(tied, (B, A)))


class WholeTest(unittest.TestCase):
    ROW = {"job": 1, "rep": 1, "reported": {"startedAt": 1000, "endedAt": 19000, "browserCpuSeconds": 6}, "serverCpuSeconds": 2, "linkBytes": {"down": 3e9, "up": 1e9}}

    def test_sums_each_test(self):
        self.assertEqual(history.whole_test(self.ROW), (18, 4, 6, 2, 8, 2))
        other = self.ROW | {"rep": 2, "serverCpuSeconds": 14, "linkBytes": {"down": 1e9, "up": 1e9}}
        run = {"cells": {("s", A): [self.ROW, other]}}
        self.assertEqual(history.whole_test_medians(run, "s", A), (2, [18, 3, 6, 8, 14, 6]))
        run["cells"]["s", A] += [self.ROW | {"job": 2}, self.ROW | {"job": 3, "serverCpuSeconds": None}]
        self.assertEqual(history.whole_test_medians(run, "s", A), (3, [18, 3.5, 6, 5, 11, 4]))
        self.assertEqual(history.whole_test_medians({"cells": {("s", A): []}}, "s", A), (0, []))

    def test_missing_part(self):
        for change in ({"serverCpuSeconds": None}, {"serverCpuSeconds": 0}, {"serverCpuSeconds": -3}, {"linkBytes": {"down": 0, "up": 0}}, {"linkBytes": {"down": 1}},
                       {"reported": {"startedAt": 1000, "endedAt": 19000}}, {"reported": {"browserCpuSeconds": 6}}):
            with self.subTest(change):
                self.assertIsNone(history.whole_test(self.ROW | change))


class Stalls(unittest.TestCase):
    def test_rival_stands_still(self):
        self.assertEqual(fastest({A: 100, B: [0] + [80] * 14, C: 70}), A)
        self.assertIsNone(fastest({A: 0, B: 0, C: 0}))

    def test_model_mean(self):
        stalled = view({A: [0] * 15})
        self.assertEqual(history.standardised(stalled.runs, "s", A, overview.speed("down")), [0])

    def test_report_without_some_values(self):
        def no_peak(row):
            row["serverMemoryPeakBytes"] = None

        def no_cpu(row):
            row["serverCpuSeconds"] = None
            for phase in row["serverPhases"].values():
                phase.pop("cpuSeconds", None)

        def no_phases(row):
            row["serverPhases"] = {"down": {}, "up": {}}

        def failed(row):
            row["reported"]["outcome"] = "timeout"

        root = Path(__file__).parent.parent
        latest = max(root.glob("results/*-ci-run-*"))
        archive = gzip.decompress((latest / "measurements.json.gz").read_bytes())
        provenance = json.loads((latest / "provenance.json").read_text())
        gigabit, proxy, loss, every = ("accuracy-1000",), ("proxy-1000",), ("loss-1000",), tuple(scenario["id"] for scenario in provenance["scenarios"])
        one = ("openspeedtest",)
        empty = r"[^.]*Graphite Meter no value"
        cases = {
            "unchanged": ((), (), None, ()),
            "no peak behind nginx": (proxy, overview.TOOLS, no_peak, (r"Server memory behind nginx" + empty,)),
            "no server CPU": (gigabit + proxy, overview.TOOLS, no_cpu, (r"Server CPU, HTTP/1.1, no encryption, Upload" + empty.replace("[^.]*", ".*?"),)),
            "one tool without phases under loss": (loss, one, no_phases, (r"0.1 % packet loss, Chrome, Download.*?OpenSpeedTest no value",)),
            "one tool fails under loss": (loss, one, failed, (r"0.1 % packet loss, Chrome, Download.*?OpenSpeedTest no value",)),
            "no tool has phases under loss": (loss, (*overview.TOOLS, "iperf3"), no_phases, (r"0.1 % packet loss, Chrome, Download" + empty.replace("[^.]*", ".*?"),)),
            "one tool always fails": (every, one, failed, (r"No limit, Chrome, Download.*?OpenSpeedTest no value",)),
        }

        def publish(case):
            scenarios, tools, change, _ = case
            rows = json.loads(archive)["runs"]
            for row in rows:
                if row["scenario"] in scenarios and row["tool"] in tools and row.get("browser") in ("chrome", None):
                    change(row)
            with TemporaryDirectory() as folder:
                target = Path(folder) / "results" / latest.name
                target.mkdir(parents=True)
                (Path(folder) / "README.md").write_text((root / "README.md").read_text())
                (target / "README.md").write_text((latest / "README.md").read_text())
                data = json.dumps({"runs": rows, "noisy": 0}).encode()
                (target / "measurements.json.gz").write_bytes(gzip.compress(data, 1))
                (target / "provenance.json").write_text(json.dumps(provenance | {"measurementsSha256": hashlib.sha256(data).hexdigest()}))
                done = subprocess.run([sys.executable, "-B", root / "bench/report.py", provenance["runId"], "--from-archive", "--rerender"],
                                      cwd=folder, capture_output=True, text=True, timeout=60)
                return done.stderr + done.stdout, (Path(folder) / "README.md").read_text(), (target / "README.md").read_text()

        with ThreadPoolExecutor(4) as pool:
            published = dict(zip(cases, pool.map(publish, cases.values()), strict=True))
        memory = re.compile(r"Server memory, direct.*?\. Server")
        for name, (output, readme, report) in published.items():
            with self.subTest(name):
                self.assertEqual(output, "")
                for pattern in cases[name][3]:
                    self.assertRegex(readme, pattern)
                if name.endswith(("nginx", "CPU", "loss")):
                    self.assertEqual(memory.search(readme).group(), memory.search(published["unchanged"][1]).group())
                if "tool" in name and "loss" in name:
                    self.assertNotIn("**", report.split("**0.1 % of packets lost")[1].split("**1 % of")[0].split("Chrome**")[1])

    def test_latest_run_without_a_value(self):
        latest, earlier = view({}), view({(tool, "chrome"): 90 for tool in overview.TOOLS})
        latest.runs = [*earlier.runs, *latest.runs]
        latest.position = 1
        card = overview.trend(latest, "", "", "s", overview.speed("down"), 1)
        with TemporaryDirectory() as folder:
            charts.figure(Path(folder) / "trend", [[card]])
            self.assertEqual((Path(folder) / "trend-light.svg").read_text().count("—"), len(overview.TOOLS))

    def test_log_scale(self):
        cell = charts.Cell(0, [0, 0, 50], "0", False)
        plot = charts.Dots("", "", [charts.Column("", log=True)], [(None, [("", A[0], [cell])])])
        trace = charts.Traces("", "", [(A[0], "")], [("", [(A[0], [100, 0, 100])], [90, 90, 90])], slice(0, 1))
        with TemporaryDirectory() as folder:
            charts.figure(Path(folder) / "stall", [[plot], [trace]])
            drawn = (Path(folder) / "stall-light.svg").read_text()
        self.assertTrue(plot.clipped)
        self.assertIn("◂ 2", drawn)
        self.assertNotIn(str(math.nan), drawn)


if __name__ == "__main__":
    unittest.main()
