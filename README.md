# Self-hosted speed test bench

Which self-hosted speed test is fast, accurate and light on the server? This bench runs each one on the same simulated
network, in the same pinned browsers, next to [iperf3](https://github.com/esnet/iperf) as the reference.

**Conflict of interest:** the maintainer also writes [Graphite Meter](https://github.com/zR-JB/graphite-meter), one of the
tools compared. The harness, adapters and raw measurements are public. Corrections are welcome as issues.

[Speed](#speed) · [Accuracy](#accuracy) · [Server load](#server-load) · [Browser load](#browser-load) · [History](#history) ·
[Tools](#what-runs) · [Method](#how-it-works) · [Run it](#run-it)

## Latest GitHub runner results

**24.12.2026**, medians over **15 runner machines**, tools in alphabetical order, best value in bold.

- **Fastest, no speed limit, Chrome:** download Graphite Meter **18.3 Gbit/s**, then LibreSpeed (PHP) 11.2; upload Graphite Meter **7.7 Gbit/s**, then OpenSpeedTest 7.5.
- **Closest to the real speed, 1 Gbit/s upload, Chrome:** Graphite Meter **+0.1 %**, then OpenSpeedTest -0.4 %.
- **Least server CPU per GB, 1 Gbit/s:** download Graphite Meter **0.06 s/GB**, then OpenSpeedTest 0.11; upload Graphite Meter **0.06 s/GB**, then LibreSpeed (Rust) 2.57.
- **Least server memory, 1 Gbit/s:** Graphite Meter **14.9 MB**, then LibreSpeed (Rust) 22.4.
- **Where Graphite Meter is not first:**
  - upload on a 10 Gbit/s line: 7.5 Gbit/s, OpenSpeedTest 7.7
  - download at 0.1 % packet loss: 74 Mbit/s, OpenSpeedTest 79
  - upload at 1 % packet loss: 18.7 Mbit/s, OpenSpeedTest 19.6
  - upload server CPU behind nginx: 4.58 s/GB, OpenSpeedTest 3.94
  - browser CPU on a 100 Mbit/s line: 51.5 s/GB, LibreSpeed (Go) 37.8

### Speed

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-speed-chrome-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-speed-chrome-light.png" alt="How fast a connection can each test measure in Chrome? Download / Upload, Gbit/s: Graphite Meter 18.3 / 7.7; LibreSpeed (Go) 11.1 / 7.1; LibreSpeed (PHP) 11.2 / 7.1; LibreSpeed (Rust) 11.0 / 7.0; OpenSpeedTest 9.6 / 7.5." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-speed-firefox-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-speed-firefox-light.png" alt="How fast a connection can each test measure in Firefox? Download, second 4 to 6 / Upload, Gbit/s: Graphite Meter 5.9 / 9.0; LibreSpeed (Go) 2.1 / 5.7; LibreSpeed (PHP) 1.7 / 5.7; LibreSpeed (Rust) 2.2 / 5.7; OpenSpeedTest 3.3 / 6.5." width="700">
</picture>

Downloads in Firefox can start fast and get slower after a few seconds, and each test counts different seconds. The chart therefore shows what crossed the line from second 4 to 6 of every download. The uploads are the reported speeds. [Reported speeds](results/2026-12-24-ci-run-51492258296/#unshaped-throughput-and-client-cpu)

GitHub hands out runners with different CPUs at random, and the fastest model moves roughly two to four times as
much data through a browser as the slowest. Figures that depend on the CPU are therefore given for the same machine mix in every
run: the median for each of the five common CPU models, then their geometric mean, each model counting equally. Every tool runs
on every machine and gets the same treatment. This run had 6 × Xeon 6975P-C, 4 × EPYC 9V74, 3 × EPYC 7763, 1 × EPYC 9V45, 1 × Xeon 8573C. [Values for each CPU model](results/2026-12-24-ci-run-51492258296/#figures-by-runner-cpu)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-speed-10-gigabit-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-speed-10-gigabit-light.png" alt="How much of a 10 Gbit/s line do they reach in Chrome? Download / Upload, Gbit/s: Graphite Meter 9.6 / 7.5; LibreSpeed (Go) 9.4 / 7.4; LibreSpeed (PHP) 9.4 / 7.3; LibreSpeed (Rust) 9.4 / 7.4; OpenSpeedTest 9.0 / 7.7; iperf3 (reference) 9.6 / 9.6." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-speed-command-line-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-speed-command-line-light.png" alt="How fast are the command-line clients? Download / Upload, Gbit/s: Graphite Meter 114 / 205; LibreSpeed 27 / 17; iperf3 (reference) 32 / 60." width="700">
</picture>

There is no network card in this setup, so these speeds show what the software can handle, not what a real line delivers.

### Accuracy

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-accuracy-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-accuracy-light.png" alt="How far is the upload result from the real speed? In Chrome / In Firefox, %: Graphite Meter +0.1 % / +0.1 %; LibreSpeed (Go) -0.5 % / -4.1 %; LibreSpeed (PHP) -1.3 % / -4.6 %; LibreSpeed (Rust) -0.7 % / -4.3 %; OpenSpeedTest -0.4 % / -1.3 %." width="700">
</picture>

Download results differ from iperf3 by -0.3 to 0.0 % in Chrome and -2.0 to 0.0 % in Firefox. On a 30 Mbit/s upload line with a long queue, the Chrome uploads differ
by: Graphite Meter 0.0 %, LibreSpeed (Go) -4.6 %, LibreSpeed (PHP) +1.3 %, LibreSpeed (Rust) -4.8 %, OpenSpeedTest +2.0 %. [All differences](results/2026-12-24-ci-run-51492258296/#matched-1-gbits-agreement) · [Upload counter checks](results/2026-12-24-ci-run-51492258296/#upload-counter-checks) · [Latency](results/2026-12-24-ci-run-51492258296/#idle-latency-against-icmp)

### Lines that lose packets

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-loss-light-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-loss-light-light.png" alt="How much gets through when 0.1 % of packets get lost? Download / Upload, Mbit/s: Graphite Meter 74 / 78; LibreSpeed (Go) 61 / 46; LibreSpeed (PHP) 62 / 35; LibreSpeed (Rust) 62 / 53; OpenSpeedTest 79 / 76; iperf3 (reference) 51 / 46." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-loss-heavy-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-loss-heavy-light.png" alt="How much gets through when 1 % of packets get lost? Download / Upload, Mbit/s: Graphite Meter 19.2 / 18.7; LibreSpeed (Go) 16.1 / 9.6; LibreSpeed (PHP) 15.7 / 9.6; LibreSpeed (Rust) 16.7 / 9.8; OpenSpeedTest 19.1 / 19.6; iperf3 (reference) 12.3 / 12.8." width="700">
</picture>

A lost packet makes the sender slow down, so on these lines a transfer starts fast and gets slower for about four
seconds. Each test runs for its own length, opens its connections at its own times and leaves out its own part of the start. The
speed it reports therefore depends on that timing, not only on the server. The charts show what crossed the line from second 4 to 6 of every transfer instead,
measured by the bench in the same way for every tool ("Same seconds" in the tables). Tests that open more
connections usually get more through on such a line, whatever the server.

"Whole transfer" is the average speed on the line from start to end, measured by the bench without packet headers. A tool that
leaves out the fast start reports less than that.

**0.1 % of packets lost, 1 Gbit/s line, Chrome**

| Download / upload, Mbit/s | Same seconds | Reported by the tool | Whole transfer | Length (s) | Reported against whole transfer (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter | 74 / **78** | 88 / 92 | 115 / 105 | 11.3 / 13.1 | -22 / -12 |
| LibreSpeed (Go) | 61 / 46 | 98 / 51 | 120 / 66 | 6.9 / 10.3 | -16 / -13 |
| LibreSpeed (PHP) | 62 / 35 | 96 / 35 | 126 / 53 | 6.9 / 11.1 | -22 / -31 |
| LibreSpeed (Rust) | 62 / 53 | 94 / 61 | 115 / 75 | 6.9 / 10.0 | -18 / -17 |
| OpenSpeedTest | **79** / 76 | 78 / 86 | 101 / 106 | 14.7 / 12.7 | -23 / -16 |
| iperf3 (reference) | 51 / 46 | 50 / 48 | 82 / 75 | 12.3 / 12.2 | -38 / -35 |

**1 % of packets lost, 100 Mbit/s line, Chrome**

| Download / upload, Mbit/s | Same seconds | Reported by the tool | Whole transfer | Length (s) | Reported against whole transfer (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter | **19.2** / 18.7 | 19.6 / 19.8 | 22.5 / 20.7 | 11.3 / 13.0 | -13 / -4 |
| LibreSpeed (Go) | 16.1 / 9.6 | 16.9 / 9.7 | 18.4 / 10.3 | 11.3 / 15.9 | -6 / -9 |
| LibreSpeed (PHP) | 15.7 / 9.6 | 16.6 / 9.5 | 18.5 / 10.7 | 11.3 / 16.0 | -7 / -11 |
| LibreSpeed (Rust) | 16.7 / 9.8 | 17.0 / 9.6 | 18.7 / 10.6 | 11.2 / 15.8 | -6 / -7 |
| OpenSpeedTest | 19.1 / **19.6** | 19.6 / 21.1 | 21.4 / 21.2 | 14.7 / 12.5 | -8 / -3 |
| iperf3 (reference) | 12.3 / 12.8 | 12.7 / 12.9 | 15.0 / 14.8 | 12.3 / 12.2 | -14 / -15 |

### Server load

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-server-cpu-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-server-cpu-light.png" alt="How much work does the server have to do? Download / Upload, s/GB: Graphite Meter 0.06 / 0.06; LibreSpeed (Go) 0.25 / 3.55; LibreSpeed (PHP) 0.29 / 3.56; LibreSpeed (Rust) 0.20 / 2.57; OpenSpeedTest 0.11 / 2.90; iperf3 (reference) 0.20 / 2.76." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-server-memory-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-server-memory-light.png" alt="How much memory does the server need? 100 Mbit/s line / 1 Gbit/s line, MB: Graphite Meter 8.2 / 14.9; LibreSpeed (Go) 33.7 / 47.9; LibreSpeed (PHP) 64.2 / 78.5; LibreSpeed (Rust) 8.3 / 22.4; OpenSpeedTest 11.5 / 29.2; iperf3 (reference) 5.6 / 19.1." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-server-cpu-nginx-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-server-cpu-nginx-light.png" alt="How much work is it behind an nginx reverse proxy? Download / Upload, s/GB: Graphite Meter 0.51 / 4.58; LibreSpeed (PHP) 2.30 / 3.99; OpenSpeedTest 1.66 / 3.94." width="700">
</picture>

CPU time is divided by the data moved, so a longer test does not count as more work.
[Exact values](results/2026-12-24-ci-run-51492258296/#server-resources-at-1-gbits) · [CPU in every scenario](results/2026-12-24-ci-run-51492258296/server-cpu.md)

### Browser load

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/chart-browser-cpu-dark.png">
  <img src="results/2026-12-24-ci-run-51492258296/chart-browser-cpu-light.png" alt="How hard does each test make Chrome work? 100 Mbit/s line / No speed limit, s/GB: Graphite Meter 51.5 / 1.30; LibreSpeed (Go) 37.8 / 1.65; LibreSpeed (PHP) 38.8 / 1.66; LibreSpeed (Rust) 39.8 / 1.70; OpenSpeedTest 45.1 / 1.73." width="700">
</picture>

### More detail

[Full report and tested versions](results/2026-12-24-ci-run-51492258296) has every table, including HTTP/2, HTTP/3 and WebTransport, long distances and competing traffic.
**5,490 of 5,490** tests completed, 0 were dropped because the machine was busy. The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/8ed9a2a8604caddc391a257428d51678dc269196) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51492258296) · [Previous report](results/2026-12-22-ci-run-51183683006)

<!-- historic-trends-start -->
## History

**20 full runs** from 18.10.2026 to 24.12.2026, one point each. The correction for the
[mix of runner CPUs](#speed) applies to every run and tool. If a run had no machine with one of the five CPU models, that value is
estimated from how the model compared with the others in the remaining runs.

**The dashed line marks a change in how the bench measures, not in the tools.** Since 22.12.2026 the simulated network runs on its own
CPU cores ([#31](https://github.com/zR-JB/selfhosted-speedtest-bench/pull/31)). Before, part of its work, and of the servers' work, ran on the cores of the browser and slowed uploads.
That held back the other tools' uploads the most, and their upload rates rose a lot on that day. Do not compare speed or CPU values across the line.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-download-dark.png">
  <img src="results/history-download-light.png" alt="Has the fastest measurable download changed? Gbit/s, values in the table below." width="700">
</picture>

<details><summary>Values, Gbit/s</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | 15.5 | 11.5 | 11.5 | 11.1 | 10.7 |
| 19.10.2026 | 0.13.2 | 15.6 | 11.5 | 11.7 | 11.5 | 10.4 |
| 22.10.2026 | 0.13.4 | 18.7 | 11.6 | 11.6 | 11.7 | 10.9 |
| 01.11.2026 | 0.13.4 | 18.2 | 11.5 | 11.4 | 11.4 | 10.4 |
| 14.11.2026 | 0.14.3 | 18.0 | 11.3 | 11.4 | 11.4 | 10.3 |
| 15.11.2026 | 0.14.3 | 17.3 | 11.2 | 11.4 | 11.2 | 10.3 |
| 15.11.2026 | 0.14.3 | 18.3 | 11.3 | 11.2 | 11.3 | 10.4 |
| 22.11.2026 | 0.14.4 | 16.2 | 11.2 | 11.2 | 11.2 | 10.4 |
| 22.11.2026 | 0.14.5 | 15.7 | 11.4 | 11.5 | 11.3 | 10.4 |
| 02.12.2026 | 0.14.6 | 14.9 | 11.2 | 11.0 | 10.9 | 10.1 |
| 07.12.2026 | 0.14.7 | 15.7 | 11.2 | 11.3 | 11.2 | 10.3 |
| 08.12.2026 | 0.14.8 | 15.3 | 10.9 | 11.0 | 10.8 | 10.2 |
| 09.12.2026 | 0.14.9 | 15.1 | 11.3 | 11.2 | 11.3 | 10.3 |
| 09.12.2026 | 0.14.10 | 15.2 | 11.0 | 11.4 | 11.2 | 10.4 |
| 12.12.2026 | 0.14.11 | 15.6 | 11.5 | 11.6 | 11.5 | 10.7 |
| 14.12.2026 | 0.14.12 | 14.5 | 10.9 | 10.8 | 10.7 | 9.9 |
| 14.12.2026 | 0.14.13 | 14.7 | 11.2 | 11.1 | 11.1 | 10.1 |
| 20.12.2026 | 0.14.14 | 15.6 | 11.5 | 11.5 | 11.5 | 10.6 |
| 22.12.2026 | 0.15.0 | 18.7 | 12.0 | 11.9 | 12.1 | 10.5 |
| 24.12.2026 | 0.16.0 | 18.3 | 11.1 | 11.2 | 11.0 | 9.6 |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-upload-dark.png">
  <img src="results/history-upload-light.png" alt="Has the fastest measurable upload changed? Gbit/s, values in the table below." width="700">
</picture>

<details><summary>Values, Gbit/s</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | 5.2 | 5.1 | 5.1 | 5.0 | 5.3 |
| 19.10.2026 | 0.13.2 | 5.2 | 5.1 | 5.1 | 5.0 | 5.3 |
| 22.10.2026 | 0.13.4 | 6.4 | 5.2 | 5.2 | 5.2 | 5.5 |
| 01.11.2026 | 0.13.4 | 6.1 | 5.1 | 5.1 | 5.1 | 5.3 |
| 14.11.2026 | 0.14.3 | 5.8 | 5.1 | 5.1 | 5.0 | 5.3 |
| 15.11.2026 | 0.14.3 | 5.8 | 5.0 | 5.0 | 5.0 | 5.2 |
| 15.11.2026 | 0.14.3 | 6.0 | 5.1 | 5.1 | 5.1 | 5.3 |
| 22.11.2026 | 0.14.4 | 5.9 | 5.1 | 5.0 | 5.0 | 5.2 |
| 22.11.2026 | 0.14.5 | 5.9 | 5.1 | 5.1 | 5.0 | 5.3 |
| 02.12.2026 | 0.14.6 | 5.9 | 5.0 | 4.9 | 4.9 | 5.2 |
| 07.12.2026 | 0.14.7 | 6.6 | 5.0 | 5.0 | 5.0 | 5.2 |
| 08.12.2026 | 0.14.8 | 6.5 | 4.9 | 4.9 | 4.9 | 5.1 |
| 09.12.2026 | 0.14.9 | 6.7 | 5.1 | 5.1 | 5.0 | 5.3 |
| 09.12.2026 | 0.14.10 | 6.7 | 5.0 | 5.0 | 5.0 | 5.2 |
| 12.12.2026 | 0.14.11 | 7.1 | 5.2 | 5.2 | 5.2 | 5.4 |
| 14.12.2026 | 0.14.12 | 5.8 | 5.0 | 4.9 | 4.9 | 5.1 |
| 14.12.2026 | 0.14.13 | 6.0 | 5.0 | 5.0 | 5.0 | 5.2 |
| 20.12.2026 | 0.14.14 | 6.7 | 5.1 | 5.1 | 5.1 | 5.3 |
| 22.12.2026 | 0.15.0 | 7.7 | 7.5 | 7.6 | 7.5 | 8.0 |
| 24.12.2026 | 0.16.0 | 7.7 | 7.1 | 7.1 | 7.0 | 7.5 |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-server-cpu-dark.png">
  <img src="results/history-server-cpu-light.png" alt="Has the server's work for an upload changed? s/GB, values in the table below." width="700">
</picture>

<details><summary>Values, s/GB</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | — | — | — | — | — |
| 19.10.2026 | 0.13.2 | — | — | — | — | — |
| 22.10.2026 | 0.13.4 | — | — | — | — | — |
| 01.11.2026 | 0.13.4 | 4.64 | 5.14 | 5.60 | 3.95 | 3.99 |
| 14.11.2026 | 0.14.3 | 4.41 | 4.95 | 5.65 | 4.26 | 3.78 |
| 15.11.2026 | 0.14.3 | 4.84 | 5.08 | 5.67 | 4.22 | 3.94 |
| 15.11.2026 | 0.14.3 | 4.63 | 5.08 | 5.89 | 4.17 | 4.09 |
| 22.11.2026 | 0.14.4 | 1.13 | 5.18 | 5.87 | 4.28 | 3.82 |
| 22.11.2026 | 0.14.5 | 0.46 | 5.25 | 5.85 | 4.18 | 4.11 |
| 02.12.2026 | 0.14.6 | 0.46 | 5.26 | 5.67 | 4.08 | 3.47 |
| 07.12.2026 | 0.14.7 | 0.42 | 5.44 | 5.80 | 4.02 | 3.91 |
| 08.12.2026 | 0.14.8 | 0.43 | 5.67 | 5.68 | 3.91 | 3.81 |
| 09.12.2026 | 0.14.9 | 0.35 | 5.27 | 5.60 | 3.79 | 3.47 |
| 09.12.2026 | 0.14.10 | 0.34 | 5.41 | 5.59 | 3.98 | 3.95 |
| 12.12.2026 | 0.14.11 | 0.28 | 5.27 | 5.41 | 3.89 | 3.70 |
| 14.12.2026 | 0.14.12 | 0.32 | 5.44 | 5.56 | 4.30 | 3.63 |
| 14.12.2026 | 0.14.13 | 0.31 | 5.30 | 5.70 | 4.04 | 3.47 |
| 20.12.2026 | 0.14.14 | 0.09 | 5.44 | 5.79 | 4.21 | 4.16 |
| 22.12.2026 | 0.15.0 | 0.06 | 3.62 | 3.60 | 2.64 | 2.89 |
| 24.12.2026 | 0.16.0 | 0.06 | 3.55 | 3.56 | 2.57 | 2.90 |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-memory-dark.png">
  <img src="results/history-memory-light.png" alt="Has the server's memory use changed? MB, values in the table below." width="700">
</picture>

<details><summary>Values, MB</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | 25.1 | 53.4 | 80.6 | 22.5 | 29.2 |
| 19.10.2026 | 0.13.2 | 25.2 | 53.5 | 80.7 | 22.6 | 29.1 |
| 22.10.2026 | 0.13.4 | 15.6 | 53.3 | 81.7 | 22.7 | 29.2 |
| 01.11.2026 | 0.13.4 | 15.2 | 48.1 | 80.2 | 22.7 | 29.1 |
| 14.11.2026 | 0.14.3 | 15.1 | 48.1 | 80.3 | 22.5 | 29.3 |
| 15.11.2026 | 0.14.3 | 15.0 | 48.2 | 80.3 | 22.5 | 29.4 |
| 15.11.2026 | 0.14.3 | 14.9 | 48.1 | 80.1 | 22.5 | 29.4 |
| 22.11.2026 | 0.14.4 | 17.3 | 48.2 | 79.9 | 22.5 | 29.3 |
| 22.11.2026 | 0.14.5 | 20.1 | 48.2 | 80.2 | 22.5 | 29.3 |
| 02.12.2026 | 0.14.6 | 28.8 | 48.1 | 77.8 | 22.6 | 29.5 |
| 07.12.2026 | 0.14.7 | 31.2 | 48.2 | 78.4 | 22.5 | 29.5 |
| 08.12.2026 | 0.14.8 | 24.8 | 48.1 | 78.4 | 22.6 | 29.5 |
| 09.12.2026 | 0.14.9 | 25.4 | 48.2 | 78.1 | 22.5 | 29.3 |
| 09.12.2026 | 0.14.10 | 22.5 | 48.1 | 78.1 | 22.6 | 29.5 |
| 12.12.2026 | 0.14.11 | 20.8 | 48.2 | 78.0 | 22.6 | 29.4 |
| 14.12.2026 | 0.14.12 | 15.6 | 48.2 | 77.9 | 22.6 | 29.5 |
| 14.12.2026 | 0.14.13 | 15.8 | 48.1 | 78.1 | 22.6 | 29.4 |
| 20.12.2026 | 0.14.14 | 15.7 | 48.1 | 78.0 | 22.5 | 29.4 |
| 22.12.2026 | 0.15.0 | 15.2 | 48.0 | 78.6 | 22.4 | 29.2 |
| 24.12.2026 | 0.16.0 | 14.9 | 47.9 | 78.5 | 22.4 | 29.2 |

</details>

### Compared on the same machine

Each machine runs every tool. Comparing a tool with OpenSpeedTest on the same machine removes much of the difference between machines, but
the gap itself can depend on the CPU, so the mix of a run still plays a part. Each point is the median of the differences. The line at #31
still applies: it changed the tools' results by different amounts.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-relative-download-dark.png">
  <img src="results/history-relative-download-light.png" alt="Who downloads faster on the same machine? % from OpenSpeedTest, values in the table below." width="700">
</picture>

<details><summary>Values, % from OpenSpeedTest</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | 33 | 10 | 14 | 13 | 0 |
| 19.10.2026 | 0.13.2 | 34 | 10 | 13 | 11 | 0 |
| 22.10.2026 | 0.13.4 | 55 | 8 | 9 | 8 | 0 |
| 01.11.2026 | 0.13.4 | 77 | 10 | 11 | 10 | 0 |
| 14.11.2026 | 0.14.3 | 62 | 8 | 11 | 10 | 0 |
| 15.11.2026 | 0.14.3 | 70 | 8 | 7 | 10 | 0 |
| 15.11.2026 | 0.14.3 | 66 | 7 | 5 | 7 | 0 |
| 22.11.2026 | 0.14.4 | 73 | 4 | 3 | 2 | 0 |
| 22.11.2026 | 0.14.5 | 68 | 7 | 8 | 5 | 0 |
| 02.12.2026 | 0.14.6 | 54 | 7 | 9 | 8 | 0 |
| 07.12.2026 | 0.14.7 | 69 | 8 | 8 | 5 | 0 |
| 08.12.2026 | 0.14.8 | 40 | 6 | 8 | 5 | 0 |
| 09.12.2026 | 0.14.9 | 65 | 6 | 6 | 5 | 0 |
| 09.12.2026 | 0.14.10 | 55 | 5 | 6 | 4 | 0 |
| 12.12.2026 | 0.14.11 | 64 | 5 | 6 | 5 | 0 |
| 14.12.2026 | 0.14.12 | 81 | 5 | 4 | 5 | 0 |
| 14.12.2026 | 0.14.13 | 60 | 8 | 9 | 8 | 0 |
| 20.12.2026 | 0.14.14 | 82 | 5 | 4 | 2 | 0 |
| 22.12.2026 | 0.15.0 | 77 | 11 | 11 | 13 | 0 |
| 24.12.2026 | 0.16.0 | 93 | 16 | 15 | 14 | 0 |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-relative-upload-dark.png">
  <img src="results/history-relative-upload-light.png" alt="Who uploads faster on the same machine? % from OpenSpeedTest, values in the table below." width="700">
</picture>

<details><summary>Values, % from OpenSpeedTest</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | 7 | -5 | -5 | -6 | 0 |
| 19.10.2026 | 0.13.2 | 8 | -4 | -5 | -6 | 0 |
| 22.10.2026 | 0.13.4 | 25 | -4 | -3 | -5 | 0 |
| 01.11.2026 | 0.13.4 | 25 | -3 | -3 | -5 | 0 |
| 14.11.2026 | 0.14.3 | 16 | -4 | -5 | -5 | 0 |
| 15.11.2026 | 0.14.3 | 17 | -3 | -4 | -3 | 0 |
| 15.11.2026 | 0.14.3 | 17 | -3 | -3 | -4 | 0 |
| 22.11.2026 | 0.14.4 | 22 | -4 | -4 | -4 | 0 |
| 22.11.2026 | 0.14.5 | 6 | -5 | -5 | -4 | 0 |
| 02.12.2026 | 0.14.6 | 9 | -4 | -4 | -4 | 0 |
| 07.12.2026 | 0.14.7 | 25 | -3 | -3 | -5 | 0 |
| 08.12.2026 | 0.14.8 | 27 | -4 | -3 | -4 | 0 |
| 09.12.2026 | 0.14.9 | 29 | -3 | -3 | -4 | 0 |
| 09.12.2026 | 0.14.10 | 28 | -3 | -4 | -3 | 0 |
| 12.12.2026 | 0.14.11 | 27 | -3 | -3 | -3 | 0 |
| 14.12.2026 | 0.14.12 | 18 | -4 | -4 | -4 | 0 |
| 14.12.2026 | 0.14.13 | 18 | -3 | -4 | -4 | 0 |
| 20.12.2026 | 0.14.14 | 24 | -3 | -3 | -3 | 0 |
| 22.12.2026 | 0.15.0 | -8 | -2 | -2 | -3 | 0 |
| 24.12.2026 | 0.16.0 | 0 | -2 | -4 | -2 | 0 |

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-relative-download-cpu-dark.png">
  <img src="results/history-relative-download-cpu-light.png" alt="Whose server works less for a download? % from OpenSpeedTest, values in the table below." width="700">
</picture>

<details><summary>Values, % from OpenSpeedTest</summary>

| Run | Graphite Meter version | Graphite Meter | LibreSpeed (Go) | LibreSpeed (PHP) | LibreSpeed (Rust) | OpenSpeedTest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18.10.2026 | 0.13.1 | — | — | — | — | — |
| 19.10.2026 | 0.13.2 | — | — | — | — | — |
| 22.10.2026 | 0.13.4 | — | — | — | — | — |
| 01.11.2026 | 0.13.4 | 49 | 95 | 85 | 69 | 0 |
| 14.11.2026 | 0.14.3 | 87 | 106 | 107 | 65 | 0 |
| 15.11.2026 | 0.14.3 | 123 | 143 | 160 | 130 | 0 |
| 15.11.2026 | 0.14.3 | 126 | 90 | 137 | 77 | 0 |
| 22.11.2026 | 0.14.4 | 85 | 155 | 182 | 133 | 0 |
| 22.11.2026 | 0.14.5 | 94 | 170 | 197 | 121 | 0 |
| 02.12.2026 | 0.14.6 | 43 | 145 | 137 | 92 | 0 |
| 07.12.2026 | 0.14.7 | -13 | 139 | 162 | 128 | 0 |
| 08.12.2026 | 0.14.8 | -6 | 104 | 120 | 55 | 0 |
| 09.12.2026 | 0.14.9 | 40 | 163 | 181 | 125 | 0 |
| 09.12.2026 | 0.14.10 | 40 | 135 | 159 | 117 | 0 |
| 12.12.2026 | 0.14.11 | 31 | 177 | 234 | 125 | 0 |
| 14.12.2026 | 0.14.12 | 38 | 140 | 188 | 125 | 0 |
| 14.12.2026 | 0.14.13 | 17 | 114 | 128 | 95 | 0 |
| 20.12.2026 | 0.14.14 | 58 | 177 | 225 | 148 | 0 |
| 22.12.2026 | 0.15.0 | -40 | 109 | 149 | 86 | 0 |
| 24.12.2026 | 0.16.0 | -40 | 134 | 141 | 85 | 0 |

</details>
<!-- historic-trends-end -->

## What runs

| Tool | Server / client | Streams (down / up) | Duration | Rate & latency |
| --- | --- | --- | --- | --- |
| Graphite Meter | `ghcr.io/zr-jb/graphite-meter`, defaults | 6 / 6 (H1) · 1 / 4 (H2) · 1 / 2 (H3) · 1 / 1 (WT) | Up to 10 s (early stop) | Payload rate · idle + loaded latency |
| LibreSpeed (PHP) | `ghcr.io/librespeed/speedtest` (`latest`), classic page | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| LibreSpeed (Go) | Release binary + bundled `settings.toml`, embedded page | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| LibreSpeed (Rust) | `ghcr.io/librespeed/speedtest-rust`, defaults | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| OpenSpeedTest | `openspeedtest/latest` (nginx, HTTP/1.1), `?clean` | 6 / 6 | 12 s fixed | Payload rate (`?clean` = 1.00) · idle latency |
| Graphite Meter Terminal | Release binary (`--report`) against GM server | 6 / 6 (H1) · 1 / 4 (H2) · 1 / 1 (H3) | 10 s fixed | Payload rate · idle + loaded latency |
| LibreSpeed CLI | Release binary (`--json`) against LibreSpeed PHP | 3 / 3 | 15 s fixed | Payload rate · idle latency |
| iperf3 (reference) | Upstream `iperf3` TCP receiver | 4 / 4 | 10 s (+2 s omit) | Payload rate · no latency |

- **HTTP/1.1 connection pool:** On HTTP/1.1, Graphite Meter uses all 6 browser connections per origin because its WebSocket probes (`/ws/ping`) and upload receiver feed (`/ws/progress`) sit outside the 6-connection HTTP/1.1 pool (Chromium's separate `kWebSocket` pool; detached via `TakeTransport` in Firefox), while Firefox loaded HTTP/1.1 `HEAD /probe` Resource Timing rides Firefox's urgent-start/excessive connection slot. Lane 6 starts deferred on upload and yields on demand if an HTTP checkpoint or recovery check needs a slot.
- **Pins & browser setup:** Exact versions, image digests, browser builds, and checksums are pinned in [`pins.json`](pins.json) and recorded in each run's manifest. Browsers run headed under Xvfb with a fresh profile per run.
- **Variants:** Without-loaded-latency profiles run Graphite Meter with `--stages download,upload` (idle & loaded probes disabled). TLS transport variants (Graphite Meter H2/H3/WebTransport, LibreSpeed Go H2, OpenSpeedTest H2) use one self-signed certificate per job in Chrome and forced ALPN in the terminal client; Firefox is omitted from QUIC/H2 TLS cells due to test-cert/worker limits.

[Graphite Meter browser defaults](https://github.com/zR-JB/graphite-meter/blob/v0.14.9/client/src/app/preferences.ts) ·
[Graphite Meter terminal flags](https://github.com/zR-JB/graphite-meter/blob/v0.14.9/docs/TERMINAL.md#flags) ·
[LibreSpeed web worker](https://github.com/librespeed/speedtest/blob/v6.3.2/speedtest_worker.js) ·
[LibreSpeed CLI flags](https://github.com/librespeed/speedtest-cli/blob/v1.0.15/main.go) ·
[OpenSpeedTest defaults](https://github.com/openspeedtest/Speed-Test/blob/f4263546f50694a154fdd27a03000390949068df/index.html)

## How it works

```
 client container            shaper container                server container
 (browser, CLI, iperf3) <-veth-> tc: netem + tbf <-veth-> (one tool, fresh each run)
   10.71.1.10        cl: shapes downloads | sv: shapes uploads      10.71.2.10
```

On the four-core runners the shaper, the server and the client each have their own cores, and every veth end receives on
its container's cores. Without that, the shaper's per-packet work settles on the server's or the client's core by chance
and is charged to that tool's CPU time.

- **Isolation & shaping:** Each role runs in its own Linux network namespace (`--network none`), joined by direct 1,500-byte MTU veth pairs with fixed per-role CPU sets and memory caps. The shaper splits RTT across both sides (`netem`), applies the rate (`tbf`), and queues with `fq_codel` or fixed-depth FIFO. Offloads are off up to 1 Gbit/s and under packet loss, and on for 10/25/40 Gbit/s and unshaped paths.
- **Pass ordering & host-noise filtering:** Every VM runs two passes across all scenarios (second pass reverses tool order) with a separate seed. A whole pass is discarded if pre- or post-pass CPU probes exceed 125% of that VM's median, hypervisor CPU steal exceeds 5%, or the clean-link `iperf3` control falls below 75% of the modeled ceiling.
- **Comparability & automation:** Tools keep their own durations and stream counts; adapters ([`bench/driver/adapters`](bench/driver/adapters)) press each UI's start button or parse native CLI reports, with `iperf3` serving as the receiver-side reference. Campaigns run monthly ([`bench.yml`](.github/workflows/bench.yml)) and on pin updates ([`watch.yml`](.github/workflows/watch.yml)), gated by [`smoke.yml`](.github/workflows/smoke.yml) and published automatically by [`publish-report.yml`](.github/workflows/publish-report.yml).

| Measure | Definition & reference |
| --- | --- |
| Throughput | Modeled TCP payload ceiling (`1,448 / 1,514` Ethernet frame with IPv4 + TCP timestamps) where `iperf3` reaches it; otherwise compared against same-pass `iperf3` and peer tools, except where the speed falls during a transfer (next row). |
| Speed that falls during a transfer (packet loss, Firefox downloads without a speed limit) | What the shaper delivered from second 4 to second 6 of each transfer, without packet headers, the same for every tool. By then the way a tool started matters little (6 to 9 % in the lab), and the transfers are still running. Recorded for runs after 22.12.2026. The speeds the tools report are listed too, but not ranked. |
| Runner-limited figures | Speed above 1 Gbit/s and CPU per GB: median per CPU model, then the geometric mean of the five common models, each weighted equally, so that runs with different machines compare. |
| Idle & loaded latency | Idle baseline = minimum of 10 ICMP pings before each pass. On FIFO paths, loaded RTT reference = idle baseline + 100 ms-sampled median FIFO queue delay (`fq_codel` has no equivalent loaded reference). |
| Independent transfer rate | Passive server-interface byte counter during sustained intervals (includes protocol overhead; distinct timing window from the app). |
| Server CPU & RAM | Server container cgroup v2 CPU seconds per GB moved (split into download/upload/other phases at 100 ms intervals) and per-run `memory.peak` (behind-nginx sums both containers' peaks). |
| Client CPU | CPU seconds per shaper GB: browser process tree for browser runs, and container cgroup v2 CPU + peak memory for native terminal clients and `iperf3` (from November 2026 onward). |

Scenarios live in [`scenarios.json`](scenarios.json) (100 Mbit/s, 1/10/25/40 Gbit/s, 300/30 FIFO, 1% & 0.1% loss, 160 ms RTT, competing traffic, nginx reverse proxy, two-server catalogue, unshaped). Virtual links cannot capture real NIC, Wi-Fi, or switch behaviour. (Earlier single-pass receiver-counter smoke validation: [`results/2026-11-14-upload-counter-smoke.json`](results/2026-11-14-upload-counter-smoke.json).)

## Run it

Requires Linux with cgroup v2, Podman (`SB_ROOTFUL=1` for rootful), Node 22+, `nsenter`, `ethtool`, `curl`, `unzip`, and `xz`. Use `SB_PREFIX`, `SB_CPUSETS`, and `SB_PIN_OVERRIDES` for isolated or custom-build runs.

```sh
node bench/run.js --scenarios accuracy-100 --reps 1
node bench/summarize.js results/local-*
node bench/phases.js results/local-*
```
