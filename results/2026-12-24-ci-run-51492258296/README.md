# GitHub runner benchmark, 24.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 8ed9a2a8604caddc391a257428d51678dc269196](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/8ed9a2a8604caddc391a257428d51678dc269196) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51492258296)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-22-ci-run-51183683006)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 51492258296 --from-archive --rerender` from the repository root.
The renderer needs only Python 3. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 51492258296 /path/to/artifacts --rerender` while they remain available.

## Charts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./speed-dark.svg">
  <img src="./speed-light.svg" alt="Speed on fast lines. No limit, Chrome, Download, Gbit/s: Graphite Meter 18.4 (clear lead), LibreSpeed Go 11.2, LibreSpeed PHP 11.2, LibreSpeed Rust 11.0, OpenSpeedTest 9.7. No limit, Chrome, Upload, Gbit/s: Graphite Meter 7.5, LibreSpeed Go 7.1, LibreSpeed PHP 7.1, LibreSpeed Rust 7.0, OpenSpeedTest 7.6. No limit, Firefox, Download, Gbit/s: Graphite Meter 5.9 (clear lead), LibreSpeed Go 2.1, LibreSpeed PHP 1.7, LibreSpeed Rust 2.2, OpenSpeedTest 3.3. No limit, Firefox, Upload, Gbit/s: Graphite Meter 9.1 (clear lead), LibreSpeed Go 5.7, LibreSpeed PHP 5.8, LibreSpeed Rust 5.7, OpenSpeedTest 6.6. 10 Gbit/s line, Chrome, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.4, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.0. 10 Gbit/s line, Chrome, Upload, Gbit/s: Graphite Meter 7.6, LibreSpeed Go 7.4, LibreSpeed PHP 7.3, LibreSpeed Rust 7.4, OpenSpeedTest 7.8. 10 Gbit/s line, Firefox, Download, Gbit/s: Graphite Meter 5.9 (clear lead), LibreSpeed Go 2.3, LibreSpeed PHP 2.3, LibreSpeed Rust 2.4, OpenSpeedTest 3.3. 10 Gbit/s line, Firefox, Upload, Gbit/s: Graphite Meter 8.1 (clear lead), LibreSpeed Go 6.1, LibreSpeed PHP 6.1, LibreSpeed Rust 6.1, OpenSpeedTest 6.9" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./loss-dark.svg">
  <img src="./loss-light.svg" alt="Speed with packet loss. 0.1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 64, LibreSpeed PHP 65, LibreSpeed Rust 65, OpenSpeedTest 82. 0.1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 81, LibreSpeed Go 48, LibreSpeed PHP 37, LibreSpeed Rust 56, OpenSpeedTest 80. 0.1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 76, LibreSpeed Go 81, LibreSpeed PHP 82, LibreSpeed Rust 82, OpenSpeedTest 84. 0.1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 78, LibreSpeed Go 38, LibreSpeed PHP 41, LibreSpeed Rust 41, OpenSpeedTest 83. 1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 20.1, LibreSpeed Go 16.8, LibreSpeed PHP 16.4, LibreSpeed Rust 17.5, OpenSpeedTest 20.0. 1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 10.0, LibreSpeed PHP 10.0, LibreSpeed Rust 10.2, OpenSpeedTest 20.5. 1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 20.0, LibreSpeed PHP 20.4, LibreSpeed Rust 20.2, OpenSpeedTest 20.2. 1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 20.4, LibreSpeed Go 10.0, LibreSpeed PHP 9.8, LibreSpeed Rust 10.2, OpenSpeedTest 20.1" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./distance-dark.svg">
  <img src="./distance-light.svg" alt="Long distance and a shared line. 160 ms ping, Chrome, Download, Mbit/s: Graphite Meter 281, LibreSpeed Go 278, LibreSpeed PHP 281, LibreSpeed Rust 280, OpenSpeedTest 275. 160 ms ping, Chrome, Upload, Mbit/s: Graphite Meter 268, LibreSpeed Go 229, LibreSpeed PHP 237, LibreSpeed Rust 237, OpenSpeedTest 282. 160 ms ping, Firefox, Download, Mbit/s: Graphite Meter 285, LibreSpeed Go 276, LibreSpeed PHP 284, LibreSpeed Rust 288, OpenSpeedTest 267. 160 ms ping, Firefox, Upload, Mbit/s: Graphite Meter 270, LibreSpeed Go 245, LibreSpeed PHP 232, LibreSpeed Rust 229, OpenSpeedTest 281. Line shared with another transfer, Chrome, Download, Mbit/s: Graphite Meter 84, LibreSpeed Go 79, LibreSpeed PHP 79, LibreSpeed Rust 79, OpenSpeedTest 82. Line shared with another transfer, Chrome, Upload, Mbit/s: Graphite Meter 84, LibreSpeed Go 74, LibreSpeed PHP 73, LibreSpeed Rust 73, OpenSpeedTest 84. Line shared with another transfer, Firefox, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 81, LibreSpeed PHP 81, LibreSpeed Rust 81, OpenSpeedTest 82. Line shared with another transfer, Firefox, Upload, Mbit/s: Graphite Meter 83, LibreSpeed Go 74, LibreSpeed PHP 74, LibreSpeed Rust 73, OpenSpeedTest 84" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./agreement-dark.svg">
  <img src="./agreement-light.svg" alt="Reported speed and latency. Reported speed on a 1 Gbit/s line, Chrome, Download: Graphite Meter 0.02, LibreSpeed Go 0.26, LibreSpeed PHP 0.26, LibreSpeed Rust 0.25, OpenSpeedTest 0.12. Reported speed on a 1 Gbit/s line, Chrome, Upload: Graphite Meter 0.10, LibreSpeed Go 0.51, LibreSpeed PHP 1.20, LibreSpeed Rust 0.57, OpenSpeedTest 0.46. Reported speed on a 1 Gbit/s line, Firefox, Download: Graphite Meter 0.04, LibreSpeed Go 2.24, LibreSpeed PHP 1.98, LibreSpeed Rust 2.20, OpenSpeedTest 0.19. Reported speed on a 1 Gbit/s line, Firefox, Upload: Graphite Meter 0.10 (clear lead), LibreSpeed Go 3.92, LibreSpeed PHP 4.54, LibreSpeed Rust 4.33, OpenSpeedTest 1.39. Upload with a long queue, Chrome: Graphite Meter 0.12, LibreSpeed Go 4.70, LibreSpeed PHP 1.69, LibreSpeed Rust 5.11, OpenSpeedTest 1.71. Upload with a long queue, Firefox: Graphite Meter 0.18, LibreSpeed Go 3.27, LibreSpeed PHP 3.23, LibreSpeed Rust 1.82, OpenSpeedTest 2.22. Idle latency, Chrome: Graphite Meter 0.0, LibreSpeed Go −0.1, LibreSpeed PHP +0.1, LibreSpeed Rust −0.1, OpenSpeedTest −0.1. Idle latency, Firefox: Graphite Meter −0.2, LibreSpeed Go +0.8, LibreSpeed PHP +1.3, LibreSpeed Rust +1.1, OpenSpeedTest 0.0" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./server-dark.svg">
  <img src="./server-light.svg" alt="Server CPU and memory. Server CPU, HTTP/1.1, no encryption, Download, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 0.25, LibreSpeed PHP 0.29, LibreSpeed Rust 0.20, OpenSpeedTest 0.11. Server CPU, HTTP/1.1, no encryption, Upload, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 3.55, LibreSpeed PHP 3.56, LibreSpeed Rust 2.57, OpenSpeedTest 2.90. Server CPU, HTTP/2, TLS, Download, CPU s per GB: Graphite Meter 0.81, LibreSpeed Go 1.15, OpenSpeedTest 0.90. Server CPU, HTTP/2, TLS, Upload, CPU s per GB: Graphite Meter 4.22, LibreSpeed Go 4.37, OpenSpeedTest 4.23. Server CPU, HTTP/1.1 behind nginx, nginx included, Download, CPU s per GB: Graphite Meter 0.51 (clear lead), LibreSpeed PHP 2.30, OpenSpeedTest 1.66. Server CPU, HTTP/1.1 behind nginx, nginx included, Upload, CPU s per GB: Graphite Meter 4.58, LibreSpeed PHP 3.99, OpenSpeedTest 3.94. Server memory, direct, : Graphite Meter 15 (clear lead), LibreSpeed Go 48, LibreSpeed PHP 78, LibreSpeed Rust 22, OpenSpeedTest 29. Server memory behind nginx, : Graphite Meter 40 (clear lead), LibreSpeed PHP 622, OpenSpeedTest 218" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./browser-dark.svg">
  <img src="./browser-light.svg" alt="Browser CPU. 100 Mbit/s line, Chrome, Whole test, CPU s: Graphite Meter 8.5, LibreSpeed Go 7.4, LibreSpeed PHP 7.6, LibreSpeed Rust 7.8, OpenSpeedTest 15.5. 100 Mbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 51.5, LibreSpeed Go 37.8, LibreSpeed PHP 38.8, LibreSpeed Rust 39.8, OpenSpeedTest 45.1. 100 Mbit/s line, Firefox, Whole test, CPU s: Graphite Meter 13.3, LibreSpeed Go 9.0, LibreSpeed PHP 9.1, LibreSpeed Rust 9.2, OpenSpeedTest 22.0. 100 Mbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 79.9, LibreSpeed Go 47.6, LibreSpeed PHP 47.8, LibreSpeed Rust 47.9, OpenSpeedTest 63.8. 1 Gbit/s line, Chrome, Whole test, CPU s: Graphite Meter 15.0, LibreSpeed Go 14.5, LibreSpeed PHP 14.6, LibreSpeed Rust 14.7, OpenSpeedTest 29.4. 1 Gbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 9.4, LibreSpeed Go 7.8, LibreSpeed PHP 7.8, LibreSpeed Rust 8.1, OpenSpeedTest 8.7. 1 Gbit/s line, Firefox, Whole test, CPU s: Graphite Meter 19.1, LibreSpeed Go 16.6, LibreSpeed PHP 16.6, LibreSpeed Rust 16.6, OpenSpeedTest 37.0. 1 Gbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 12.0, LibreSpeed Go 9.6, LibreSpeed PHP 9.7, LibreSpeed Rust 9.8, OpenSpeedTest 11.1. No limit, Chrome, Whole test, CPU s: Graphite Meter 46.2, LibreSpeed Go 27.8, LibreSpeed PHP 28.0, LibreSpeed Rust 28.2, OpenSpeedTest 50.3. No limit, Chrome, Per GB transferred, CPU s: Graphite Meter 1.3 (clear lead), LibreSpeed Go 1.6, LibreSpeed PHP 1.7, LibreSpeed Rust 1.7, OpenSpeedTest 1.7. No limit, Firefox, Whole test, CPU s: Graphite Meter 46.5, LibreSpeed Go 32.0, LibreSpeed PHP 32.0, LibreSpeed Rust 32.3, OpenSpeedTest 53.9. No limit, Firefox, Per GB transferred, CPU s: Graphite Meter 2.2 (clear lead), LibreSpeed Go 3.9, LibreSpeed PHP 3.9, LibreSpeed Rust 3.9, OpenSpeedTest 3.4" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./http-dark.svg">
  <img src="./http-light.svg" alt="HTTP versions. 10 Gbit/s line, HTTP/1.1, no encryption, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.4, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.0. 10 Gbit/s line, HTTP/1.1, no encryption, Upload, Gbit/s: Graphite Meter 7.6, LibreSpeed Go 7.4, LibreSpeed PHP 7.3, LibreSpeed Rust 7.4, OpenSpeedTest 7.8. 10 Gbit/s line, HTTP/2, TLS, Download, Gbit/s: Graphite Meter 5.8, LibreSpeed Go 5.1, OpenSpeedTest 5.3. 10 Gbit/s line, HTTP/2, TLS, Upload, Gbit/s: Graphite Meter 4.3, LibreSpeed Go 3.1, OpenSpeedTest 4.3. 10 Gbit/s line, HTTP/3, TLS, Download, Gbit/s: Graphite Meter 2.3. 10 Gbit/s line, HTTP/3, TLS, Upload, Gbit/s: Graphite Meter 2.0. 10 Gbit/s line, WebTransport, TLS, Download, Gbit/s: Graphite Meter 2.4. 10 Gbit/s line, WebTransport, TLS, Upload, Gbit/s: Graphite Meter 1.6. 0.1 % packet loss, HTTP/1.1, no encryption, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 64, LibreSpeed PHP 65, LibreSpeed Rust 65, OpenSpeedTest 82. 0.1 % packet loss, HTTP/1.1, no encryption, Upload, Mbit/s: Graphite Meter 81, LibreSpeed Go 48, LibreSpeed PHP 37, LibreSpeed Rust 56, OpenSpeedTest 80. 0.1 % packet loss, HTTP/2, TLS, Download, Mbit/s: Graphite Meter 12, LibreSpeed Go 11, OpenSpeedTest 12. 0.1 % packet loss, HTTP/2, TLS, Upload, Mbit/s: Graphite Meter 13, LibreSpeed Go 12, OpenSpeedTest 13. 0.1 % packet loss, HTTP/3, TLS, Download, Mbit/s: Graphite Meter 79. 0.1 % packet loss, HTTP/3, TLS, Upload, Mbit/s: Graphite Meter 23. 0.1 % packet loss, WebTransport, TLS, Download, Mbit/s: Graphite Meter 83. 0.1 % packet loss, WebTransport, TLS, Upload, Mbit/s: Graphite Meter 597" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./terminal-dark.svg">
  <img src="./terminal-light.svg" alt="Terminal clients. No limit, Download, Gbit/s: Graphite Meter 114 (clear lead), … over HTTP/2 15, … over HTTP/3 6, LibreSpeed CLI 28, iperf3 32. No limit, Upload, Gbit/s: Graphite Meter 209 (clear lead), … over HTTP/2 14, … over HTTP/3 7, LibreSpeed CLI 18, iperf3 61. 10 Gbit/s line, Download, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.1, … over HTTP/3 5.9, LibreSpeed CLI 9.6, iperf3 9.6. 10 Gbit/s line, Upload, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.6, … over HTTP/3 7.1, LibreSpeed CLI 8.4, iperf3 9.6. 0.1 % packet loss, Download, Mbit/s: Graphite Meter 79, … over HTTP/2 13, … over HTTP/3 99, LibreSpeed CLI 40, iperf3 53. 0.1 % packet loss, Upload, Mbit/s: Graphite Meter 79, … over HTTP/2 12, … over HTTP/3 110, LibreSpeed CLI 39, iperf3 48" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./history-dark.svg">
  <img src="./history-light.svg" alt="Every published run in Chrome." width="100%">
</picture>

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter | 0.16.0 |
| Graphite Meter without loaded latency | 0.16.0 |
| LibreSpeed (Go) | 1.1.6 |
| LibreSpeed (PHP) | 6.3.3 |
| LibreSpeed (Rust) | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.16.0 |
| Graphite Meter Terminal without loaded latency | 0.16.0 |
| LibreSpeed CLI | 1.0.15 |
| Chrome | 159.0.8154.112 |
| Firefox | 162.0.2 |
| iperf3 (reference) | 3.19.1 |

## Overview data

Each machine counts once, with the median of up to two passes. The tables show plain medians across this run's
machines, so speeds above 1 Gbit/s and CPU figures shift with the CPUs a run was given. Use
[Figures by runner CPU](#figures-by-runner-cpu) to compare runs.

### Shaped throughput

Download / upload medians. Browser rows use Chrome. The loss test uses a 100 Mbit/s link, 1% loss in each direction and 40 ms RTT. Its reported rates are not a ranking, see [Lines that lose packets](#lines-that-lose-packets).

| Tool or client | 1 Gbit/s (Mbit/s) | 10 Gbit/s (Gbit/s) | 1% loss (Mbit/s) |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 956.4 / **957.3** | **9.56** / 8.00 | 19.6 / 19.8 |
| Graphite Meter without loaded latency · Chrome | **956.5** / 956.8 | **9.56** / **8.42** | 19.6 / 19.7 |
| LibreSpeed (Go) · Chrome | 954.0 / 951.5 | 9.50 / 7.75 | 16.9 / 9.7 |
| LibreSpeed (PHP) · Chrome | 954.5 / 944.0 | 9.54 / 7.60 | 16.6 / 9.5 |
| LibreSpeed (Rust) · Chrome | 954.0 / 950.0 | 9.55 / 7.79 | 17.0 / 9.6 |
| OpenSpeedTest · Chrome | 955.2 / 953.0 | 9.36 / 7.93 | 19.6 / 21.1 |
| Graphite Meter Terminal | **956.3** / **956.8** | **9.56** / **9.56** | 19.1 / 19.5 |
| Graphite Meter Terminal without loaded latency | **956.3** / 956.7 | **9.56** / **9.56** | 19.4 / 19.1 |
| LibreSpeed CLI | 939.9 / 872.6 | 9.36 / 8.16 | 11.4 / 11.0 |
| iperf3 (reference) | 956.5 / 956.4 | 9.56 / 9.56 | 12.7 / 12.9 |

### Lines that lose packets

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

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.03 Gbit/s** (middle 50% -0.17 to +0.05). Graphite Meter reported more on **10/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 8.00 [7.51, 9.56] (n=15) | -16.3 [-21.5, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 8.42 [7.91, 9.56] (n=15) | -11.9 [-17.3, 0.0] (n=15) |
| LibreSpeed (Go) · Chrome | 7.75 [7.39, 9.53] (n=15) | -19.0 [-22.7, -0.3] (n=15) |
| LibreSpeed (PHP) · Chrome | 7.60 [7.38, 9.54] (n=15) | -20.6 [-22.8, -0.3] (n=15) |
| LibreSpeed (Rust) · Chrome | 7.79 [7.39, 9.54] (n=15) | -18.5 [-22.7, -0.3] (n=15) |
| OpenSpeedTest · Chrome | 7.93 [7.64, 9.52] (n=15) | -17.1 [-20.1, -0.5] (n=15) |
| Graphite Meter · Firefox | 8.27 [8.16, 9.56] (n=15) | -13.6 [-14.7, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | 8.43 [8.26, 9.57] (n=15) | -11.9 [-13.6, 0.0] (n=15) |
| LibreSpeed (Go) · Firefox | 6.24 [5.84, 7.56] (n=15) | -34.8 [-38.9, -20.9] (n=15) |
| LibreSpeed (PHP) · Firefox | 6.27 [5.83, 7.54] (n=15) | -34.4 [-39.0, -21.1] (n=15) |
| LibreSpeed (Rust) · Firefox | 6.17 [5.82, 7.45] (n=15) | -35.5 [-39.1, -22.1] (n=15) |
| OpenSpeedTest · Firefox | 6.97 [6.54, 8.29] (n=15) | -27.2 [-31.6, -13.4] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.16 [7.92, 8.41] (n=15) | -14.7 [-17.2, -12.1] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. The absolute difference is the median over all tests without the sign. Tests ran sequentially. App and iperf3 start times were a median of 3.1 minutes apart (maximum 9.8).

| Tool or client | Download signed difference (%) | Download median absolute difference (%) | Download tests within 1 % | Upload signed difference (%) | Upload median absolute difference (%) | Upload tests within 1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.02 | 30/30 | +0.1 [+0.1, +0.1] (n=15) | 0.10 | 30/30 |
| Graphite Meter without loaded latency · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | 0.0 [0.0, +0.1] (n=15) | 0.06 | 30/30 |
| LibreSpeed (Go) · Chrome | -0.2 [-0.3, -0.2] (n=15) | 0.26 | 30/30 | -0.5 [-0.8, -0.3] (n=15) | 0.51 | 23/30 |
| LibreSpeed (PHP) · Chrome | -0.2 [-0.3, 0.0] (n=15) | 0.26 | 30/30 | -1.3 [-1.8, -0.9] (n=15) | 1.20 | 11/30 |
| LibreSpeed (Rust) · Chrome | -0.3 [-0.4, -0.2] (n=15) | 0.25 | 30/30 | -0.7 [-1.5, -0.3] (n=15) | 0.57 | 20/30 |
| OpenSpeedTest · Chrome | -0.1 [-0.2, -0.1] (n=15) | 0.12 | 30/30 | -0.4 [-0.6, -0.2] (n=15) | 0.46 | 26/30 |
| Graphite Meter · Firefox | 0.0 [0.0, 0.0] (n=15) | 0.04 | 30/30 | +0.1 [0.0, +0.1] (n=15) | 0.10 | 30/30 |
| Graphite Meter without loaded latency · Firefox | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | +0.1 [0.0, +0.1] (n=15) | 0.11 | 30/30 |
| LibreSpeed (Go) · Firefox | -1.9 [-4.4, -1.4] (n=15) | 2.24 | 7/30 | -4.1 [-4.8, -3.2] (n=15) | 3.92 | 0/30 |
| LibreSpeed (PHP) · Firefox | -1.4 [-3.3, -1.2] (n=15) | 1.98 | 10/30 | -4.6 [-5.1, -3.7] (n=15) | 4.54 | 0/30 |
| LibreSpeed (Rust) · Firefox | -2.0 [-3.4, -1.1] (n=15) | 2.20 | 11/30 | -4.3 [-5.5, -3.6] (n=15) | 4.33 | 0/30 |
| OpenSpeedTest · Firefox | -0.2 [-0.3, 0.0] (n=15) | 0.19 | 30/30 | -1.3 [-1.7, -1.0] (n=15) | 1.39 | 9/30 |
| Graphite Meter Terminal | 0.0 [0.0, 0.0] (n=15) | 0.02 | 30/30 | 0.0 [0.0, +0.1] (n=15) | 0.04 | 30/30 |
| Graphite Meter Terminal without loaded latency | 0.0 [0.0, 0.0] (n=15) | 0.02 | 30/30 | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 |
| LibreSpeed CLI | -1.7 [-1.9, -1.4] (n=15) | 1.49 | 0/30 | -8.7 [-9.1, -8.6] (n=15) | 8.74 | 0/30 |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Downloads in Firefox can start fast and get slower after a few seconds, and each test counts different seconds. The charts therefore show what crossed the line from second 4 to 6 of every transfer.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 18.1 / 7.6 | 30.7 / 14.9 | 1.32 |
| Graphite Meter without loaded latency · Chrome | **18.4** / **8.0** | 29.0 / 15.1 | 1.13 |
| LibreSpeed (Go) · Chrome | 10.6 / 7.1 | 17.5 / 12.5 | 1.69 |
| LibreSpeed (PHP) · Chrome | 10.8 / 7.0 | 17.8 / 12.4 | 1.73 |
| LibreSpeed (Rust) · Chrome | 10.7 / 7.1 | 17.1 / 12.5 | 1.77 |
| OpenSpeedTest · Chrome | 9.6 / 7.6 | 15.5 / 13.4 | 1.77 |
| Graphite Meter · Firefox | 6.5 / 8.4 | 9.7 / 18.9 | 2.29 |
| Graphite Meter without loaded latency · Firefox | 6.8 / **8.7** | 10.1 / 19.2 | 2.02 |
| LibreSpeed (Go) · Firefox | 2.3 / 5.6 | 3.6 / 9.1 | 4.02 |
| LibreSpeed (PHP) · Firefox | 2.2 / 5.6 | 3.4 / 8.8 | 4.04 |
| LibreSpeed (Rust) · Firefox | 2.2 / 5.5 | 3.5 / 8.8 | 4.09 |
| OpenSpeedTest · Firefox | 3.0 / 6.5 | 6.1 / 9.9 | 3.50 |
| Graphite Meter Terminal | **101.1** / 220.4 | 230.1 / 344.8 | 0.04 |
| Graphite Meter Terminal without loaded latency | 97.8 / **221.2** | 229.4 / 343.1 | 0.04 |
| LibreSpeed CLI | 32.7 / 16.1 | 49.1 / 27.5 | 0.36 |
| iperf3 (reference) | 30.8 / 62.7 | 63.6 / 90.1 | 0.19 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 6/6 on AWS-kernel VMs, 9/9 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 3 | 159.6 | 157.2 | 12.1 | 46.6 | 3/3 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 172.8 | 174.2 | 16.1 | 59.5 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 4 | 212.7 | 210.6 | 14.8 | 56.0 | 4/4 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 227.5 | 221.7 | 19.1 | 72.4 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 6 | 270.1 | 318.2 | 25.9 | 71.6 | 6/6 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 956.4 / 957.3 | 0.074 | 0.069 | 14.9 |
| Graphite Meter without loaded latency · Chrome | 956.5 / 956.8 | **0.062** | **0.057** | **14.7** |
| LibreSpeed (Go) · Chrome | 954.0 / 951.5 | 0.232 | 3.740 | 47.9 |
| LibreSpeed (PHP) · Chrome | 954.5 / 944.0 | 0.276 | 3.822 | 78.5 |
| LibreSpeed (Rust) · Chrome | 954.0 / 950.0 | 0.190 | 2.746 | 22.4 |
| OpenSpeedTest · Chrome | 955.2 / 953.0 | 0.116 | 3.375 | 29.2 |
| Graphite Meter Terminal | 956.3 / 956.8 | 0.063 | 0.052 | **14.7** |
| Graphite Meter Terminal without loaded latency | 956.3 / 956.7 | **0.056** | **0.048** | 14.8 |
| LibreSpeed CLI | 939.9 / 872.6 | 0.214 | 3.470 | 67.0 |
| iperf3 (reference) | 956.5 / 956.4 | 0.173 | 3.075 | 19.1 |
| Graphite Meter · Firefox | 956.3 / 956.9 | 0.066 | 0.067 | **15.0** |
| Graphite Meter without loaded latency · Firefox | 956.5 / 957.1 | **0.063** | **0.064** | **15.0** |
| LibreSpeed (Go) · Firefox | 938.5 / 916.5 | 0.225 | 3.676 | 51.4 |
| LibreSpeed (PHP) · Firefox | 943.0 / 912.0 | 0.290 | 3.605 | 84.0 |
| LibreSpeed (Rust) · Firefox | 937.0 / 915.5 | 0.200 | 2.853 | 25.9 |
| OpenSpeedTest · Firefox | 954.5 / 943.8 | 0.122 | 3.314 | 29.2 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 6.5 / 6.5 | 0.06 | 0.05 | 0.13 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.5 | 0.05 | 0.05 | 0.10 |
| LibreSpeed (Go) · Chrome | 7.0 / 8.5 | 0.20 | 3.89 | 4.08 |
| LibreSpeed (PHP) · Chrome | 7.0 / 8.5 | 0.24 | 3.93 | 4.20 |
| LibreSpeed (Rust) · Chrome | 7.0 / 8.5 | 0.16 | 2.76 | 2.91 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.21 | 5.20 | 5.47 |
| Graphite Meter Terminal | 11.4 / 11.4 | 0.09 | 0.07 | 0.18 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.4 | 0.08 | 0.07 | 0.15 |
| LibreSpeed CLI | 15.7 / 15.4 | 0.42 | 6.25 | 6.66 |
| iperf3 (reference) | 12.1 / 12.1 | 0.26 | 4.63 | 4.86 |
| Graphite Meter · Firefox | 6.5 / 6.6 | 0.05 | 0.05 | 0.12 |
| Graphite Meter without loaded latency · Firefox | 6.5 / 6.5 | 0.05 | 0.05 | 0.10 |
| LibreSpeed (Go) · Firefox | 6.8 / 8.2 | 0.19 | 3.25 | 3.46 |
| LibreSpeed (PHP) · Firefox | 6.8 / 8.2 | 0.24 | 3.21 | 3.50 |
| LibreSpeed (Rust) · Firefox | 6.8 / 8.2 | 0.17 | 2.43 | 2.59 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.22 | 4.89 | 5.17 |

### CPU for a whole test

Browser and server CPU are added up within each test, and that sum is divided by the same test's link GB. The table then shows
the median of up to two passes on each machine, and the plain median over the machines. The columns are separate medians, so adding or
dividing them does not give the last two exactly.
Every machine counts once here. The CPU charts give five CPU models equal weight instead, so their values differ from these.
“Tests” counts completed tests with every value, out of all tests kept. A test with a missing value is left out of the whole row.

Link GB are decimal and count both directions on the line, packet headers included. Length and browser CPU run from the open browser to the
result, idle latency included. Link GB and server CPU also include starting and closing the browser. Kernel time for network
interrupts is not counted. The two CPU values come from different roles on the same machine, so their sum is time, not power or cost.
Tests differ in length and in the data they move. A longer or faster test needs more CPU per test, and often less per GB.

HTTP/2 rows also add encryption, and only Chrome runs them. Behind nginx, server CPU is the tool plus nginx, over plain HTTP/1.1, with the
nginx settings each tool documents.

**HTTP/1.1, no encryption, 100 Mbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.8 | 0.17 | 8.41 | 0.05 | 8.47 | 51.17 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.1 | 0.20 | 6.83 | 1.54 | 8.36 | 43.13 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.1 | 0.20 | 7.07 | 0.95 | 7.87 | 40.11 |
| LibreSpeed (Rust) · Chrome | 30/30 | 18.1 | 0.20 | 7.54 | 0.65 | 8.21 | 42.09 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 0.34 | 14.80 | 0.99 | 15.79 | 45.83 |
| Graphite Meter · Firefox | 30/30 | 18.0 | 0.17 | 13.39 | 0.05 | 13.45 | 81.33 |
| LibreSpeed (Go) · Firefox | 30/30 | 17.6 | 0.19 | 8.44 | 1.58 | 9.86 | 51.78 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.6 | 0.19 | 8.39 | 0.91 | 9.13 | 48.31 |
| LibreSpeed (Rust) · Firefox | 30/30 | 17.7 | 0.19 | 8.58 | 0.66 | 9.28 | 48.94 |
| OpenSpeedTest · Firefox | 30/30 | 32.3 | 0.35 | 21.17 | 0.99 | 22.07 | 63.66 |

**HTTP/1.1, no encryption, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.5 | 1.59 | 16.01 | 0.13 | 16.14 | 10.11 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.2 | 1.88 | 15.22 | 4.08 | 19.79 | 10.47 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.2 | 1.87 | 15.30 | 4.20 | 19.97 | 10.66 |
| LibreSpeed (Rust) · Chrome | 30/30 | 18.2 | 1.86 | 15.73 | 2.91 | 18.55 | 9.87 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 3.37 | 30.38 | 5.47 | 36.06 | 10.71 |
| Graphite Meter · Firefox | 30/30 | 17.6 | 1.59 | 19.13 | 0.12 | 19.26 | 12.08 |
| LibreSpeed (Go) · Firefox | 30/30 | 17.8 | 1.73 | 16.90 | 3.46 | 20.95 | 11.89 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.8 | 1.72 | 16.96 | 3.50 | 21.10 | 12.00 |
| LibreSpeed (Rust) · Firefox | 30/30 | 17.8 | 1.70 | 17.17 | 2.59 | 20.23 | 11.42 |
| OpenSpeedTest · Firefox | 30/30 | 32.4 | 3.32 | 37.44 | 5.17 | 43.50 | 13.03 |

**HTTP/1.1, no encryption, 10 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 20.4 | 14.94 | 29.91 | 0.74 | 30.65 | 1.79 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.7 | 15.87 | 27.06 | 6.96 | 34.01 | 2.16 |
| LibreSpeed (PHP) · Chrome | 30/30 | 17.8 | 15.78 | 27.73 | 7.29 | 34.50 | 2.21 |
| LibreSpeed (Rust) · Chrome | 30/30 | 17.8 | 15.96 | 27.56 | 5.70 | 33.26 | 2.12 |
| OpenSpeedTest · Chrome | 30/30 | 32.1 | 29.48 | 49.47 | 10.03 | 59.24 | 2.07 |
| Graphite Meter · Firefox | 30/30 | 26.5 | 19.41 | 45.59 | 0.84 | 46.49 | 2.30 |
| LibreSpeed (Go) · Firefox | 30/30 | 19.6 | 8.34 | 31.39 | 3.52 | 34.55 | 4.17 |
| LibreSpeed (PHP) · Firefox | 30/30 | 19.8 | 8.68 | 31.35 | 3.40 | 34.78 | 4.25 |
| LibreSpeed (Rust) · Firefox | 30/30 | 19.8 | 8.52 | 30.98 | 2.90 | 34.23 | 4.18 |
| OpenSpeedTest · Firefox | 30/30 | 32.1 | 15.68 | 53.75 | 6.18 | 59.56 | 3.82 |

**HTTP/1.1, no encryption, no limit**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 26.4 | 35.00 | 46.34 | 1.67 | 47.99 | 1.37 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.7 | 16.43 | 27.68 | 7.61 | 35.25 | 2.16 |
| LibreSpeed (PHP) · Chrome | 30/30 | 17.7 | 16.14 | 27.80 | 7.93 | 35.82 | 2.23 |
| LibreSpeed (Rust) · Chrome | 30/30 | 17.8 | 15.79 | 28.09 | 6.05 | 34.28 | 2.19 |
| OpenSpeedTest · Chrome | 30/30 | 32.1 | 28.15 | 50.39 | 10.11 | 60.95 | 2.16 |
| Graphite Meter · Firefox | 30/30 | 26.6 | 20.25 | 46.30 | 0.81 | 47.16 | 2.34 |
| LibreSpeed (Go) · Firefox | 30/30 | 19.7 | 8.17 | 31.91 | 3.18 | 35.33 | 4.40 |
| LibreSpeed (PHP) · Firefox | 30/30 | 20.0 | 8.10 | 32.13 | 3.32 | 35.32 | 4.44 |
| LibreSpeed (Rust) · Firefox | 30/30 | 19.9 | 7.95 | 32.51 | 2.84 | 35.35 | 4.44 |
| OpenSpeedTest · Firefox | 30/30 | 32.1 | 15.50 | 54.48 | 5.85 | 59.90 | 3.87 |

**HTTP/2, TLS, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.0 | 1.51 | 12.57 | 4.20 | 16.90 | 11.19 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.1 | 1.30 | 11.04 | 3.29 | 14.53 | 11.05 |
| OpenSpeedTest · Chrome | 30/30 | 32.4 | 3.36 | 23.71 | 8.51 | 31.52 | 9.33 |

**HTTP/2, TLS, 10 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 26.2 | 12.97 | 36.45 | 13.11 | 49.57 | 3.72 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.8 | 7.70 | 25.35 | 11.39 | 36.72 | 4.77 |
| OpenSpeedTest · Chrome | 30/30 | 32.1 | 16.52 | 47.09 | 21.47 | 68.06 | 4.09 |

**HTTP/1.1 behind nginx, nginx included, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.4 | 1.60 | 15.58 | 4.33 | 20.90 | 13.06 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.2 | 1.83 | 13.71 | 7.52 | 20.07 | 10.94 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 3.32 | 29.52 | 10.89 | 39.06 | 11.65 |
| Graphite Meter · Firefox | 30/30 | 17.6 | 1.59 | 19.13 | 4.32 | 24.35 | 15.29 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.8 | 1.64 | 15.63 | 5.63 | 21.50 | 13.82 |
| OpenSpeedTest · Firefox | 30/30 | 32.3 | 3.25 | 36.95 | 10.43 | 46.56 | 14.10 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | +0.1 [-0.1, +0.2] (n=15) | -0.4 [-0.8, -0.2] (n=15) | -0.002 [-0.003, -0.001] (n=15) | -0.003 [-0.006, -0.002] (n=15) | -0.02 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Firefox | +0.2 [-0.1, +0.4] (n=15) | -0.1 [-0.8, +0.6] (n=15) | -0.003 [-0.004, -0.001] (n=15) | -0.003 [-0.006, -0.001] (n=15) | -0.01 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Terminal | 0.0 [0.0, +0.3] (n=15) | -0.1 [-0.2, 0.0] (n=15) | -0.002 [-0.004, -0.001] (n=15) | -0.002 [-0.005, -0.001] (n=15) | -0.02 [-0.02, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [0.000, +0.002] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.05 [-0.08, -0.04] (n=15) |
| Unshaped | Terminal | -650.0 [-1,995.0, +1,532.5] (n=15) | +850.0 [-3,925.0, +22,250.0] (n=15) | 0.000 [0.000, +0.002] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.05 [-0.10, +0.07] (n=15) |

### Upload counter checks

All rates are in Mbit/s. The shaper reports the median over busy intervals, includes protocol
overhead and can show rates above the configured limit even for iperf3. “Above iperf3” counts passes
where the tool reported a higher rate than the same-VM, same-pass iperf3 receiver. Each VM runs
its two passes sequentially. The separate receiver smoke used the 1 Gbit/s path only.
Server RX averages traffic during sustained upload intervals and shows the median, middle 50% and
number of VMs when available. Like the shaper, it includes protocol overhead and uses a separate
timing window. A payload accounting check would require matching bytes and timing to the app.

**1 Gbit/s path**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 957.3 | 994.9 | 953.4 [950.1, 954.5] (n=15) | 23/30 |
| Graphite Meter without loaded latency · Chrome | 956.8 | 996.3 | 953.5 [949.2, 958.1] (n=15) | 24/30 |
| LibreSpeed (Go) · Chrome | 951.5 | 991.7 | 949.4 [851.3, 957.8] (n=15) | 6/30 |
| LibreSpeed (PHP) · Chrome | 944.0 | 987.5 | 941.5 [887.5, 955.9] (n=15) | 2/30 |
| LibreSpeed (Rust) · Chrome | 950.0 | 993.8 | 928.6 [879.6, 938.7] (n=15) | 9/30 |
| OpenSpeedTest · Chrome | 953.0 | 1,000.8 | 972.0 [959.6, 976.1] (n=15) | 9/30 |
| Graphite Meter · Firefox | 956.9 | 1,000.7 | 950.6 [944.9, 952.0] (n=15) | 21/30 |
| Graphite Meter without loaded latency · Firefox | 957.1 | 999.4 | 953.6 [949.5, 956.8] (n=15) | 22/30 |
| LibreSpeed (Go) · Firefox | 916.5 | 972.3 | 863.2 [841.0, 898.9] (n=15) | 0/30 |
| LibreSpeed (PHP) · Firefox | 912.0 | 971.4 | 862.2 [812.0, 895.9] (n=15) | 0/30 |
| LibreSpeed (Rust) · Firefox | 915.5 | 968.6 | 829.4 [769.4, 878.9] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 943.8 | 1,001.3 | 935.1 [919.3, 946.4] (n=15) | 1/30 |
| Graphite Meter Terminal | 956.8 | 1,000.7 | 976.1 [974.7, 977.8] (n=15) | 29/30 |
| Graphite Meter Terminal without loaded latency | 956.7 | 1,001.2 | 979.8 [977.9, 980.9] (n=15) | 30/30 |
| LibreSpeed CLI | 872.6 | 1,002.7 | 926.4 [909.7, 941.0] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 997.6 | 982.8 [979.2, 983.4] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 28.7 | 30.9 | 29.5 [29.5, 29.6] (n=15) | 16/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.6 [29.6, 29.6] (n=15) | 15/30 |
| LibreSpeed (Go) · Chrome | 27.4 | 30.8 | 29.7 [29.6, 29.7] (n=15) | 0/30 |
| LibreSpeed (PHP) · Chrome | 29.1 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 24/30 |
| LibreSpeed (Rust) · Chrome | 27.2 | 30.9 | 29.7 [29.6, 29.7] (n=15) | 0/30 |
| OpenSpeedTest · Chrome | 29.2 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 27/30 |
| Graphite Meter · Firefox | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 17/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 15/30 |
| LibreSpeed (Go) · Firefox | 29.6 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 29/30 |
| LibreSpeed (PHP) · Firefox | 29.6 | 30.9 | 29.7 [29.6, 29.7] (n=15) | 28/30 |
| LibreSpeed (Rust) · Firefox | 29.2 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 25/30 |
| OpenSpeedTest · Firefox | 29.3 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.5 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 11/30 |
| Graphite Meter Terminal without loaded latency | 28.6 | 30.9 | 29.6 [29.6, 29.7] (n=15) | 11/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 28/30 |
| iperf3 (reference) | 28.7 | 30.8 | 29.7 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.0 [-0.1, 0.0] (n=15) | +0.1 [+0.1, +0.1] (n=15) | 0.0 [0.0, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed (Go) · Chrome | -0.1 [-0.2, 0.0] (n=15) | -0.1 [-0.1, 0.0] (n=15) | -0.2 [-0.4, -0.2] (n=15) |
| LibreSpeed (PHP) · Chrome | +0.1 [-0.1, +0.2] (n=15) | +0.1 [0.0, +0.2] (n=15) | +0.1 [-0.1, +0.5] (n=15) |
| LibreSpeed (Rust) · Chrome | -0.1 [-0.2, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) | -0.2 [-0.4, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.4, +0.3] (n=15) | +0.3 [-0.1, +0.8] (n=15) | +0.5 [+0.2, +0.8] (n=15) |
| Graphite Meter · Firefox | -0.2 [-0.4, -0.2] (n=15) | +0.3 [0.0, +0.5] (n=15) | 0.0 [-0.2, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed (Go) · Firefox | +0.8 [+0.5, +1.0] (n=15) | +1.1 [+0.8, +1.3] (n=15) | +1.0 [+0.8, +1.4] (n=15) |
| LibreSpeed (PHP) · Firefox | +1.3 [+0.8, +1.8] (n=15) | +1.3 [+1.1, +1.7] (n=15) | +1.6 [+1.4, +1.8] (n=15) |
| LibreSpeed (Rust) · Firefox | +1.1 [+0.7, +1.3] (n=15) | +0.8 [+0.7, +1.3] (n=15) | +1.3 [+0.9, +1.5] (n=15) |
| OpenSpeedTest · Firefox | 0.0 [-0.2, +0.3] (n=15) | +0.8 [+0.5, +0.8] (n=15) | +0.6 [+0.5, +0.8] (n=15) |
| Graphite Meter Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, +0.3] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 89.2 / 86.0 | 193.4 / 189.6 |
| Graphite Meter without loaded latency · Chrome | — / 87.0 | — / 188.1 |
| Graphite Meter · Firefox | 93.0 / 86.1 | 196.2 / 189.7 |
| Graphite Meter without loaded latency · Firefox | — / 86.8 | — / 188.4 |
| Graphite Meter Terminal | 98.0 / 93.9 | 199.5 / 197.1 |
| Graphite Meter Terminal without loaded latency | — / 94.3 | — / 197.5 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | +3.5 [+2.5, +4.3] (n=15) | +3.7 [+1.9, +5.5] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter · Firefox | +6.8 [+3.9, +7.6] (n=15) | +5.1 [+3.8, +6.8] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +3.0 [+2.2, +4.1] (n=15) | +2.6 [+2.0, +4.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |
### Figures by runner CPU

GitHub hands out runners with different CPUs at random, and the fastest model moves roughly two to four times as
much data through a browser as the slowest. Figures that depend on the CPU are therefore given for the same machine mix in every
run: the median for each of the five common CPU models, then their geometric mean, each model counting equally. Every tool runs
on every machine and gets the same treatment.

The number of machines is in brackets. 6 × Xeon 6975P-C, 4 × EPYC 9V74, 3 × EPYC 7763, 1 × EPYC 9V45, 1 × Xeon 8573C.

**Download without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 27.7 | 18.1 | 20.4 | 17.1 | 11.9 | **18.3** |
| LibreSpeed (Go) · Chrome | 16.1 | 10.6 | 10.6 | 10.5 | 9.1 | **11.1** |
| LibreSpeed (PHP) · Chrome | 16.1 | 10.5 | 10.4 | 10.7 | 9.3 | **11.2** |
| LibreSpeed (Rust) · Chrome | 16.0 | 10.4 | 10.0 | 10.6 | 9.2 | **11.0** |
| OpenSpeedTest · Chrome | 13.9 | 9.0 | 9.0 | 9.5 | 7.6 | **9.6** |
| Graphite Meter · Firefox | 9.4 | 5.9 | 6.7 | 6.4 | 4.8 | **6.4** |
| LibreSpeed (Go) · Firefox | 3.3 | 2.3 | 2.3 | 2.1 | 1.7 | **2.3** |
| LibreSpeed (PHP) · Firefox | 3.1 | 2.2 | 2.1 | 2.2 | 1.6 | **2.2** |
| LibreSpeed (Rust) · Firefox | 3.2 | 2.1 | 2.3 | 2.1 | 1.5 | **2.2** |
| OpenSpeedTest · Firefox | 5.7 | 3.4 | 3.0 | 2.7 | 2.2 | **3.2** |
| Graphite Meter Terminal | 224.8 | 138.6 | 88.7 | 98.7 | 70.6 | **114.0** |
| LibreSpeed CLI | 46.1 | 32.7 | 36.6 | 19.6 | 14.5 | **27.5** |
| iperf3 (reference) | 59.5 | 35.1 | 30.8 | 22.6 | 23.4 | **32.1** |

**Upload without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 13.4 | 7.3 | 7.5 | 7.5 | 4.9 | **7.7** |
| LibreSpeed (Go) · Chrome | 12.1 | 7.3 | 7.1 | 6.4 | 4.5 | **7.1** |
| LibreSpeed (PHP) · Chrome | 12.2 | 7.3 | 7.0 | 6.4 | 4.5 | **7.1** |
| LibreSpeed (Rust) · Chrome | 12.2 | 7.1 | 7.1 | 6.2 | 4.4 | **7.0** |
| OpenSpeedTest · Chrome | 12.9 | 7.6 | 7.6 | 6.6 | 4.7 | **7.5** |
| Graphite Meter · Firefox | 17.7 | 8.7 | 8.1 | 8.3 | 5.8 | **9.0** |
| LibreSpeed (Go) · Firefox | 8.0 | 5.4 | 5.7 | 5.5 | 4.6 | **5.7** |
| LibreSpeed (PHP) · Firefox | 8.1 | 5.5 | 5.6 | 5.5 | 4.5 | **5.7** |
| LibreSpeed (Rust) · Firefox | 8.0 | 5.5 | 5.6 | 5.4 | 4.5 | **5.7** |
| OpenSpeedTest · Firefox | 9.1 | 6.0 | 6.6 | 6.4 | 5.3 | **6.5** |
| Graphite Meter Terminal | 270.1 | 227.5 | 172.8 | 212.7 | 159.6 | **204.8** |
| LibreSpeed CLI | 25.9 | 19.1 | 16.1 | 14.8 | 12.1 | **17.0** |
| iperf3 (reference) | 71.6 | 72.4 | 59.5 | 56.0 | 46.6 | **60.4** |

**Download on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.56 | 9.56 | 9.56 | 9.56 | 9.57 | **9.56** |
| LibreSpeed (Go) · Chrome | 9.57 | 9.56 | 9.39 | 9.48 | 8.89 | **9.37** |
| LibreSpeed (PHP) · Chrome | 9.56 | 9.54 | 9.50 | 9.52 | 8.89 | **9.40** |
| LibreSpeed (Rust) · Chrome | 9.57 | 9.57 | 9.49 | 9.52 | 8.85 | **9.40** |
| OpenSpeedTest · Chrome | 9.57 | 8.66 | 9.36 | 9.28 | 8.04 | **8.97** |
| Graphite Meter · Firefox | 8.44 | 5.99 | 6.68 | 6.30 | 4.79 | **6.33** |
| LibreSpeed (Go) · Firefox | 3.36 | 2.23 | 2.15 | 2.10 | 1.60 | **2.22** |
| LibreSpeed (PHP) · Firefox | 3.27 | 2.34 | 2.22 | 2.10 | 1.65 | **2.26** |
| LibreSpeed (Rust) · Firefox | 3.30 | 2.22 | 2.46 | 2.05 | 1.62 | **2.26** |
| OpenSpeedTest · Firefox | 5.64 | 3.32 | 3.23 | 2.73 | 2.19 | **3.25** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 9.36 | 9.35 | 9.36 | 9.36 | 9.35 | **9.36** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Upload on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.56 | 7.31 | 8.44 | 7.97 | 4.96 | **7.47** |
| LibreSpeed (Go) · Chrome | 9.54 | 7.29 | 8.36 | 7.53 | 4.90 | **7.35** |
| LibreSpeed (PHP) · Chrome | 9.54 | 7.29 | 8.33 | 7.49 | 4.87 | **7.33** |
| LibreSpeed (Rust) · Chrome | 9.55 | 7.24 | 8.43 | 7.57 | 4.92 | **7.37** |
| OpenSpeedTest · Chrome | 9.53 | 7.61 | 8.70 | 7.84 | 5.38 | **7.68** |
| Graphite Meter · Firefox | 9.56 | 8.38 | 8.25 | 8.18 | 6.02 | **7.99** |
| LibreSpeed (Go) · Firefox | 7.77 | 5.72 | 6.25 | 6.15 | 4.97 | **6.11** |
| LibreSpeed (PHP) · Firefox | 7.70 | 5.60 | 6.27 | 6.14 | 4.85 | **6.04** |
| LibreSpeed (Rust) · Firefox | 7.49 | 5.69 | 6.21 | 6.14 | 4.92 | **6.03** |
| OpenSpeedTest · Firefox | 8.32 | 6.22 | 7.18 | 6.94 | 5.59 | **6.79** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 8.42 | 8.25 | 8.16 | 8.00 | 7.39 | **8.03** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Server CPU, download on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.040 | 0.056 | 0.080 | 0.075 | 0.080 | **0.064** |
| LibreSpeed (Go) · Chrome | 0.201 | 0.324 | 0.216 | 0.260 | 0.246 | **0.246** |
| LibreSpeed (PHP) · Chrome | 0.251 | 0.373 | 0.280 | 0.301 | 0.276 | **0.293** |
| LibreSpeed (Rust) · Chrome | 0.174 | 0.269 | 0.169 | 0.201 | 0.194 | **0.199** |
| OpenSpeedTest · Chrome | 0.058 | 0.105 | 0.145 | 0.127 | 0.138 | **0.109** |
| Graphite Meter · Firefox | 0.044 | 0.056 | 0.080 | 0.070 | 0.086 | **0.065** |
| LibreSpeed (Go) · Firefox | 0.204 | 0.312 | 0.225 | 0.251 | 0.251 | **0.246** |
| LibreSpeed (PHP) · Firefox | 0.256 | 0.382 | 0.298 | 0.294 | 0.293 | **0.302** |
| LibreSpeed (Rust) · Firefox | 0.177 | 0.258 | 0.173 | 0.207 | 0.220 | **0.205** |
| OpenSpeedTest · Firefox | 0.064 | 0.108 | 0.146 | 0.127 | 0.142 | **0.113** |
| Graphite Meter Terminal | 0.024 | 0.052 | 0.066 | 0.064 | 0.071 | **0.052** |
| LibreSpeed CLI | 0.191 | 0.343 | 0.206 | 0.242 | 0.224 | **0.236** |
| iperf3 (reference) | 0.148 | 0.252 | 0.151 | 0.188 | 0.336 | **0.204** |

**Server CPU, upload on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.033 | 0.054 | 0.069 | 0.074 | 0.074 | **0.058** |
| LibreSpeed (Go) · Chrome | 2.277 | 3.589 | 3.740 | 4.682 | 3.965 | **3.554** |
| LibreSpeed (PHP) · Chrome | 2.061 | 3.636 | 3.842 | 4.953 | 3.998 | **3.558** |
| LibreSpeed (Rust) · Chrome | 1.320 | 2.483 | 2.746 | 3.712 | 3.353 | **2.569** |
| OpenSpeedTest · Chrome | 1.617 | 2.634 | 3.375 | 4.026 | 3.558 | **2.902** |
| Graphite Meter · Firefox | 0.035 | 0.055 | 0.067 | 0.071 | 0.080 | **0.059** |
| LibreSpeed (Go) · Firefox | 2.441 | 3.396 | 3.676 | 4.548 | 3.865 | **3.514** |
| LibreSpeed (PHP) · Firefox | 2.004 | 3.401 | 3.605 | 4.618 | 3.772 | **3.360** |
| LibreSpeed (Rust) · Firefox | 1.515 | 2.382 | 2.853 | 3.549 | 3.199 | **2.592** |
| OpenSpeedTest · Firefox | 1.540 | 2.594 | 3.314 | 4.015 | 3.547 | **2.852** |
| Graphite Meter Terminal | 0.023 | 0.048 | 0.055 | 0.060 | 0.058 | **0.046** |
| LibreSpeed CLI | 1.971 | 2.712 | 3.470 | 4.086 | 3.562 | **3.064** |
| iperf3 (reference) | 1.501 | 2.436 | 3.075 | 4.166 | 3.420 | **2.760** |

**Client CPU on a 100 Mbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 41.60 | 54.35 | 51.37 | 51.72 | 60.40 | **51.52** |
| LibreSpeed (Go) · Chrome | 33.68 | 39.07 | 34.94 | 36.20 | 46.66 | **37.85** |
| LibreSpeed (PHP) · Chrome | 33.92 | 40.04 | 34.42 | 37.67 | 50.02 | **38.81** |
| LibreSpeed (Rust) · Chrome | 34.78 | 39.57 | 37.04 | 39.12 | 50.21 | **39.82** |
| OpenSpeedTest · Chrome | 40.20 | 44.10 | 41.76 | 43.44 | 58.28 | **45.14** |
| Graphite Meter · Firefox | 61.74 | 81.02 | 81.32 | 81.71 | 98.21 | **79.94** |
| LibreSpeed (Go) · Firefox | 43.82 | 43.61 | 43.08 | 47.62 | 62.31 | **47.60** |
| LibreSpeed (PHP) · Firefox | 43.31 | 43.91 | 43.48 | 48.09 | 62.54 | **47.77** |
| LibreSpeed (Rust) · Firefox | 43.30 | 43.40 | 45.23 | 47.75 | 62.35 | **47.93** |
| OpenSpeedTest · Firefox | 55.19 | 61.44 | 59.38 | 63.38 | 82.66 | **63.77** |
| Graphite Meter Terminal | 0.29 | 0.27 | 0.27 | 0.32 | 0.33 | **0.30** |
| LibreSpeed CLI | 9.98 | 7.73 | 10.01 | 9.15 | 12.74 | **9.79** |
| iperf3 (reference) | 2.75 | 2.49 | 2.66 | 2.41 | 3.23 | **2.69** |

**Client CPU without a speed limit (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (1) | EPYC 9V45 (1) | EPYC 9V74 (4) | EPYC 7763 (3) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.78 | 1.34 | 1.22 | 1.38 | 2.07 | **1.30** |
| LibreSpeed (Go) · Chrome | 1.04 | 1.67 | 1.69 | 1.78 | 2.33 | **1.65** |
| LibreSpeed (PHP) · Chrome | 1.05 | 1.71 | 1.74 | 1.76 | 2.30 | **1.66** |
| LibreSpeed (Rust) · Chrome | 1.08 | 1.74 | 1.78 | 1.82 | 2.37 | **1.70** |
| OpenSpeedTest · Chrome | 1.06 | 1.77 | 1.80 | 1.82 | 2.47 | **1.73** |
| Graphite Meter · Firefox | 1.20 | 2.39 | 2.29 | 2.33 | 3.25 | **2.18** |
| LibreSpeed (Go) · Firefox | 2.54 | 3.94 | 4.02 | 4.14 | 5.11 | **3.85** |
| LibreSpeed (PHP) · Firefox | 2.55 | 3.97 | 4.04 | 4.18 | 5.15 | **3.88** |
| LibreSpeed (Rust) · Firefox | 2.55 | 4.03 | 4.09 | 4.27 | 5.16 | **3.92** |
| OpenSpeedTest · Firefox | 2.12 | 3.50 | 3.48 | 3.72 | 4.61 | **3.38** |
| Graphite Meter Terminal | 0.02 | 0.04 | 0.06 | 0.05 | 0.06 | **0.04** |
| LibreSpeed CLI | 0.24 | 0.31 | 0.36 | 0.39 | 0.50 | **0.35** |
| iperf3 (reference) | 0.12 | 0.19 | 0.17 | 0.20 | 0.22 | **0.18** |


## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.16.0, LibreSpeed 6.3.3, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.16.0, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.112, firefox 162.0.2.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.7 [95.6, 95.7] | +0.1 % | 95.7 [95.7, 95.8] | +0.1 % | 20.2 (20.2) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 95.7 [95.7, 95.8] | +0.1 % | 20.0 (20.2) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.7 [95.7, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 95.7 [95.7, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.6 [95.5, 95.6] | -0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.3 [95.9, 96.9] | +0.7 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.7 [94.7, 94.8] | -1.0 % | 92.5 [91.4, 93.5] | -3.3 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.4 [95.2, 95.5] | -0.3 % | 95.3 [94.9, 95.9] | -0.4 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.5] | -0.4 % | 95.0 [94.5, 95.6] | -0.7 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.2 [95.1, 95.6] | -0.5 % | 95.8 [95.0, 96.4] | +0.1 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.2 [95.2, 95.6] | -0.5 % | 94.9 [94.4, 95.7] | -0.8 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.5 [95.1, 96.1] | -0.1 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.6 [95.4, 95.6] | -0.0 % | 96.0 [95.5, 96.4] | +0.4 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.7, 95.8] | +0.1 % | 95.9 [95.7, 96.3] | +0.3 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.4 [956.2, 956.6] | +0.0 % | 957.3 [956.6, 957.8] | +0.1 % | 20.2 (20.2) | 20.7 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.3 [956.2, 956.3] | -0.0 % | 956.7 [956.6, 956.8] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 954.7 [954.7, 954.7] | -0.2 % | 954.6 [954.6, 954.6] | -0.2 % | 20.2 (20.2) | 20.2 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.2, 949.3] | n/a | 948.8 [948.7, 948.8] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.3 [956.3, 956.5] | -0.0 % | 956.7 [956.7, 956.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.3 [956.0, 956.6] | -0.0 % | 957.1 [956.5, 957.8] | +0.1 % | 20.0 (20.2) | 26.8 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 953.4 [952.8, 953.5] | -0.3 % | 954.1 [953.4, 954.4] | -0.2 % | 20.2 (20.2) | 20.6 (n/a) | 20.6 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 948.3 [944.9, 952.1] | n/a | 940.4 [938.6, 941.0] | n/a | 20.3 (20.2) | 20.5 (n/a) | 20.6 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.4 [956.1, 956.7] | +0.0 % | 956.8 [956.5, 957.1] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.4 [956.2, 956.7] | -0.0 % | 957.1 [956.2, 957.6] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 940.1 [935.2, 955.4] | n/a | 940.8 [938.4, 941.0] | n/a | 20.5 (20.2) | 20.5 (n/a) | 20.7 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.4, 956.5] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [954.0, 956.0] | -0.3 % | 945.0 [939.0, 949.8] | -1.2 % | 20.4 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 942.3 [937.3, 944.0] | -1.5 % | 872.6 [869.3, 873.7] | -8.8 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 937.5 [930.3, 949.0] | -2.0 % | 913.0 [909.0, 924.0] | -4.5 % | 22.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 951.5 [947.3, 955.8] | -0.5 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 935.0 [903.3, 944.8] | -2.2 % | 919.0 [908.3, 928.0] | -3.9 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 952.0 [950.0, 954.0] | -0.5 % | 413.0 [411.0, 414.0] | -56.8 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [953.0, 954.0] | -0.3 % | 951.0 [939.5, 957.0] | -0.6 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 935.5 [921.3, 949.0] | -2.2 % | 915.0 [907.0, 925.5] | -4.3 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.4 [954.3, 955.8] | -0.1 % | 952.0 [950.6, 956.4] | -0.5 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 955.0 [952.3, 957.0] | -0.1 % | 943.0 [939.2, 947.1] | -1.4 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 952.1 [950.8, 954.3] | -0.4 % | 947.2 [942.9, 950.0] | -1.0 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.9 [9563.3, 9566.5] | -0.0 % | 8075.6 [7533.9, 9563.1] | -15.6 % | 2.1 (2.2) | 2.5 (n/a) | 3.2 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.2) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9540.0 [9532.5, 9540.0] | -0.3 % | 9540.0 [9532.5, 9540.0] | -0.3 % | 2.1 (2.2) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 5765.0 [5645.0, 7427.5] | n/a | 7830.0 [6735.0, 8005.0] | n/a | 2.1 (2.2) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 6452.8 [6042.1, 8334.0] | -32.5 % | 8273.3 [8079.7, 9564.3] | -13.5 % | 2.0 (2.2) | 3.0 (n/a) | 16.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6015.6 [5713.9, 7148.9] | -37.1 % | 4647.6 [3507.4, 7393.0] | -51.4 % | 2.2 (2.2) | 2.5 (n/a) | 3.0 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2292.3 [2235.1, 3073.1] | n/a | 1924.4 [1857.0, 2919.3] | n/a | 2.2 (2.2) | 2.5 (n/a) | 3.8 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9564.9 [9563.3, 9566.9] | +0.0 % | 8423.1 [7905.7, 9562.2] | -11.9 % | n/a (2.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 6630.8 [6170.1, 8656.3] | -30.7 % | 8557.1 [8205.8, 9564.6] | -10.5 % | n/a (2.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2375.9 [2217.8, 2856.8] | n/a | 1567.1 [1509.0, 1807.3] | n/a | 2.3 (2.2) | 2.5 (n/a) | 3.2 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9531.5 [9473.5, 9560.8] | -0.3 % | 7598.5 [7340.8, 9544.5] | -20.6 % | 2.2 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.2 [9354.9, 9356.0] | -2.2 % | 8161.6 [7926.3, 8390.5] | -14.7 % | 2.2 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2213.5 [2072.0, 3128.5] | -76.9 % | 6271.5 [5745.0, 7482.0] | -34.4 % | 3.0 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9528.5 [9418.0, 9565.8] | -0.4 % | 7746.5 [7349.0, 9544.0] | -19.0 % | 2.1 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2213.0 [2045.3, 3331.8] | -76.9 % | 6165.5 [5779.0, 7482.3] | -35.5 % | 3.0 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4879.5 [4656.8, 7303.3] | -49.0 % | 3259.0 [3039.0, 3642.5] | -65.9 % | 2.2 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9550.0 [9461.8, 9576.5] | -0.1 % | 7792.0 [7340.3, 9527.8] | -18.5 % | 2.1 (2.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2249.0 [1974.0, 3213.5] | -76.5 % | 6220.0 [5755.5, 7454.8] | -35.0 % | 3.0 (2.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9545.0 [8756.3, 9565.0] | -0.2 % | 7940.4 [7579.1, 9517.5] | -17.0 % | 2.0 (2.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 3159.5 [2714.5, 5571.7] | -67.0 % | 7043.8 [6359.3, 8164.8] | -26.4 % | 2.0 (2.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5145.3 [4975.8, 7759.6] | -46.2 % | 4485.6 [3521.4, 7033.5] | -53.1 % | 2.0 (2.2) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | 20.2 (20.2) | 88.9 (86.3) | 193.9 (188.6) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.6 [28.4, 28.7] | -0.1 % | 20.2 (20.2) | 96.5 (93.0) | 199.5 (196.5) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.5, 28.7] | -0.1 % | n/a (20.2) | n/a (94.0) | n/a (196.8) |
| Graphite Meter Browser, firefox | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.7, 28.7] | -0.0 % | 20.0 (20.2) | 92.5 (87.0) | 195.8 (190.0) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.2) | n/a (85.6) | n/a (190.1) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.2) | n/a (86.0) | n/a (188.4) |
| iperf3 (reference) | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.2) | n/a (177.2) | n/a (191.5) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 29.1 [28.8, 29.3] | +1.4 % | 20.3 (20.2) | n/a (154.3) | n/a (187.2) |
| LibreSpeed CLI | 30/30 | payload | 284.1 [282.7, 284.2] | -1.0 % | 29.0 [29.0, 29.0] | +1.2 % | 20.2 (20.2) | n/a (174.0) | n/a (172.6) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.6 [29.4, 29.8] | +3.2 % | 22.0 (20.2) | n/a (153.6) | n/a (186.2) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 27.4 [27.1, 27.8] | -4.7 % | 20.1 (20.2) | n/a (157.2) | n/a (167.7) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 287.0 [286.0, 287.8] | +0.0 % | 29.6 [29.3, 29.8] | +3.2 % | 21.0 (20.2) | n/a (155.9) | n/a (185.3) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 27.2 [27.1, 27.6] | -5.2 % | 20.1 (20.2) | n/a (153.1) | n/a (169.6) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 29.2 [28.7, 30.0] | +1.8 % | 21.0 (20.2) | n/a (154.5) | n/a (187.0) |
| OpenSpeedTest, chrome | 30/30 | payload | 285.4 [284.7, 286.4] | -0.5 % | 29.2 [28.9, 29.6] | +1.8 % | 20.0 (20.2) | n/a (177.8) | n/a (197.8) |
| OpenSpeedTest, firefox | 30/30 | payload | 285.7 [285.2, 286.3] | -0.4 % | 29.3 [29.0, 29.6] | +2.1 % | 20.0 (20.2) | n/a (178.3) | n/a (197.6) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.6 [19.1, 20.3] | n/a | 20.0 [19.4, 20.3] | n/a | 40.4 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.1 [18.5, 19.7] | n/a | 19.5 [19.0, 20.0] | n/a | 40.3 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.3 [18.8, 19.6] | n/a | 19.3 [18.8, 19.5] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.5 [19.1, 20.1] | n/a | 20.0 [19.6, 20.8] | n/a | 41.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.7 [19.3, 20.0] | n/a | 19.7 [19.0, 20.3] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 20.3 [19.7, 20.7] | n/a | 20.2 [19.7, 20.6] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.7 [12.2, 13.2] | n/a | 12.8 [12.6, 13.1] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.9 [16.1, 17.4] | n/a | 9.5 [9.2, 9.7] | n/a | 40.4 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.5 [10.5, 11.7] | n/a | 10.7 [10.4, 11.3] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.2 [20.5, 22.1] | n/a | 9.7 [9.3, 10.1] | n/a | 42.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.9 [16.2, 17.4] | n/a | 9.6 [9.2, 10.1] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 20.7 [19.9, 21.9] | n/a | 9.7 [9.4, 10.1] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.9 [16.4, 17.7] | n/a | 9.6 [9.4, 10.1] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.9 [19.9, 21.9] | n/a | 9.5 [9.1, 10.0] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.4 [18.7, 20.4] | n/a | 20.8 [20.0, 21.5] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.3 [18.7, 20.0] | n/a | 20.1 [19.4, 21.4] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 88.1 [81.4, 92.3] | n/a | 92.8 [87.3, 97.6] | n/a | 40.3 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 85.4 [79.5, 91.7] | n/a | 82.4 [79.0, 88.3] | n/a | 40.2 (40.2) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.3 [12.3, 16.3] | n/a | 13.1 [12.3, 15.0] | n/a | 40.3 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 111.3 [81.3, 141.0] | n/a | 137.3 [101.2, 172.7] | n/a | 40.3 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 88.0 [84.6, 93.2] | n/a | 80.2 [75.8, 87.1] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 83.7 [79.6, 89.7] | n/a | 92.9 [85.3, 101.5] | n/a | 40.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 16.3 [13.3, 19.0] | n/a | 14.4 [13.3, 16.2] | n/a | 40.3 (40.2) | 40.4 (n/a) | 40.5 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 96.3 [64.7, 121.0] | n/a | 25.8 [21.6, 30.7] | n/a | 40.3 (40.2) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 83.4 [80.1, 86.7] | n/a | 95.2 [86.9, 101.6] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 86.2 [82.5, 88.5] | n/a | 86.7 [83.3, 97.3] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 94.3 [66.2, 105.0] | n/a | 520.4 [518.8, 550.9] | n/a | 40.5 (40.2) | 40.3 (n/a) | 40.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 48.8 [47.2, 51.5] | n/a | 47.8 [46.4, 51.4] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [87.8, 104.5] | n/a | 34.9 [33.1, 37.3] | n/a | 40.4 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 52.1 [48.3, 59.9] | n/a | 44.1 [40.0, 47.3] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 125.0 [113.3, 134.0] | n/a | 36.9 [33.1, 43.4] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 89.3 [81.6, 111.8] | n/a | 48.9 [38.4, 57.8] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 127.5 [115.5, 141.8] | n/a | 36.0 [33.7, 40.5] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.4 [10.9, 14.5] | n/a | 11.9 [10.5, 12.9] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 94.5 [83.2, 106.8] | n/a | 54.5 [43.3, 67.7] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 139.0 [120.8, 162.5] | n/a | 36.9 [34.9, 40.5] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 77.3 [74.3, 80.7] | n/a | 86.8 [80.6, 92.7] | n/a | 40.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 78.6 [73.7, 81.6] | n/a | 83.2 [78.1, 90.6] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.2 [10.2, 13.1] | n/a | 14.0 [12.5, 16.6] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 279.7 [276.3, 281.7] | n/a | 272.1 [267.1, 277.5] | n/a | 160.3 (160.2) | 160.3 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 278.1 [271.1, 280.8] | n/a | 279.0 [275.9, 281.6] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 270.9 [262.0, 273.7] | n/a | 274.8 [264.8, 277.2] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 280.1 [276.2, 281.6] | n/a | 273.8 [271.3, 277.1] | n/a | 160.0 (160.2) | 161.0 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 272.0 [270.0, 273.6] | n/a | 254.6 [251.5, 257.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 269.9 [264.7, 272.0] | n/a | 249.0 [244.0, 254.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 200.3 [199.3, 202.0] | n/a | 237.6 [214.9, 253.4] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 269.0 [266.0, 272.0] | n/a | 227.5 [213.3, 239.5] | n/a | 160.5 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 224.2 [218.3, 229.2] | n/a | 118.6 [114.8, 122.4] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 272.5 [269.3, 276.0] | n/a | 221.0 [215.0, 232.8] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 270.0 [267.0, 272.0] | n/a | 223.0 [213.0, 235.3] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 270.5 [268.3, 275.0] | n/a | 230.0 [221.3, 236.3] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 267.0 [263.0, 274.0] | n/a | 222.0 [208.3, 234.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 274.0 [271.3, 277.0] | n/a | 223.0 [219.3, 229.5] | n/a | 161.5 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 272.8 [268.1, 277.4] | n/a | 271.7 [267.4, 273.7] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 269.4 [264.3, 274.4] | n/a | 272.6 [268.7, 274.3] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.3 [81.2, 81.4] | n/a | 20.3 (20.2) | 20.5 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.8, 80.9] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.9, 81.0] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.4 [80.3, 80.4] | n/a | 81.3 [80.9, 81.4] | n/a | 20.0 (20.2) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.3 [81.2, 81.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.4 [80.3, 80.4] | n/a | 81.3 [80.9, 81.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 74.9 [74.9, 75.0] | n/a | 75.1 [75.1, 75.2] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 70.8 [70.6, 71.1] | n/a | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.8, 69.1] | n/a | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.3] | n/a | 70.6 [70.3, 70.8] | n/a | 22.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.0 [70.8, 71.2] | n/a | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.1] | n/a | 70.7 [70.5, 70.9] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.6, 77.8] | n/a | 71.0 [70.7, 71.3] | n/a | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.8 [70.6, 71.1] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.1 [79.9, 80.4] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.2 [80.0, 80.5] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.5 [956.3, 956.6] | +0.0 % | 957.2 [956.6, 957.7] | +0.1 % | 20.5 (20.2) | 20.8 (n/a) | 20.7 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.4 [956.2, 956.4] | -0.0 % | 956.9 [956.4, 957.7] | +0.0 % | 21.0 (20.2) | 26.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.4 [956.2, 956.4] | -0.0 % | 957.0 [956.6, 957.4] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.4 [956.2, 956.6] | -0.0 % | 956.7 [956.0, 957.0] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.4, 956.5] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 953.5 [953.0, 955.8] | -0.3 % | 904.0 [895.5, 925.8] | -5.5 % | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 947.5 [923.5, 953.8] | -0.9 % | 875.0 [854.0, 901.8] | -8.5 % | 22.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.3 [954.1, 956.3] | -0.1 % | 923.1 [915.3, 928.7] | -3.5 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 956.3 [954.1, 957.3] | -0.0 % | 908.3 [894.5, 918.2] | -5.0 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 383.0 [382.8, 383.2] | +0.1 % | 20.2 (20.2) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.7 [382.7, 383.1] | +0.0 % | 20.2 (20.2) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.7 [382.7, 383.1] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.8 [382.5, 383.0] | +0.1 % | 20.0 (20.2) | 22.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 383.1 [382.9, 383.2] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.6 [382.5, 382.6] | -0.0 % | 382.8 [382.6, 383.1] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.5 [382.5, 382.6] | -0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 18137.9 [16277.7, 27820.2] | 7629.2 [7284.5, 13130.5] | 0.05 | 17 | 1.32 |
| Graphite Meter Terminal | 30/30 | 102900.0 [92862.5, 224425.0] | 212750.0 [172200.0, 254650.0] | 0.03 | 35 | 0.04 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16820.0 [14285.0, 18150.0] | 15645.0 [12477.5, 17697.5] | 0.49 | 8 | 0.40 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 6415.0 [5577.5, 7555.0] | 8180.0 [6562.5, 8547.5] | 1.03 | 10 | 0.94 |
| Graphite Meter Terminal without loaded latency | 30/30 | 97830.0 [92192.5, 225150.0] | 220200.0 [180150.0, 319100.0] | 0.03 | 35 | 0.04 |
| Graphite Meter Browser, firefox | 30/30 | 6463.2 [5990.5, 9216.5] | 8488.3 [8136.4, 17265.1] | 0.04 | 14 | 2.26 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 18420.7 [16542.3, 27601.8] | 7984.9 [7633.6, 13580.0] | 0.05 | 17 | 1.14 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6691.2 [6452.1, 9446.9] | 8692.1 [8377.4, 17577.7] | 0.04 | 14 | 2.02 |
| iperf3 (reference) | 30/30 | 30821.3 [22648.3, 58603.3] | 62165.8 [51769.0, 72451.5] | 0.17 | 106 | 0.19 |
| LibreSpeed, chrome | 30/30 | 10855.0 [10168.8, 15345.5] | 6952.5 [6171.5, 12068.5] | 0.50 | 80 | 1.72 |
| LibreSpeed CLI | 30/30 | 32670.3 [19427.7, 46053.2] | 16078.2 [14526.4, 25747.3] | 0.30 | 69 | 0.36 |
| LibreSpeed, firefox | 30/30 | 2222.5 [2072.0, 3079.0] | 5611.5 [5406.5, 7867.5] | 0.42 | 86 | 4.01 |
| LibreSpeed Go backend, chrome | 30/30 | 10709.0 [10379.8, 15813.0] | 7103.5 [6234.8, 12123.0] | 0.47 | 49 | 1.70 |
| LibreSpeed Go backend, firefox | 30/30 | 2278.0 [2009.0, 3227.8] | 5673.5 [5370.0, 7915.5] | 0.39 | 52 | 4.00 |
| LibreSpeed Rust backend, chrome | 30/30 | 10582.0 [10222.5, 15805.8] | 7050.5 [6114.8, 12106.3] | 0.42 | 23 | 1.76 |
| LibreSpeed Rust backend, firefox | 30/30 | 2172.0 [2004.0, 3113.3] | 5538.0 [5197.3, 8004.3] | 0.36 | 27 | 4.06 |
| OpenSpeedTest, chrome | 30/30 | 9634.5 [8954.5, 13487.7] | 7546.3 [6476.1, 12721.8] | 0.39 | 29 | 1.78 |
| OpenSpeedTest, firefox | 30/30 | 2969.7 [2713.8, 5603.5] | 6556.0 [5977.6, 8859.9] | 0.39 | 29 | 3.53 |
