"""When a tool may be named the clear leader, that stalled transfers stay visible, and the CPU sums per test. python3 bench/test_overview.py"""

import gzip
import json
import math
import unittest
from collections import Counter, defaultdict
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

        def failed(row):
            row["reported"]["outcome"] = "timeout"

        latest = max(Path(__file__).parent.parent.glob("results/*-ci-run-*"))
        archive = json.loads(gzip.decompress((latest / "measurements.json.gz").read_bytes()))
        for name, scenarios, tools, change, texts in (
            ("no peak behind nginx", ("proxy-1000",), overview.TOOLS, no_peak, ("Server memory behind nginx, : Graphite Meter no value",)),
            ("no server CPU", ("accuracy-1000", "proxy-1000"), overview.TOOLS, no_cpu, ("Download, CPU s per GB: Graphite Meter no value", "Server memory, direct, : Graphite Meter 1")),
            ("one tool always fails", ("accuracy-1000",), ("openspeedtest",), failed, ("OpenSpeedTest no value",)),
        ):
            with self.subTest(name), TemporaryDirectory() as folder:
                target = Path(folder) / latest.name
                target.mkdir()
                (target / "provenance.json").write_bytes((latest / "provenance.json").read_bytes())
                rows = json.loads(json.dumps(archive["runs"]))
                for row in rows:
                    if row["scenario"] in scenarios and row["tool"] in tools and row.get("browser") == "chrome":
                        change(row)
                (target / "measurements.json.gz").write_bytes(gzip.compress(json.dumps({"runs": rows}).encode(), 1))
                images = overview.build(history.load_runs(folder), 0, target).images
                for text in texts:
                    self.assertIn(text, images["server"])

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
