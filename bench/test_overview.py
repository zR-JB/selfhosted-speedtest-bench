"""When a tool may be named the clear leader. python3 bench/test_overview.py"""

import unittest
from collections import Counter, defaultdict

import overview

A, B, C = (("graphite-meter", "firefox"), ("librespeed", "firefox"), ("openspeedtest", "firefox"))
SPEED = {A: 100, B: 80, C: 70}
JOBS = [f"job-{number}" for number in range(15)]


def leaders(speeds, short=None, failed=()):
    """short: the passes of a client that ended before the compared seconds. Returns the leader in speed and in agreement."""
    cells, attempts = defaultdict(list), Counter()
    for client, rate in speeds.items():
        for index in range(30):
            attempts["s", client] += 1
            if client not in failed:
                seconds = [rate] * (5 if index in (short or {}).get(client, ()) else 6)
                cells["s", client].append({"job": JOBS[index % 15], "rep": index // 15, "reported": {"downloadMbit": rate},
                                           "serverPhases": {"down": {"secondBytes": seconds}}})
    view = overview.Overview([{"cells": cells, "attempts": attempts, "cpus": dict.fromkeys(JOBS, "cpu"), "day": "2026-12-24"}], 0, ".")
    speed = overview.speed("down")
    gap = lambda client: lambda row: row["reported"]["downloadMbit"] - 100 if speed(row) else None
    return view.leader("s", [A, B, C], speed, "higher", False), view.closest("s", [A, B, C], gap)


class Leader(unittest.TestCase):
    def test_coverage(self):
        for name, arguments, leader in (
            ("complete", (SPEED,), A),
            ("a tool that never ran", ({A: 100, B: 80},), A),
            ("less than 5 % ahead", ({A: 100, B: 96, C: 70},), None),
            ("rival without a value", (SPEED, {B: range(30)}), None),
            ("rival with 19 of 30", (SPEED, {B: range(11)}), None),
            ("rival that always failed", (SPEED, {}, [B]), None),
            ("best without a value", (SPEED, {A: range(30)}), None),
            ("27 of 30", (SPEED, {B: range(3)}), A),
            ("26 passes in common", (SPEED, {A: (0, 1), B: (2, 3)}), None),
        ):
            with self.subTest(name):
                fast, close = leaders(*arguments)
                self.assertEqual(fast, leader)
                if name != "less than 5 % ahead":
                    self.assertEqual(close, leader)


if __name__ == "__main__":
    unittest.main()
