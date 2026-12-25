# GitHub runner benchmark, 25.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 8dabef6634358a06e0d061d0eb51dfbb8986752d](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/8dabef6634358a06e0d061d0eb51dfbb8986752d) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51698793002)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-24-ci-run-51492258296)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 51698793002 --from-archive --rerender` from the repository root.
The renderer needs only Python 3. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 51698793002 /path/to/artifacts --rerender` while they remain available.

## Charts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./speed-dark.svg">
  <img src="./speed-light.svg" alt="Speed on fast lines. No limit, Chrome, Download, Gbit/s: Graphite Meter 19.9 (clear lead), LibreSpeed Go 12.1, LibreSpeed PHP 12.1, LibreSpeed Rust 12.3, OpenSpeedTest 10.6. No limit, Chrome, Upload, Gbit/s: Graphite Meter 8.5, LibreSpeed Go 7.7, LibreSpeed PHP 7.6, LibreSpeed Rust 7.7, OpenSpeedTest 8.2. No limit, Firefox, Download, Gbit/s: Graphite Meter 6.5 (clear lead), LibreSpeed Go 2.6, LibreSpeed PHP 2.6, LibreSpeed Rust 2.4, OpenSpeedTest 3.6. No limit, Firefox, Upload, Gbit/s: Graphite Meter 10.0 (clear lead), LibreSpeed Go 6.2, LibreSpeed PHP 6.2, LibreSpeed Rust 6.1, OpenSpeedTest 7.0. 10 Gbit/s line, Chrome, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.5, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.2. 10 Gbit/s line, Chrome, Upload, Gbit/s: Graphite Meter 7.9, LibreSpeed Go 7.8, LibreSpeed PHP 7.7, LibreSpeed Rust 7.7, OpenSpeedTest 8.0. 10 Gbit/s line, Firefox, Download, Gbit/s: Graphite Meter 6.3 (clear lead), LibreSpeed Go 2.5, LibreSpeed PHP 2.3, LibreSpeed Rust 2.4, OpenSpeedTest 3.6. 10 Gbit/s line, Firefox, Upload, Gbit/s: Graphite Meter 8.3 (clear lead), LibreSpeed Go 6.4, LibreSpeed PHP 6.3, LibreSpeed Rust 6.4, OpenSpeedTest 7.1" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./loss-dark.svg">
  <img src="./loss-light.svg" alt="Speed with packet loss. 0.1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 67, LibreSpeed PHP 68, LibreSpeed Rust 69, OpenSpeedTest 82. 0.1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 76, LibreSpeed Go 51, LibreSpeed PHP 40, LibreSpeed Rust 45, OpenSpeedTest 83. 0.1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 76, LibreSpeed Go 83, LibreSpeed PHP 85, LibreSpeed Rust 85, OpenSpeedTest 86. 0.1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 75, LibreSpeed Go 38, LibreSpeed PHP 40, LibreSpeed Rust 40, OpenSpeedTest 83. 1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 16.9, LibreSpeed PHP 17.3, LibreSpeed Rust 16.3, OpenSpeedTest 20.0. 1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 20.1, LibreSpeed Go 9.9, LibreSpeed PHP 10.1, LibreSpeed Rust 10.0, OpenSpeedTest 20.3. 1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 20.6, LibreSpeed Go 20.0, LibreSpeed PHP 20.6, LibreSpeed Rust 20.8, OpenSpeedTest 20.3. 1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 20.2, LibreSpeed Go 9.9, LibreSpeed PHP 9.8, LibreSpeed Rust 9.8, OpenSpeedTest 19.7" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./distance-dark.svg">
  <img src="./distance-light.svg" alt="Long distance and a shared line. 160 ms ping, Chrome, Download, Mbit/s: Graphite Meter 278, LibreSpeed Go 284, LibreSpeed PHP 280, LibreSpeed Rust 284, OpenSpeedTest 274. 160 ms ping, Chrome, Upload, Mbit/s: Graphite Meter 266, LibreSpeed Go 242, LibreSpeed PHP 237, LibreSpeed Rust 238, OpenSpeedTest 285. 160 ms ping, Firefox, Download, Mbit/s: Graphite Meter 279, LibreSpeed Go 285, LibreSpeed PHP 278, LibreSpeed Rust 284, OpenSpeedTest 276. 160 ms ping, Firefox, Upload, Mbit/s: Graphite Meter 272, LibreSpeed Go 232, LibreSpeed PHP 236, LibreSpeed Rust 238, OpenSpeedTest 282. Line shared with another transfer, Chrome, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 79, LibreSpeed PHP 79, LibreSpeed Rust 79, OpenSpeedTest 82. Line shared with another transfer, Chrome, Upload, Mbit/s: Graphite Meter 83, LibreSpeed Go 73, LibreSpeed PHP 72, LibreSpeed Rust 73, OpenSpeedTest 82. Line shared with another transfer, Firefox, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 81, LibreSpeed PHP 81, LibreSpeed Rust 81, OpenSpeedTest 82. Line shared with another transfer, Firefox, Upload, Mbit/s: Graphite Meter 84, LibreSpeed Go 72, LibreSpeed PHP 72, LibreSpeed Rust 73, OpenSpeedTest 82" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./agreement-dark.svg">
  <img src="./agreement-light.svg" alt="Reported speed and latency. Reported speed on a 1 Gbit/s line, Chrome, Download: Graphite Meter 0.03, LibreSpeed Go 0.25, LibreSpeed PHP 0.29, LibreSpeed Rust 0.35, OpenSpeedTest 0.15. Reported speed on a 1 Gbit/s line, Chrome, Upload: Graphite Meter 0.07, LibreSpeed Go 0.78, LibreSpeed PHP 1.26, LibreSpeed Rust 0.78, OpenSpeedTest 0.43. Reported speed on a 1 Gbit/s line, Firefox, Download: Graphite Meter 0.02, LibreSpeed Go 2.08, LibreSpeed PHP 1.40, LibreSpeed Rust 1.97, OpenSpeedTest 0.17. Reported speed on a 1 Gbit/s line, Firefox, Upload: Graphite Meter 0.05 (clear lead), LibreSpeed Go 3.81, LibreSpeed PHP 3.50, LibreSpeed Rust 3.75, OpenSpeedTest 1.22. Upload with a long queue, Chrome: Graphite Meter 0.26, LibreSpeed Go 4.42, LibreSpeed PHP 0.93, LibreSpeed Rust 4.48, OpenSpeedTest 1.44. Upload with a long queue, Firefox: Graphite Meter 0.27 (clear lead), LibreSpeed Go 3.15, LibreSpeed PHP 3.12, LibreSpeed Rust 2.16, OpenSpeedTest 1.79. Idle latency, Chrome: Graphite Meter 0.0, LibreSpeed Go −0.1, LibreSpeed PHP +0.1, LibreSpeed Rust −0.1, OpenSpeedTest +0.1. Idle latency, Firefox: Graphite Meter −0.2, LibreSpeed Go +0.9, LibreSpeed PHP +1.3, LibreSpeed Rust +0.8, OpenSpeedTest −0.1" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./server-dark.svg">
  <img src="./server-light.svg" alt="Server CPU and memory. Server CPU, HTTP/1.1, no encryption, Download, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 0.23, LibreSpeed PHP 0.27, LibreSpeed Rust 0.18, OpenSpeedTest 0.10. Server CPU, HTTP/1.1, no encryption, Upload, CPU s per GB: Graphite Meter 0.05 (clear lead), LibreSpeed Go 3.55, LibreSpeed PHP 3.73, LibreSpeed Rust 2.53, OpenSpeedTest 2.95. Server CPU, HTTP/2, TLS, Download, CPU s per GB: Graphite Meter 0.75 (clear lead), LibreSpeed Go 1.07, OpenSpeedTest 0.86. Server CPU, HTTP/2, TLS, Upload, CPU s per GB: Graphite Meter 3.33, LibreSpeed Go 4.37, OpenSpeedTest 4.29. Server CPU, HTTP/1.1 behind nginx, nginx included, Download, CPU s per GB: Graphite Meter 0.48 (clear lead), LibreSpeed PHP 2.10, OpenSpeedTest 1.55. Server CPU, HTTP/1.1 behind nginx, nginx included, Upload, CPU s per GB: Graphite Meter 3.78, LibreSpeed PHP 3.93, OpenSpeedTest 3.91. Server memory, direct, : Graphite Meter 16 (clear lead), LibreSpeed Go 48, LibreSpeed PHP 79, LibreSpeed Rust 22, OpenSpeedTest 29. Server memory behind nginx, : Graphite Meter 40 (clear lead), LibreSpeed PHP 623, OpenSpeedTest 218" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./browser-dark.svg">
  <img src="./browser-light.svg" alt="Browser CPU. 100 Mbit/s line, Chrome, Whole test, CPU s: Graphite Meter 7.8, LibreSpeed Go 7.0, LibreSpeed PHP 7.2, LibreSpeed Rust 7.4, OpenSpeedTest 14.2. 100 Mbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 46.8, LibreSpeed Go 35.7, LibreSpeed PHP 36.8, LibreSpeed Rust 37.9, OpenSpeedTest 41.3. 100 Mbit/s line, Firefox, Whole test, CPU s: Graphite Meter 12.3, LibreSpeed Go 8.6, LibreSpeed PHP 8.5, LibreSpeed Rust 8.6, OpenSpeedTest 20.3. 100 Mbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 74.2, LibreSpeed Go 45.2, LibreSpeed PHP 44.9, LibreSpeed Rust 45.3, OpenSpeedTest 59.0. 1 Gbit/s line, Chrome, Whole test, CPU s: Graphite Meter 14.7, LibreSpeed Go 14.2, LibreSpeed PHP 14.4, LibreSpeed Rust 14.5, OpenSpeedTest 29.7. 1 Gbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 9.2, LibreSpeed Go 7.6, LibreSpeed PHP 7.7, LibreSpeed Rust 7.9, OpenSpeedTest 8.8. 1 Gbit/s line, Firefox, Whole test, CPU s: Graphite Meter 18.8, LibreSpeed Go 16.5, LibreSpeed PHP 16.5, LibreSpeed Rust 16.4, OpenSpeedTest 36.2. 1 Gbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 11.8, LibreSpeed Go 9.4, LibreSpeed PHP 9.5, LibreSpeed Rust 9.4, OpenSpeedTest 10.9. No limit, Chrome, Whole test, CPU s: Graphite Meter 45.5, LibreSpeed Go 27.6, LibreSpeed PHP 27.8, LibreSpeed Rust 28.0, OpenSpeedTest 49.9. No limit, Chrome, Per GB transferred, CPU s: Graphite Meter 1.2 (clear lead), LibreSpeed Go 1.5, LibreSpeed PHP 1.5, LibreSpeed Rust 1.5, OpenSpeedTest 1.6. No limit, Firefox, Whole test, CPU s: Graphite Meter 44.9, LibreSpeed Go 31.5, LibreSpeed PHP 31.7, LibreSpeed Rust 31.2, OpenSpeedTest 53.4. No limit, Firefox, Per GB transferred, CPU s: Graphite Meter 2.0 (clear lead), LibreSpeed Go 3.6, LibreSpeed PHP 3.6, LibreSpeed Rust 3.6, OpenSpeedTest 3.1" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./http-dark.svg">
  <img src="./http-light.svg" alt="HTTP versions. 10 Gbit/s line, HTTP/1.1, no encryption, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.5, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.2. 10 Gbit/s line, HTTP/1.1, no encryption, Upload, Gbit/s: Graphite Meter 7.9, LibreSpeed Go 7.8, LibreSpeed PHP 7.7, LibreSpeed Rust 7.7, OpenSpeedTest 8.0. 10 Gbit/s line, HTTP/2, TLS, Download, Gbit/s: Graphite Meter 6.0, LibreSpeed Go 5.4, OpenSpeedTest 5.7. 10 Gbit/s line, HTTP/2, TLS, Upload, Gbit/s: Graphite Meter 4.7, LibreSpeed Go 3.1, OpenSpeedTest 4.5. 10 Gbit/s line, HTTP/3, TLS, Download, Gbit/s: Graphite Meter 2.5. 10 Gbit/s line, HTTP/3, TLS, Upload, Gbit/s: Graphite Meter 2.3. 10 Gbit/s line, WebTransport, TLS, Download, Gbit/s: Graphite Meter 2.5. 10 Gbit/s line, WebTransport, TLS, Upload, Gbit/s: Graphite Meter 1.8. 0.1 % packet loss, HTTP/1.1, no encryption, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 67, LibreSpeed PHP 68, LibreSpeed Rust 69, OpenSpeedTest 82. 0.1 % packet loss, HTTP/1.1, no encryption, Upload, Mbit/s: Graphite Meter 76, LibreSpeed Go 51, LibreSpeed PHP 40, LibreSpeed Rust 45, OpenSpeedTest 83. 0.1 % packet loss, HTTP/2, TLS, Download, Mbit/s: Graphite Meter 14, LibreSpeed Go 13, OpenSpeedTest 13. 0.1 % packet loss, HTTP/2, TLS, Upload, Mbit/s: Graphite Meter 12, LibreSpeed Go 11, OpenSpeedTest 10. 0.1 % packet loss, HTTP/3, TLS, Download, Mbit/s: Graphite Meter 89. 0.1 % packet loss, HTTP/3, TLS, Upload, Mbit/s: Graphite Meter 24. 0.1 % packet loss, WebTransport, TLS, Download, Mbit/s: Graphite Meter 97. 0.1 % packet loss, WebTransport, TLS, Upload, Mbit/s: Graphite Meter 598" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./terminal-dark.svg">
  <img src="./terminal-light.svg" alt="Terminal clients. No limit, Download, Gbit/s: Graphite Meter 124 (clear lead), … over HTTP/2 16, … over HTTP/3 7, LibreSpeed CLI 30, iperf3 34. No limit, Upload, Gbit/s: Graphite Meter 202 (clear lead), … over HTTP/2 19, … over HTTP/3 8, LibreSpeed CLI 19, iperf3 65. 10 Gbit/s line, Download, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.3, … over HTTP/3 6.0, LibreSpeed CLI 9.6, iperf3 9.6. 10 Gbit/s line, Upload, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.5, … over HTTP/3 7.1, LibreSpeed CLI 8.4, iperf3 9.6. 0.1 % packet loss, Download, Mbit/s: Graphite Meter 78, … over HTTP/2 13, … over HTTP/3 109, LibreSpeed CLI 42, iperf3 52. 0.1 % packet loss, Upload, Mbit/s: Graphite Meter 76, … over HTTP/2 13, … over HTTP/3 134, LibreSpeed CLI 38, iperf3 51" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./history-dark.svg">
  <img src="./history-light.svg" alt="Every published run in Chrome." width="100%">
</picture>

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter | 0.16.1 |
| Graphite Meter without loaded latency | 0.16.1 |
| LibreSpeed (Go) | 1.1.6 |
| LibreSpeed (PHP) | 6.3.3 |
| LibreSpeed (Rust) | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.16.1 |
| Graphite Meter Terminal without loaded latency | 0.16.1 |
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
| Graphite Meter · Chrome | **956.4** / **957.0** | **9.56** / 9.28 | 19.3 / 19.7 |
| Graphite Meter without loaded latency · Chrome | 956.3 / 956.9 | **9.56** / **9.54** | 19.8 / 19.6 |
| LibreSpeed (Go) · Chrome | 954.0 / 950.5 | 9.55 / 9.08 | 16.8 / 9.6 |
| LibreSpeed (PHP) · Chrome | 953.5 / 944.5 | 9.54 / 8.95 | 16.9 / 9.6 |
| LibreSpeed (Rust) · Chrome | 953.5 / 948.5 | 9.55 / 8.89 | 16.8 / 9.5 |
| OpenSpeedTest · Chrome | 955.2 / 953.3 | **9.56** / 9.08 | 19.1 / 20.6 |
| Graphite Meter Terminal | 956.4 / **956.8** | **9.56** / **9.56** | 19.6 / 19.5 |
| Graphite Meter Terminal without loaded latency | **956.6** / **956.8** | **9.56** / **9.56** | 19.4 / 19.0 |
| LibreSpeed CLI | 941.0 / 872.3 | 9.36 / 8.13 | 11.2 / 11.1 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 12.7 / 12.8 |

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
| Graphite Meter | 74 / 73 | 88 / 91 | 114 / 105 | 11.3 / 13.1 | -25 / -14 |
| LibreSpeed (Go) | 64 / 49 | 93 / 54 | 119 / 72 | 6.9 / 9.8 | -24 / -21 |
| LibreSpeed (PHP) | 66 / 38 | 90 / 38 | 116 / 54 | 6.9 / 10.9 | -19 / -25 |
| LibreSpeed (Rust) | 66 / 43 | 98 / 45 | 128 / 59 | 6.9 / 10.5 | -24 / -16 |
| OpenSpeedTest | **78** / **80** | 75 / 88 | 101 / 101 | 14.7 / 12.8 | -23 / -14 |
| iperf3 (reference) | 50 / 49 | 51 / 50 | 79 / 74 | 12.2 / 12.2 | -36 / -33 |

**1 % of packets lost, 100 Mbit/s line, Chrome**

| Download / upload, Mbit/s | Same seconds | Reported by the tool | Whole transfer | Length (s) | Reported against whole transfer (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter | 18.8 / 19.2 | 19.3 / 19.7 | 22.7 / 20.3 | 11.3 / 13.1 | -14 / -4 |
| LibreSpeed (Go) | 16.2 / 9.4 | 16.8 / 9.6 | 18.7 / 10.1 | 11.2 / 15.9 | -8 / -6 |
| LibreSpeed (PHP) | 16.5 / 9.7 | 16.9 / 9.6 | 17.6 / 10.5 | 11.4 / 15.7 | -6 / -9 |
| LibreSpeed (Rust) | 15.6 / 9.5 | 16.8 / 9.5 | 18.6 / 10.9 | 11.3 / 15.8 | -8 / -9 |
| OpenSpeedTest | **19.1** / **19.4** | 19.1 / 20.6 | 20.3 / 20.7 | 14.7 / 12.5 | -6 / -2 |
| iperf3 (reference) | 12.7 / 12.7 | 12.7 / 12.8 | 14.5 / 15.0 | 12.3 / 12.2 | -14 / -14 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.03 Gbit/s** (middle 50% -0.10 to +0.05). Graphite Meter reported more on **9/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 9.28 [7.74, 9.56] (n=15) | -3.0 [-19.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 9.54 [8.07, 9.56] (n=15) | -0.3 [-15.6, 0.0] (n=15) |
| LibreSpeed (Go) · Chrome | 9.08 [7.53, 9.52] (n=15) | -5.0 [-21.2, -0.5] (n=15) |
| LibreSpeed (PHP) · Chrome | 8.95 [7.40, 9.52] (n=15) | -6.4 [-22.6, -0.4] (n=15) |
| LibreSpeed (Rust) · Chrome | 8.89 [7.42, 9.54] (n=15) | -7.0 [-22.4, -0.2] (n=15) |
| OpenSpeedTest · Chrome | 9.08 [7.85, 9.52] (n=15) | -5.1 [-17.9, -0.5] (n=15) |
| Graphite Meter · Firefox | 9.53 [8.00, 9.56] (n=15) | -0.4 [-16.3, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | 9.56 [8.26, 9.56] (n=15) | 0.0 [-13.7, 0.0] (n=15) |
| LibreSpeed (Go) · Firefox | 6.71 [6.08, 7.52] (n=15) | -29.9 [-36.5, -21.4] (n=15) |
| LibreSpeed (PHP) · Firefox | 6.67 [6.00, 7.50] (n=15) | -30.2 [-37.2, -21.6] (n=15) |
| LibreSpeed (Rust) · Firefox | 6.92 [6.11, 7.40] (n=15) | -27.6 [-36.1, -22.6] (n=15) |
| OpenSpeedTest · Firefox | 7.20 [6.77, 8.29] (n=15) | -24.7 [-29.2, -13.3] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.13 [8.03, 8.42] (n=15) | -15.0 [-16.1, -11.9] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. The absolute difference is the median over all tests without the sign. Tests ran sequentially. App and iperf3 start times were a median of 3.5 minutes apart (maximum 10.7).

| Tool or client | Download signed difference (%) | Download median absolute difference (%) | Download tests within 1 % | Upload signed difference (%) | Upload median absolute difference (%) | Upload tests within 1 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | +0.1 [0.0, +0.1] (n=15) | 0.07 | 30/30 |
| Graphite Meter without loaded latency · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | 0.0 [0.0, +0.1] (n=15) | 0.06 | 30/30 |
| LibreSpeed (Go) · Chrome | -0.2 [-0.3, -0.1] (n=15) | 0.25 | 30/30 | -0.6 [-1.1, -0.2] (n=15) | 0.78 | 22/30 |
| LibreSpeed (PHP) · Chrome | -0.3 [-0.4, -0.1] (n=15) | 0.29 | 30/30 | -1.3 [-1.6, -1.0] (n=15) | 1.26 | 9/30 |
| LibreSpeed (Rust) · Chrome | -0.3 [-0.3, -0.2] (n=15) | 0.35 | 30/30 | -0.8 [-2.3, -0.4] (n=15) | 0.78 | 19/30 |
| OpenSpeedTest · Chrome | -0.1 [-0.2, -0.1] (n=15) | 0.15 | 30/30 | -0.3 [-1.1, -0.2] (n=15) | 0.43 | 23/30 |
| Graphite Meter · Firefox | 0.0 [0.0, 0.0] (n=15) | 0.02 | 30/30 | +0.1 [0.0, +0.1] (n=15) | 0.05 | 30/30 |
| Graphite Meter without loaded latency · Firefox | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | 0.0 [0.0, +0.1] (n=15) | 0.04 | 30/30 |
| LibreSpeed (Go) · Firefox | -2.6 [-4.3, -0.9] (n=15) | 2.08 | 12/30 | -3.9 [-4.3, -3.4] (n=15) | 3.81 | 0/30 |
| LibreSpeed (PHP) · Firefox | -1.1 [-2.5, -0.7] (n=15) | 1.40 | 12/30 | -3.7 [-4.3, -3.2] (n=15) | 3.50 | 0/30 |
| LibreSpeed (Rust) · Firefox | -1.9 [-3.8, -1.0] (n=15) | 1.97 | 11/30 | -3.8 [-4.7, -3.4] (n=15) | 3.75 | 0/30 |
| OpenSpeedTest · Firefox | -0.1 [-0.2, 0.0] (n=15) | 0.17 | 30/30 | -1.4 [-2.1, -1.3] (n=15) | 1.22 | 12/30 |
| Graphite Meter Terminal | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 |
| Graphite Meter Terminal without loaded latency | 0.0 [0.0, +0.1] (n=15) | 0.03 | 30/30 | 0.0 [0.0, 0.0] (n=15) | 0.03 | 30/30 |
| LibreSpeed CLI | -1.6 [-1.8, -1.3] (n=15) | 1.56 | 0/30 | -8.8 [-9.0, -8.7] (n=15) | 8.70 | 0/30 |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Downloads in Firefox can start fast and get slower after a few seconds, and each test counts different seconds. The charts therefore show what crossed the line from second 4 to 6 of every transfer.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 21.3 / 9.5 | 29.0 / 14.2 | 1.08 |
| Graphite Meter without loaded latency · Chrome | **21.7** / **9.8** | 28.8 / 14.4 | 0.98 |
| LibreSpeed (Go) · Chrome | 12.4 / 8.7 | 16.7 / 12.3 | 1.38 |
| LibreSpeed (PHP) · Chrome | 12.3 / 8.5 | 17.0 / 12.4 | 1.42 |
| LibreSpeed (Rust) · Chrome | 12.5 / 8.4 | 17.2 / 12.6 | 1.42 |
| OpenSpeedTest · Chrome | 11.3 / 8.7 | 15.1 / 13.1 | 1.43 |
| Graphite Meter · Firefox | 7.4 / 11.0 | 9.7 / 19.0 | 1.78 |
| Graphite Meter without loaded latency · Firefox | 7.6 / **11.2** | 9.7 / 18.7 | 1.58 |
| LibreSpeed (Go) · Firefox | 2.4 / 6.7 | 3.6 / 8.9 | 3.30 |
| LibreSpeed (PHP) · Firefox | 2.3 / 6.8 | 3.6 / 8.6 | 3.26 |
| LibreSpeed (Rust) · Firefox | 2.6 / 6.7 | 3.4 / 8.5 | 3.36 |
| OpenSpeedTest · Firefox | 4.2 / 7.1 | 5.8 / 9.5 | 2.91 |
| Graphite Meter Terminal | **132.6** / 208.2 | 231.7 / 341.2 | 0.03 |
| Graphite Meter Terminal without loaded latency | 132.2 / **221.9** | 229.9 / 340.3 | 0.03 |
| LibreSpeed CLI | 36.5 / 21.8 | 50.0 / 26.9 | 0.27 |
| iperf3 (reference) | 39.2 / 73.3 | 61.5 / 86.1 | 0.17 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 6/6 on AWS-kernel VMs, 9/9 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 1 | 143.3 | 160.1 | 12.1 | 48.5 | 1/1 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 208.2 | 179.0 | 22.5 | 79.8 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 5 | 190.8 | 207.8 | 14.6 | 54.6 | 5/5 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 2 | 252.1 | 209.0 | 20.1 | 74.0 | 2/2 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 6 | 267.4 | 264.2 | 25.4 | 76.6 | 6/6 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 956.4 / 957.0 | 0.058 | 0.053 | 15.7 |
| Graphite Meter without loaded latency · Chrome | 956.3 / 956.9 | **0.056** | **0.048** | **15.4** |
| LibreSpeed (Go) · Chrome | 954.0 / 950.5 | 0.232 | 3.362 | 48.0 |
| LibreSpeed (PHP) · Chrome | 953.5 / 944.5 | 0.268 | 3.600 | 78.7 |
| LibreSpeed (Rust) · Chrome | 953.5 / 948.5 | 0.186 | 2.568 | 22.4 |
| OpenSpeedTest · Chrome | 955.2 / 953.3 | 0.103 | 2.623 | 29.2 |
| Graphite Meter Terminal | 956.4 / 956.8 | 0.049 | 0.041 | 15.7 |
| Graphite Meter Terminal without loaded latency | 956.6 / 956.8 | **0.044** | **0.039** | **15.6** |
| LibreSpeed CLI | 941.0 / 872.3 | 0.217 | 2.715 | 67.0 |
| iperf3 (reference) | 956.4 / 956.4 | 0.172 | 2.415 | 19.2 |
| Graphite Meter · Firefox | 956.4 / 957.0 | **0.057** | 0.056 | 15.6 |
| Graphite Meter without loaded latency · Firefox | 956.3 / 956.8 | **0.057** | **0.053** | **15.2** |
| LibreSpeed (Go) · Firefox | 931.5 / 919.0 | 0.238 | 3.316 | 51.4 |
| LibreSpeed (PHP) · Firefox | 946.0 / 920.5 | 0.288 | 3.401 | 83.8 |
| LibreSpeed (Rust) · Firefox | 938.0 / 919.5 | 0.188 | 2.400 | 26.0 |
| OpenSpeedTest · Firefox | 955.8 / 943.2 | 0.106 | 2.592 | 29.3 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 6.5 / 6.5 | 0.05 | 0.04 | 0.10 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.5 | 0.04 | 0.04 | 0.09 |
| LibreSpeed (Go) · Chrome | 7.0 / 8.5 | 0.20 | 3.50 | 3.77 |
| LibreSpeed (PHP) · Chrome | 7.0 / 8.5 | 0.23 | 3.70 | 4.02 |
| LibreSpeed (Rust) · Chrome | 7.0 / 8.5 | 0.16 | 2.61 | 2.80 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.19 | 4.04 | 4.23 |
| Graphite Meter Terminal | 11.4 / 11.4 | 0.07 | 0.06 | 0.14 |
| Graphite Meter Terminal without loaded latency | 11.3 / 11.4 | 0.06 | 0.06 | 0.12 |
| LibreSpeed CLI | 15.7 / 15.3 | 0.43 | 4.87 | 5.53 |
| iperf3 (reference) | 12.1 / 12.1 | 0.26 | 3.67 | 4.05 |
| Graphite Meter · Firefox | 6.6 / 6.5 | 0.05 | 0.04 | 0.10 |
| Graphite Meter without loaded latency · Firefox | 6.5 / 6.5 | 0.05 | 0.04 | 0.09 |
| LibreSpeed (Go) · Firefox | 6.8 / 8.2 | 0.20 | 3.08 | 3.35 |
| LibreSpeed (PHP) · Firefox | 6.8 / 8.2 | 0.24 | 3.32 | 3.57 |
| LibreSpeed (Rust) · Firefox | 6.8 / 8.2 | 0.16 | 2.19 | 2.42 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.20 | 3.91 | 4.06 |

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
| Graphite Meter · Chrome | 30/30 | 17.8 | 0.17 | 7.04 | 0.05 | 7.08 | 42.69 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.0 | 0.20 | 6.79 | 1.24 | 7.97 | 40.88 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.0 | 0.20 | 6.80 | 0.76 | 7.46 | 37.77 |
| LibreSpeed (Rust) · Chrome | 30/30 | 18.0 | 0.20 | 7.27 | 0.55 | 7.65 | 38.80 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 0.34 | 14.25 | 0.82 | 14.59 | 42.49 |
| Graphite Meter · Firefox | 30/30 | 17.9 | 0.16 | 11.56 | 0.05 | 11.61 | 67.41 |
| LibreSpeed (Go) · Firefox | 30/30 | 17.6 | 0.19 | 8.44 | 1.31 | 9.46 | 49.41 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.7 | 0.19 | 8.49 | 0.74 | 8.89 | 46.81 |
| LibreSpeed (Rust) · Firefox | 30/30 | 17.7 | 0.19 | 8.64 | 0.53 | 8.94 | 46.75 |
| OpenSpeedTest · Firefox | 30/30 | 32.2 | 0.34 | 20.15 | 0.82 | 20.50 | 59.36 |

**HTTP/1.1, no encryption, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.4 | 1.60 | 14.43 | 0.10 | 14.51 | 9.08 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.2 | 1.88 | 14.63 | 3.77 | 17.97 | 9.55 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.2 | 1.89 | 14.86 | 4.02 | 19.09 | 10.10 |
| LibreSpeed (Rust) · Chrome | 30/30 | 18.2 | 1.86 | 14.62 | 2.80 | 17.00 | 9.29 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 3.37 | 29.36 | 4.23 | 35.27 | 10.41 |
| Graphite Meter · Firefox | 30/30 | 17.5 | 1.59 | 18.36 | 0.10 | 18.44 | 11.55 |
| LibreSpeed (Go) · Firefox | 30/30 | 17.8 | 1.75 | 16.81 | 3.35 | 20.08 | 11.36 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.8 | 1.73 | 16.70 | 3.57 | 20.28 | 11.69 |
| LibreSpeed (Rust) · Firefox | 30/30 | 17.8 | 1.73 | 16.72 | 2.42 | 19.04 | 10.57 |
| OpenSpeedTest · Firefox | 30/30 | 32.4 | 3.32 | 36.75 | 4.06 | 40.81 | 12.17 |

**HTTP/1.1, no encryption, 10 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 19.2 | 15.05 | 27.23 | 0.50 | 27.73 | 1.49 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.7 | 17.60 | 26.04 | 6.58 | 31.68 | 1.80 |
| LibreSpeed (PHP) · Chrome | 30/30 | 17.8 | 17.32 | 26.16 | 6.68 | 31.91 | 1.84 |
| LibreSpeed (Rust) · Chrome | 30/30 | 17.8 | 17.28 | 26.40 | 5.46 | 31.06 | 1.80 |
| OpenSpeedTest · Chrome | 30/30 | 32.1 | 31.43 | 46.81 | 7.38 | 53.27 | 1.70 |
| Graphite Meter · Firefox | 30/30 | 23.3 | 18.97 | 39.12 | 0.71 | 39.78 | 2.14 |
| LibreSpeed (Go) · Firefox | 30/30 | 19.5 | 9.68 | 30.64 | 3.36 | 34.00 | 3.52 |
| LibreSpeed (PHP) · Firefox | 30/30 | 19.8 | 9.31 | 29.99 | 3.35 | 33.34 | 3.58 |
| LibreSpeed (Rust) · Firefox | 30/30 | 19.7 | 9.48 | 30.03 | 2.76 | 32.89 | 3.46 |
| OpenSpeedTest · Firefox | 30/30 | 32.1 | 18.56 | 53.19 | 4.86 | 58.28 | 3.13 |

**HTTP/1.1, no encryption, no limit**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 26.3 | 42.22 | 45.56 | 1.65 | 47.45 | 1.12 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.7 | 19.56 | 27.39 | 7.54 | 34.86 | 1.75 |
| LibreSpeed (PHP) · Chrome | 30/30 | 17.8 | 19.26 | 27.66 | 7.98 | 35.64 | 1.82 |
| LibreSpeed (Rust) · Chrome | 30/30 | 17.8 | 19.17 | 27.99 | 6.06 | 34.19 | 1.74 |
| OpenSpeedTest · Chrome | 30/30 | 32.0 | 34.21 | 49.34 | 9.08 | 58.43 | 1.69 |
| Graphite Meter · Firefox | 30/30 | 26.5 | 25.34 | 45.13 | 0.79 | 45.90 | 1.81 |
| LibreSpeed (Go) · Firefox | 30/30 | 19.8 | 9.54 | 30.98 | 3.15 | 34.12 | 3.65 |
| LibreSpeed (PHP) · Firefox | 30/30 | 19.9 | 9.76 | 31.83 | 3.28 | 35.34 | 3.63 |
| LibreSpeed (Rust) · Firefox | 30/30 | 19.5 | 9.70 | 30.55 | 2.82 | 33.37 | 3.67 |
| OpenSpeedTest · Firefox | 30/30 | 32.1 | 18.48 | 53.70 | 5.53 | 59.23 | 3.21 |

**HTTP/2, TLS, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 16.9 | 1.51 | 10.58 | 3.09 | 13.49 | 8.90 |
| LibreSpeed (Go) · Chrome | 30/30 | 18.0 | 1.31 | 9.61 | 3.06 | 12.67 | 9.66 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 3.35 | 19.68 | 7.52 | 27.84 | 8.24 |

**HTTP/2, TLS, 10 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 26.3 | 16.01 | 36.64 | 11.03 | 47.72 | 3.02 |
| LibreSpeed (Go) · Chrome | 30/30 | 17.7 | 8.58 | 23.88 | 11.53 | 35.15 | 4.10 |
| OpenSpeedTest · Chrome | 30/30 | 32.1 | 19.56 | 46.84 | 19.98 | 67.38 | 3.40 |

**HTTP/1.1 behind nginx, nginx included, 1 Gbit/s line**

| Tool | Tests | Length (s) | Link (GB) | Browser CPU (s) | Server CPU (s) | Both per test (CPU s) | Both per link GB (CPU s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 30/30 | 17.4 | 1.60 | 14.89 | 3.25 | 18.07 | 11.27 |
| LibreSpeed (PHP) · Chrome | 30/30 | 18.1 | 1.80 | 13.36 | 5.14 | 19.87 | 10.69 |
| OpenSpeedTest · Chrome | 30/30 | 32.3 | 3.35 | 29.39 | 7.70 | 38.19 | 11.38 |
| Graphite Meter · Firefox | 30/30 | 17.6 | 1.59 | 19.04 | 3.23 | 22.07 | 13.83 |
| LibreSpeed (PHP) · Firefox | 30/30 | 17.9 | 1.58 | 15.71 | 4.99 | 21.25 | 12.76 |
| OpenSpeedTest · Firefox | 30/30 | 32.3 | 3.23 | 36.27 | 7.70 | 43.65 | 13.20 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.1 [-0.3, +0.1] (n=15) | -0.3 [-0.6, 0.0] (n=15) | -0.002 [-0.004, -0.001] (n=15) | -0.001 [-0.002, +0.001] (n=15) | -0.01 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Firefox | 0.0 [-0.2, +0.2] (n=15) | -0.2 [-0.4, +0.6] (n=15) | -0.003 [-0.004, -0.001] (n=15) | -0.003 [-0.005, -0.001] (n=15) | -0.01 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Terminal | +0.3 [0.0, +0.6] (n=15) | 0.0 [-0.1, +0.1] (n=15) | -0.002 [-0.003, +0.001] (n=15) | -0.002 [-0.004, +0.001] (n=15) | -0.02 [-0.02, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [0.000, +0.001] (n=15) | 0.000 [-0.002, +0.002] (n=15) | -0.05 [-0.08, -0.03] (n=15) |
| Unshaped | Terminal | -1,050.0 [-2,787.5, +100.0] (n=15) | +8,500.0 [-34,475.0, +16,650.0] (n=15) | +0.001 [0.000, +0.001] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.05 [-0.34, +0.12] (n=15) |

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
| Graphite Meter · Chrome | 957.0 | 999.7 | 955.0 [951.3, 957.1] (n=15) | 26/30 |
| Graphite Meter without loaded latency · Chrome | 956.9 | 996.2 | 953.2 [951.2, 956.3] (n=15) | 24/30 |
| LibreSpeed (Go) · Chrome | 950.5 | 986.1 | 953.5 [912.3, 959.7] (n=15) | 7/30 |
| LibreSpeed (PHP) · Chrome | 944.5 | 988.2 | 945.7 [861.7, 957.2] (n=15) | 2/30 |
| LibreSpeed (Rust) · Chrome | 948.5 | 992.4 | 928.8 [818.2, 936.8] (n=15) | 6/30 |
| OpenSpeedTest · Chrome | 953.3 | 1,000.1 | 970.5 [935.6, 975.6] (n=15) | 5/30 |
| Graphite Meter · Firefox | 957.0 | 996.8 | 951.8 [946.0, 955.9] (n=15) | 22/30 |
| Graphite Meter without loaded latency · Firefox | 956.8 | 997.6 | 954.4 [949.2, 956.9] (n=15) | 23/30 |
| LibreSpeed (Go) · Firefox | 919.0 | 972.6 | 871.7 [848.0, 895.3] (n=15) | 0/30 |
| LibreSpeed (PHP) · Firefox | 920.5 | 978.2 | 870.8 [838.7, 898.7] (n=15) | 0/30 |
| LibreSpeed (Rust) · Firefox | 919.5 | 968.6 | 874.8 [833.5, 886.2] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 943.2 | 999.2 | 930.9 [914.4, 940.0] (n=15) | 0/30 |
| Graphite Meter Terminal | 956.8 | 1,000.6 | 979.1 [976.5, 980.2] (n=15) | 29/30 |
| Graphite Meter Terminal without loaded latency | 956.8 | 999.5 | 982.2 [978.7, 983.2] (n=15) | 26/30 |
| LibreSpeed CLI | 872.3 | 988.6 | 926.8 [912.6, 940.5] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 1,000.2 | 982.5 [981.0, 983.4] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 11/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 12/30 |
| LibreSpeed (Go) · Chrome | 27.5 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 0/30 |
| LibreSpeed (PHP) · Chrome | 29.0 | 31.0 | 29.7 [29.7, 29.7] (n=15) | 23/30 |
| LibreSpeed (Rust) · Chrome | 27.5 | 31.0 | 29.7 [29.7, 29.7] (n=15) | 0/30 |
| OpenSpeedTest · Chrome | 29.1 | 30.9 | 29.7 [29.6, 29.8] (n=15) | 26/30 |
| Graphite Meter · Firefox | 28.7 | 30.9 | 29.5 [29.4, 29.6] (n=15) | 12/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 31.0 | 29.6 [29.5, 29.6] (n=15) | 16/30 |
| LibreSpeed (Go) · Firefox | 29.5 | 30.9 | 29.7 [29.6, 29.8] (n=15) | 30/30 |
| LibreSpeed (PHP) · Firefox | 29.4 | 30.9 | 29.7 [29.6, 29.7] (n=15) | 28/30 |
| LibreSpeed (Rust) · Firefox | 29.2 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 24/30 |
| OpenSpeedTest · Firefox | 29.1 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 29/30 |
| Graphite Meter Terminal | 28.5 | 31.0 | 29.7 [29.7, 29.8] (n=15) | 8/30 |
| Graphite Meter Terminal without loaded latency | 28.6 | 30.9 | 29.6 [29.6, 29.6] (n=15) | 9/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 27/30 |
| iperf3 (reference) | 28.7 | 30.9 | 29.8 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.0 [-0.1, 0.0] (n=15) | +0.1 [+0.1, +0.2] (n=15) | +0.1 [0.0, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed (Go) · Chrome | -0.1 [-0.2, 0.0] (n=15) | 0.0 [-0.1, 0.0] (n=15) | -0.2 [-0.3, -0.2] (n=15) |
| LibreSpeed (PHP) · Chrome | +0.1 [-0.1, +0.2] (n=15) | +0.2 [0.0, +0.2] (n=15) | +0.3 [+0.3, +0.6] (n=15) |
| LibreSpeed (Rust) · Chrome | -0.1 [-0.3, -0.1] (n=15) | -0.1 [-0.2, 0.0] (n=15) | -0.2 [-0.3, -0.2] (n=15) |
| OpenSpeedTest · Chrome | +0.1 [-0.3, +0.3] (n=15) | -0.2 [-0.3, +0.2] (n=15) | +0.6 [+0.3, +0.8] (n=15) |
| Graphite Meter · Firefox | -0.2 [-0.4, -0.1] (n=15) | +0.3 [+0.3, +0.6] (n=15) | -0.2 [-0.2, +0.2] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed (Go) · Firefox | +0.9 [+0.8, +1.2] (n=15) | +1.0 [+0.8, +1.3] (n=15) | +1.3 [+0.8, +1.7] (n=15) |
| LibreSpeed (PHP) · Firefox | +1.3 [+0.9, +1.5] (n=15) | +1.2 [+0.8, +1.3] (n=15) | +1.6 [+1.3, +1.8] (n=15) |
| LibreSpeed (Rust) · Firefox | +0.8 [+0.6, +1.2] (n=15) | +0.8 [+0.7, +1.1] (n=15) | +1.2 [+0.9, +1.6] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.2, +0.3] (n=15) | +0.5 [+0.3, +0.8] (n=15) | +0.6 [+0.3, +0.8] (n=15) |
| Graphite Meter Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.2 [-0.2, +0.3] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | 0.0 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 91.0 / 86.3 | 193.3 / 188.8 |
| Graphite Meter without loaded latency · Chrome | — / 86.3 | — / 189.7 |
| Graphite Meter · Firefox | 94.0 / 88.4 | 195.5 / 191.1 |
| Graphite Meter without loaded latency · Firefox | — / 87.2 | — / 188.1 |
| Graphite Meter Terminal | 96.8 / 93.2 | 200.0 / 196.3 |
| Graphite Meter Terminal without loaded latency | — / 95.8 | — / 196.6 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | +3.5 [+2.9, +4.7] (n=15) | +3.6 [+3.3, +5.3] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter · Firefox | +5.4 [+4.6, +7.7] (n=15) | +5.0 [+3.4, +6.3] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +3.5 [+2.3, +3.9] (n=15) | +4.2 [+2.4, +4.6] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |
### Figures by runner CPU

GitHub hands out runners with different CPUs at random, and the fastest model moves roughly two to four times as
much data through a browser as the slowest. Figures that depend on the CPU are therefore given for the same machine mix in every
run: the median for each of the five common CPU models, then their geometric mean, each model counting equally. Every tool runs
on every machine and gets the same treatment.

The number of machines is in brackets. 6 × Xeon 6975P-C, 5 × EPYC 9V74, 2 × Xeon 8573C, 1 × EPYC 7763, 1 × EPYC 9V45.

**Download without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 27.7 | 19.4 | 28.2 | 16.8 | 12.0 | **19.8** |
| LibreSpeed (Go) · Chrome | 15.9 | 11.4 | 14.6 | 10.4 | 9.2 | **12.0** |
| LibreSpeed (PHP) · Chrome | 16.0 | 11.3 | 14.5 | 10.5 | 9.2 | **12.0** |
| LibreSpeed (Rust) · Chrome | 16.1 | 11.5 | 14.8 | 10.8 | 9.3 | **12.3** |
| OpenSpeedTest · Chrome | 14.0 | 10.1 | 12.5 | 9.3 | 8.0 | **10.5** |
| Graphite Meter · Firefox | 9.3 | 6.7 | 9.3 | 6.2 | 4.7 | **7.0** |
| LibreSpeed (Go) · Firefox | 3.2 | 2.2 | 2.7 | 2.0 | 1.7 | **2.3** |
| LibreSpeed (PHP) · Firefox | 3.3 | 2.2 | 2.9 | 2.0 | 1.5 | **2.3** |
| LibreSpeed (Rust) · Firefox | 3.1 | 2.4 | 2.7 | 2.0 | 1.5 | **2.3** |
| OpenSpeedTest · Firefox | 5.7 | 3.8 | 4.4 | 2.7 | 2.2 | **3.6** |
| Graphite Meter Terminal | 223.6 | 147.1 | 129.4 | 97.3 | 69.8 | **123.7** |
| LibreSpeed CLI | 45.6 | 34.2 | 49.3 | 19.7 | 14.5 | **29.4** |
| iperf3 (reference) | 56.5 | 36.4 | 43.4 | 22.3 | 23.1 | **34.1** |

**Upload without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 13.3 | 8.3 | 10.8 | 7.5 | 4.9 | **8.5** |
| LibreSpeed (Go) · Chrome | 11.9 | 7.9 | 10.3 | 6.3 | 4.3 | **7.7** |
| LibreSpeed (PHP) · Chrome | 12.0 | 7.9 | 10.2 | 6.2 | 4.3 | **7.6** |
| LibreSpeed (Rust) · Chrome | 12.2 | 7.7 | 10.5 | 6.2 | 4.3 | **7.7** |
| OpenSpeedTest · Chrome | 12.8 | 8.0 | 11.0 | 6.5 | 4.7 | **8.1** |
| Graphite Meter · Firefox | 17.6 | 10.1 | 11.0 | 8.2 | 5.9 | **9.9** |
| LibreSpeed (Go) · Firefox | 8.0 | 6.0 | 7.9 | 5.4 | 4.4 | **6.2** |
| LibreSpeed (PHP) · Firefox | 8.0 | 6.1 | 7.7 | 5.5 | 4.4 | **6.2** |
| LibreSpeed (Rust) · Firefox | 8.0 | 6.0 | 7.4 | 5.2 | 4.4 | **6.1** |
| OpenSpeedTest · Firefox | 9.0 | 6.7 | 8.2 | 6.2 | 5.4 | **7.0** |
| Graphite Meter Terminal | 267.4 | 252.1 | 208.2 | 190.8 | 143.3 | **207.4** |
| LibreSpeed CLI | 25.4 | 20.1 | 22.5 | 14.6 | 12.1 | **18.3** |
| iperf3 (reference) | 76.6 | 74.0 | 79.8 | 54.6 | 48.5 | **65.4** |

**Download on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.57 | 9.57 | 9.57 | 9.56 | 9.56 | **9.57** |
| LibreSpeed (Go) · Chrome | 9.56 | 9.57 | 9.51 | 9.49 | 9.00 | **9.42** |
| LibreSpeed (PHP) · Chrome | 9.57 | 9.54 | 9.54 | 9.52 | 8.84 | **9.40** |
| LibreSpeed (Rust) · Chrome | 9.56 | 9.57 | 9.53 | 9.51 | 9.03 | **9.44** |
| OpenSpeedTest · Chrome | 9.57 | 9.13 | 9.56 | 9.29 | 8.13 | **9.12** |
| Graphite Meter · Firefox | 8.39 | 6.52 | 8.29 | 6.11 | 4.74 | **6.66** |
| LibreSpeed (Go) · Firefox | 3.33 | 2.51 | 2.78 | 2.06 | 1.67 | **2.40** |
| LibreSpeed (PHP) · Firefox | 3.21 | 2.40 | 2.91 | 1.98 | 1.61 | **2.34** |
| LibreSpeed (Rust) · Firefox | 3.31 | 2.39 | 2.78 | 2.04 | 1.82 | **2.41** |
| OpenSpeedTest · Firefox | 5.64 | 3.72 | 4.23 | 2.74 | 2.25 | **3.53** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 9.36 | 9.35 | 9.36 | 9.35 | 9.36 | **9.36** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Upload on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.56 | 8.33 | 9.56 | 7.87 | 5.07 | **7.88** |
| LibreSpeed (Go) · Chrome | 9.54 | 8.15 | 9.50 | 7.55 | 4.94 | **7.73** |
| LibreSpeed (PHP) · Chrome | 9.53 | 8.11 | 9.47 | 7.44 | 4.72 | **7.62** |
| LibreSpeed (Rust) · Chrome | 9.55 | 8.10 | 9.52 | 7.45 | 4.81 | **7.66** |
| OpenSpeedTest · Chrome | 9.52 | 8.27 | 9.53 | 7.95 | 5.23 | **7.92** |
| Graphite Meter · Firefox | 9.56 | 8.95 | 9.55 | 7.92 | 5.94 | **8.26** |
| LibreSpeed (Go) · Firefox | 7.52 | 6.13 | 7.64 | 6.08 | 4.98 | **6.39** |
| LibreSpeed (PHP) · Firefox | 7.50 | 6.11 | 7.79 | 6.04 | 4.92 | **6.38** |
| LibreSpeed (Rust) · Firefox | 7.41 | 6.18 | 7.41 | 6.23 | 5.00 | **6.38** |
| OpenSpeedTest · Firefox | 8.29 | 6.64 | 8.36 | 6.82 | 5.70 | **7.09** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 8.44 | 8.08 | 8.41 | 8.03 | 7.59 | **8.10** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Server CPU, download on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.040 | 0.051 | 0.064 | 0.079 | 0.085 | **0.061** |
| LibreSpeed (Go) · Chrome | 0.203 | 0.271 | 0.176 | 0.256 | 0.240 | **0.226** |
| LibreSpeed (PHP) · Chrome | 0.254 | 0.308 | 0.246 | 0.294 | 0.268 | **0.273** |
| LibreSpeed (Rust) · Chrome | 0.177 | 0.237 | 0.132 | 0.195 | 0.192 | **0.183** |
| OpenSpeedTest · Chrome | 0.060 | 0.092 | 0.116 | 0.132 | 0.141 | **0.104** |
| Graphite Meter · Firefox | 0.047 | 0.051 | 0.070 | 0.074 | 0.084 | **0.064** |
| LibreSpeed (Go) · Firefox | 0.211 | 0.277 | 0.206 | 0.258 | 0.245 | **0.238** |
| LibreSpeed (PHP) · Firefox | 0.249 | 0.327 | 0.246 | 0.296 | 0.277 | **0.277** |
| LibreSpeed (Rust) · Firefox | 0.175 | 0.231 | 0.120 | 0.200 | 0.198 | **0.181** |
| OpenSpeedTest · Firefox | 0.062 | 0.093 | 0.109 | 0.125 | 0.141 | **0.102** |
| Graphite Meter Terminal | 0.025 | 0.047 | 0.049 | 0.064 | 0.072 | **0.048** |
| LibreSpeed CLI | 0.210 | 0.269 | 0.189 | 0.242 | 0.219 | **0.224** |
| iperf3 (reference) | 0.160 | 0.213 | 0.126 | 0.188 | 0.327 | **0.192** |

**Server CPU, upload on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.034 | 0.045 | 0.060 | 0.075 | 0.067 | **0.054** |
| LibreSpeed (Go) · Chrome | 2.390 | 3.213 | 3.972 | 4.673 | 3.940 | **3.547** |
| LibreSpeed (PHP) · Chrome | 2.203 | 3.580 | 4.758 | 4.813 | 3.987 | **3.728** |
| LibreSpeed (Rust) · Chrome | 1.483 | 2.374 | 2.616 | 3.601 | 3.106 | **2.527** |
| OpenSpeedTest · Chrome | 1.630 | 2.562 | 3.690 | 4.004 | 3.609 | **2.948** |
| Graphite Meter · Firefox | 0.037 | 0.050 | 0.073 | 0.075 | 0.071 | **0.059** |
| LibreSpeed (Go) · Firefox | 2.409 | 3.296 | 4.282 | 4.547 | 3.800 | **3.579** |
| LibreSpeed (PHP) · Firefox | 2.072 | 3.390 | 4.558 | 4.588 | 3.785 | **3.540** |
| LibreSpeed (Rust) · Firefox | 1.555 | 2.314 | 3.139 | 3.488 | 3.205 | **2.632** |
| OpenSpeedTest · Firefox | 1.547 | 2.587 | 3.668 | 3.990 | 3.565 | **2.911** |
| Graphite Meter Terminal | 0.024 | 0.044 | 0.041 | 0.060 | 0.064 | **0.044** |
| LibreSpeed CLI | 2.020 | 2.568 | 3.471 | 4.067 | 3.529 | **3.037** |
| iperf3 (reference) | 1.567 | 2.346 | 3.880 | 3.926 | 3.509 | **2.875** |

**Client CPU on a 100 Mbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 41.83 | 47.33 | 39.70 | 48.23 | 59.39 | **46.83** |
| LibreSpeed (Go) · Chrome | 34.39 | 36.03 | 29.13 | 34.77 | 46.40 | **35.73** |
| LibreSpeed (PHP) · Chrome | 34.50 | 37.25 | 29.63 | 36.36 | 48.60 | **36.78** |
| LibreSpeed (Rust) · Chrome | 35.57 | 37.50 | 30.59 | 37.30 | 51.11 | **37.86** |
| OpenSpeedTest · Chrome | 40.71 | 41.20 | 30.13 | 41.84 | 56.55 | **41.26** |
| Graphite Meter · Firefox | 63.68 | 74.62 | 63.02 | 80.88 | 92.98 | **74.22** |
| LibreSpeed (Go) · Firefox | 44.29 | 41.35 | 35.76 | 46.51 | 61.95 | **45.20** |
| LibreSpeed (PHP) · Firefox | 44.04 | 41.94 | 33.22 | 47.54 | 62.64 | **44.91** |
| LibreSpeed (Rust) · Firefox | 44.60 | 42.00 | 35.53 | 46.20 | 61.82 | **45.27** |
| OpenSpeedTest · Firefox | 56.83 | 56.01 | 44.06 | 61.86 | 82.31 | **58.98** |
| Graphite Meter Terminal | 0.30 | 0.25 | 0.20 | 0.32 | 0.33 | **0.27** |
| LibreSpeed CLI | 10.30 | 7.49 | 7.46 | 9.25 | 12.92 | **9.28** |
| iperf3 (reference) | 2.87 | 2.64 | 2.10 | 2.43 | 3.25 | **2.63** |

**Client CPU without a speed limit (s/GB)**

| Tool or client | Xeon 6975P-C (6) | Xeon 8573C (2) | EPYC 9V45 (1) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.79 | 1.23 | 0.85 | 1.39 | 2.04 | **1.18** |
| LibreSpeed (Go) · Chrome | 1.07 | 1.54 | 1.19 | 1.81 | 2.32 | **1.53** |
| LibreSpeed (PHP) · Chrome | 1.07 | 1.58 | 1.21 | 1.81 | 2.36 | **1.54** |
| LibreSpeed (Rust) · Chrome | 1.07 | 1.57 | 1.18 | 1.81 | 2.36 | **1.53** |
| OpenSpeedTest · Chrome | 1.07 | 1.62 | 1.24 | 1.85 | 2.42 | **1.57** |
| Graphite Meter · Firefox | 1.19 | 2.01 | 1.64 | 2.32 | 3.22 | **1.97** |
| LibreSpeed (Go) · Firefox | 2.56 | 3.66 | 2.83 | 4.27 | 5.15 | **3.57** |
| LibreSpeed (PHP) · Firefox | 2.53 | 3.66 | 2.91 | 4.26 | 5.27 | **3.60** |
| LibreSpeed (Rust) · Firefox | 2.53 | 3.68 | 2.87 | 4.30 | 5.23 | **3.59** |
| OpenSpeedTest · Firefox | 2.14 | 3.21 | 2.51 | 3.76 | 4.57 | **3.12** |
| Graphite Meter Terminal | 0.02 | 0.04 | 0.03 | 0.04 | 0.06 | **0.04** |
| LibreSpeed CLI | 0.25 | 0.30 | 0.26 | 0.38 | 0.51 | **0.33** |
| iperf3 (reference) | 0.13 | 0.18 | 0.12 | 0.20 | 0.22 | **0.16** |


## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.16.1, LibreSpeed 6.3.3, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.16.1, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.112, firefox 162.0.2.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.7 [95.6, 95.7] | +0.1 % | 95.7 [95.7, 95.8] | +0.1 % | 20.2 (20.2) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.8] | +0.0 % | 95.7 [95.7, 95.8] | +0.1 % | 20.0 (20.2) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.8 [95.7, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.7 [95.6, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 95.6 [95.5, 95.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.2] | -0.5 % | 96.5 [95.8, 97.2] | +0.9 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.7 [94.7, 94.8] | -0.9 % | 93.3 [92.4, 94.1] | -2.5 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.0, 95.6] | -0.4 % | 95.3 [95.0, 96.2] | -0.4 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.2 [95.2, 95.6] | -0.5 % | 95.0 [94.3, 95.5] | -0.6 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.2 [95.0, 95.3] | -0.5 % | 95.3 [94.8, 95.9] | -0.4 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 94.8 [94.4, 95.7] | -0.9 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.1, 95.3] | -0.4 % | 95.3 [94.8, 95.6] | -0.3 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 96.0 [95.6, 96.5] | +0.3 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.7, 95.8] | +0.1 % | 96.2 [95.8, 97.0] | +0.6 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.4 [956.2, 956.5] | +0.0 % | 957.0 [956.6, 957.4] | +0.1 % | 20.2 (20.2) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.3 [956.2, 956.6] | -0.0 % | 956.8 [956.7, 956.9] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 954.7 [954.7, 954.7] | -0.2 % | 954.6 [954.6, 954.6] | -0.2 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.2, 949.3] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.4 [956.3, 957.0] | -0.0 % | 956.7 [956.6, 956.9] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.4 [956.2, 956.6] | -0.0 % | 956.9 [956.5, 957.3] | +0.0 % | 20.0 (20.2) | 26.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 953.5 [953.3, 953.7] | -0.3 % | 954.0 [953.4, 954.4] | -0.3 % | 20.2 (20.2) | 20.6 (n/a) | 20.6 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 947.7 [945.1, 952.0] | n/a | 941.0 [938.9, 941.1] | n/a | 20.2 (20.2) | 20.5 (n/a) | 20.6 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.3 [956.2, 956.5] | -0.0 % | 956.9 [956.4, 957.2] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.3 [956.1, 956.5] | -0.0 % | 956.8 [956.5, 957.0] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 954.7 [937.3, 955.9] | n/a | 941.0 [940.3, 941.1] | n/a | 20.4 (20.2) | 20.5 (n/a) | 20.6 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.4 [956.4, 956.5] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 944.5 [939.0, 947.8] | -1.2 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 941.4 [937.9, 944.0] | -1.6 % | 873.2 [870.4, 875.3] | -8.7 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 944.5 [933.8, 953.8] | -1.2 % | 923.0 [914.5, 925.0] | -3.5 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 949.0 [945.5, 954.5] | -0.8 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 936.5 [919.3, 950.0] | -2.1 % | 920.0 [913.3, 926.0] | -3.8 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 951.0 [949.0, 952.0] | -0.6 % | 412.0 [411.0, 414.0] | -56.9 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [953.0, 954.8] | -0.3 % | 949.0 [946.0, 954.3] | -0.8 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 937.5 [919.5, 950.0] | -2.0 % | 920.5 [914.5, 924.5] | -3.8 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.2 [954.3, 956.1] | -0.1 % | 952.7 [947.1, 954.9] | -0.4 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 955.8 [954.2, 957.2] | -0.1 % | 944.8 [935.8, 948.3] | -1.2 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 952.5 [950.3, 954.4] | -0.4 % | 944.1 [940.8, 946.5] | -1.3 % | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9565.1 [9563.0, 9567.4] | +0.0 % | 9277.1 [7837.9, 9562.5] | -3.0 % | 2.1 (2.1) | 2.5 (n/a) | 2.9 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9540.0 [9540.0, 9540.0] | -0.3 % | 9540.0 [9540.0, 9540.0] | -0.3 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 5780.0 [5240.0, 7680.0] | n/a | 7340.0 [7252.5, 7845.0] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 7088.6 [6064.5, 8322.8] | -25.9 % | 9526.3 [8017.8, 9563.2] | -0.4 % | 2.0 (2.1) | 3.0 (n/a) | 11.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6323.8 [5725.7, 7134.8] | -33.9 % | 5409.5 [3508.2, 7589.7] | -43.4 % | 2.1 (2.1) | 2.5 (n/a) | 2.7 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2623.5 [2258.2, 3036.3] | n/a | 2374.1 [1849.6, 2913.6] | n/a | 2.1 (2.1) | 2.4 (n/a) | 3.9 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9564.2 [9562.7, 9565.9] | +0.0 % | 9536.6 [8115.2, 9562.8] | -0.3 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 7391.2 [6428.9, 8642.2] | -22.7 % | 9559.6 [8247.2, 9564.1] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2632.1 [2254.4, 2892.9] | n/a | 1607.2 [1563.6, 1878.6] | n/a | 2.2 (2.1) | 2.6 (n/a) | 3.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9550.5 [9500.0, 9573.5] | -0.1 % | 8952.0 [7492.8, 9518.0] | -6.4 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.1 [9354.9, 9355.9] | -2.2 % | 8136.0 [8022.0, 8438.1] | -14.9 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2510.5 [2030.0, 3197.0] | -73.8 % | 6674.5 [5983.8, 7557.0] | -30.2 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9544.0 [9509.0, 9567.5] | -0.2 % | 9083.0 [7429.3, 9528.0] | -5.0 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2741.0 [2107.8, 3315.3] | -71.3 % | 6706.0 [6069.3, 7473.5] | -29.9 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 5794.5 [4686.0, 7370.8] | -39.4 % | 3556.0 [3073.3, 3669.5] | -62.8 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9555.0 [9525.0, 9573.8] | -0.1 % | 8890.5 [7485.5, 9526.0] | -7.0 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2557.5 [2069.0, 3247.8] | -73.3 % | 6921.5 [6153.8, 7400.5] | -27.6 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9556.4 [9169.4, 9566.7] | -0.1 % | 9080.5 [7816.9, 9515.4] | -5.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 4106.7 [2731.4, 5551.8] | -57.1 % | 7351.1 [6645.7, 8149.8] | -23.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 6070.8 [5021.6, 7957.4] | -36.5 % | 5453.6 [3604.4, 7111.6] | -43.0 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 287.0 [286.9, 287.2] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.2) | 89.6 (85.8) | 192.9 (188.1) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.5, 28.7] | -0.1 % | 20.2 (20.2) | 95.7 (93.5) | 200.5 (196.7) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.4, 28.7] | -0.1 % | n/a (20.2) | n/a (96.1) | n/a (196.4) |
| Graphite Meter Browser, firefox | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.2) | 92.5 (87.1) | 195.3 (190.5) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.2) | n/a (85.5) | n/a (190.0) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 287.0 [286.9, 287.1] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.2) | n/a (86.7) | n/a (188.2) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.2) | n/a (176.3) | n/a (192.2) |
| LibreSpeed, chrome | 30/30 | payload | 286.5 [286.0, 287.0] | -0.1 % | 28.9 [28.7, 29.3] | +0.7 % | 20.3 (20.2) | n/a (152.7) | n/a (187.2) |
| LibreSpeed CLI | 30/30 | payload | 283.7 [282.4, 284.2] | -1.1 % | 29.0 [29.0, 29.4] | +1.2 % | 20.2 (20.2) | n/a (171.5) | n/a (174.3) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.5 [29.1, 29.7] | +2.8 % | 21.0 (20.2) | n/a (156.2) | n/a (186.1) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [286.0, 287.8] | -0.3 % | 27.4 [27.1, 27.8] | -4.5 % | 20.1 (20.2) | n/a (155.3) | n/a (166.8) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 287.0 [286.0, 288.0] | +0.0 % | 29.5 [29.4, 29.8] | +2.8 % | 21.0 (20.2) | n/a (157.7) | n/a (185.8) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 27.4 [27.1, 27.8] | -4.5 % | 20.1 (20.2) | n/a (154.9) | n/a (169.7) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 29.3 [28.8, 29.9] | +1.9 % | 21.0 (20.2) | n/a (154.3) | n/a (187.1) |
| OpenSpeedTest, chrome | 30/30 | payload | 285.3 [284.8, 286.6] | -0.6 % | 29.1 [28.9, 29.3] | +1.4 % | 20.0 (20.2) | n/a (177.5) | n/a (197.8) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.1 [285.5, 286.6] | -0.3 % | 29.2 [28.9, 29.4] | +1.8 % | 20.0 (20.2) | n/a (178.8) | n/a (197.6) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.3 [19.0, 19.7] | n/a | 19.8 [19.2, 20.2] | n/a | 40.4 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.4 [18.9, 20.1] | n/a | 19.6 [18.7, 19.9] | n/a | 40.2 (40.2) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.4 [18.9, 19.7] | n/a | 19.2 [18.7, 19.8] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.9 [19.6, 20.5] | n/a | 20.0 [19.1, 20.6] | n/a | 41.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.7 [19.1, 20.1] | n/a | 19.7 [19.0, 20.5] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.7 [19.2, 20.2] | n/a | 19.8 [19.1, 20.3] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.8 [12.3, 13.3] | n/a | 13.1 [12.2, 13.2] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.9 [16.5, 17.1] | n/a | 9.6 [9.2, 9.9] | n/a | 40.4 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.0 [10.4, 11.5] | n/a | 10.9 [10.4, 12.0] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.0 [20.3, 22.2] | n/a | 9.4 [9.1, 9.6] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.8 [16.2, 17.8] | n/a | 9.5 [9.1, 10.0] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.1 [20.2, 21.8] | n/a | 9.4 [8.9, 10.0] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.9 [16.5, 17.1] | n/a | 9.6 [9.3, 10.0] | n/a | 40.1 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 21.1 [20.2, 21.8] | n/a | 9.6 [9.1, 9.8] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.3 [18.8, 19.8] | n/a | 20.6 [19.5, 21.6] | n/a | 40.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.5 [18.7, 20.3] | n/a | 20.0 [19.2, 21.0] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 86.8 [81.0, 94.2] | n/a | 91.0 [86.4, 98.0] | n/a | 40.3 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 85.3 [77.8, 91.5] | n/a | 83.0 [78.0, 88.8] | n/a | 40.2 (40.2) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.8 [13.3, 18.0] | n/a | 13.5 [12.0, 15.9] | n/a | 40.3 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 112.6 [74.5, 131.9] | n/a | 141.3 [113.8, 198.0] | n/a | 40.3 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.2 [76.8, 86.3] | n/a | 84.5 [78.7, 89.6] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 88.9 [81.1, 94.8] | n/a | 89.8 [84.6, 99.8] | n/a | 40.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.0 [13.1, 17.6] | n/a | 13.1 [11.8, 14.4] | n/a | 40.3 (40.2) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 106.0 [75.1, 136.2] | n/a | 27.8 [26.3, 30.2] | n/a | 40.3 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 83.8 [81.3, 88.3] | n/a | 89.4 [86.0, 97.2] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 86.3 [81.0, 90.7] | n/a | 86.9 [80.7, 93.6] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 98.0 [77.0, 138.7] | n/a | 519.9 [519.1, 551.7] | n/a | 40.5 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| iperf3 (reference) | 30/30 | payload | 49.0 [46.8, 53.9] | n/a | 49.6 [46.9, 52.2] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 89.7 [83.3, 108.8] | n/a | 36.0 [34.1, 40.0] | n/a | 40.4 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 57.7 [51.8, 61.1] | n/a | 43.5 [40.6, 49.1] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 140.5 [122.8, 151.5] | n/a | 38.5 [33.1, 42.5] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 94.0 [84.0, 103.8] | n/a | 48.6 [40.6, 66.6] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 128.5 [117.0, 152.0] | n/a | 37.0 [34.2, 40.4] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.3 [11.2, 14.7] | n/a | 11.7 [10.0, 12.8] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 97.0 [84.8, 106.0] | n/a | 44.9 [37.7, 52.3] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 144.5 [128.5, 163.8] | n/a | 37.3 [35.4, 42.9] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 76.4 [73.2, 80.0] | n/a | 88.1 [83.0, 95.2] | n/a | 40.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.3 [72.4, 84.3] | n/a | 88.3 [84.5, 95.6] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.9 [11.2, 13.7] | n/a | 13.1 [11.1, 14.4] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 279.8 [272.4, 282.6] | n/a | 270.7 [267.8, 275.4] | n/a | 160.3 (160.2) | 160.3 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 277.3 [275.0, 279.6] | n/a | 276.6 [272.6, 280.0] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 275.2 [272.2, 277.5] | n/a | 272.3 [269.7, 275.9] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 278.0 [271.0, 284.0] | n/a | 273.9 [271.7, 275.9] | n/a | 160.0 (160.2) | 161.0 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 270.6 [265.0, 273.9] | n/a | 254.2 [250.5, 258.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 273.0 [265.5, 275.2] | n/a | 253.6 [249.0, 256.2] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 200.3 [199.4, 213.1] | n/a | 222.0 [211.7, 250.9] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 272.0 [266.5, 273.8] | n/a | 230.0 [221.3, 239.3] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 226.8 [221.5, 232.8] | n/a | 118.3 [114.5, 120.4] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 273.0 [270.3, 274.8] | n/a | 226.5 [217.0, 232.8] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 269.0 [264.3, 271.0] | n/a | 229.5 [223.5, 239.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 274.0 [271.0, 277.0] | n/a | 223.0 [213.0, 230.5] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 268.5 [265.5, 272.0] | n/a | 224.0 [218.3, 232.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 275.0 [268.3, 278.0] | n/a | 225.5 [212.8, 232.5] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 273.0 [269.6, 276.0] | n/a | 273.4 [269.0, 277.2] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 271.9 [268.8, 274.3] | n/a | 268.4 [265.4, 274.1] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.3 [81.2, 81.3] | n/a | 20.3 (20.2) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.9, 80.9] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.9, 80.9] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.4 [80.3, 80.5] | n/a | 81.2 [81.1, 81.4] | n/a | 20.0 (20.2) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.2 [81.1, 81.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.4 [80.2, 80.4] | n/a | 81.2 [80.9, 81.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.2 [75.1, 75.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 70.8 [70.7, 71.0] | n/a | 20.4 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.7 [68.4, 68.8] | n/a | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.3] | n/a | 70.6 [70.4, 70.8] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.7 [77.6, 77.8] | n/a | 71.0 [70.8, 71.2] | n/a | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 70.7 [70.5, 71.0] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 71.0 [70.8, 71.3] | n/a | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.5 [70.3, 70.9] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.4 [80.1, 80.5] | n/a | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.2 [80.0, 80.5] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.5 [956.4, 956.7] | +0.0 % | 956.2 [955.6, 956.8] | -0.0 % | 20.5 (20.2) | 20.6 (n/a) | 20.5 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.3 [956.1, 956.5] | -0.0 % | 955.8 [955.0, 957.1] | -0.1 % | 21.0 (20.2) | 27.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.4 [956.1, 956.6] | -0.0 % | 956.5 [955.6, 957.1] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.3 [956.0, 956.4] | -0.0 % | 956.2 [955.4, 956.6] | -0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.4] | +0.0 % | 956.4 [956.3, 956.5] | -0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 953.5 [951.0, 954.0] | -0.3 % | 911.5 [896.8, 924.8] | -4.7 % | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 939.5 [930.3, 947.0] | -1.8 % | 877.5 [855.3, 897.5] | -8.3 % | 22.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.2 [954.4, 956.1] | -0.1 % | 927.4 [922.0, 932.8] | -3.0 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 955.0 [951.9, 957.1] | -0.1 % | 910.0 [902.6, 919.3] | -4.8 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 383.0 [382.8, 383.1] | +0.1 % | 20.2 (20.2) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.7 [382.6, 383.1] | +0.0 % | 20.2 (20.2) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.7 [382.6, 383.2] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.8 [382.6, 383.0] | +0.1 % | 20.0 (20.2) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 383.0 [382.8, 383.3] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.8 [382.4, 383.0] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.6] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 21290.5 [17056.4, 27499.3] | 9512.0 [7427.7, 13278.1] | 0.04 | 17 | 1.08 |
| Graphite Meter Terminal | 30/30 | 132600.0 [97462.5, 222275.0] | 214150.0 [197650.0, 256375.0] | 0.03 | 34 | 0.03 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 17815.0 [12985.0, 20497.5] | 19805.0 [17765.0, 24322.5] | 0.44 | 8 | 0.37 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 5935.0 [5832.5, 8352.5] | 8485.0 [7417.5, 9127.5] | 1.06 | 10 | 0.93 |
| Graphite Meter Terminal without loaded latency | 30/30 | 132200.0 [96452.5, 221575.0] | 214350.0 [187250.0, 268725.0] | 0.03 | 33 | 0.03 |
| Graphite Meter Browser, firefox | 30/30 | 7431.2 [6145.0, 9206.1] | 10897.6 [8215.3, 17451.2] | 0.03 | 14 | 1.78 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 21686.0 [17065.0, 27620.3] | 9836.4 [7860.2, 13578.2] | 0.04 | 16 | 0.98 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 7638.3 [6546.5, 9342.6] | 11201.3 [8441.4, 17388.4] | 0.03 | 13 | 1.58 |
| iperf3 (reference) | 30/30 | 39231.1 [22456.7, 55127.1] | 70945.7 [55007.9, 78981.7] | 0.13 | 109 | 0.17 |
| LibreSpeed, chrome | 30/30 | 12334.0 [10411.5, 15847.5] | 8535.0 [6251.3, 11826.0] | 0.40 | 80 | 1.42 |
| LibreSpeed CLI | 30/30 | 36528.2 [19757.6, 45952.6] | 21781.0 [14706.9, 25257.2] | 0.26 | 66 | 0.27 |
| LibreSpeed, firefox | 30/30 | 2322.0 [2030.0, 3284.0] | 6780.0 [5413.0, 7872.5] | 0.36 | 85 | 3.26 |
| LibreSpeed Go backend, chrome | 30/30 | 12388.0 [10404.5, 15485.3] | 8680.0 [6220.3, 11815.0] | 0.37 | 49 | 1.38 |
| LibreSpeed Go backend, firefox | 30/30 | 2361.0 [2020.3, 3140.0] | 6724.0 [5400.0, 7976.8] | 0.35 | 53 | 3.30 |
| LibreSpeed Rust backend, chrome | 30/30 | 12455.5 [10668.8, 15680.0] | 8388.5 [6219.0, 12124.8] | 0.32 | 23 | 1.42 |
| LibreSpeed Rust backend, firefox | 30/30 | 2649.5 [2027.8, 3080.8] | 6670.0 [5308.0, 7881.5] | 0.31 | 27 | 3.36 |
| OpenSpeedTest, chrome | 30/30 | 11328.3 [9257.8, 13758.0] | 8651.0 [6498.6, 12733.8] | 0.30 | 29 | 1.43 |
| OpenSpeedTest, firefox | 30/30 | 4154.1 [2734.1, 5562.3] | 7099.9 [6282.3, 8985.8] | 0.30 | 30 | 2.91 |
