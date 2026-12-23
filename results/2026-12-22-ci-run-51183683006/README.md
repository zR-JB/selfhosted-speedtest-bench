# GitHub runner benchmark, 22.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at e9b6f38e62e5db2d45075c0d85625d82ae6a84f6](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/e9b6f38e62e5db2d45075c0d85625d82ae6a84f6) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51183683006)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-20-ci-run-50665677577)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 51183683006 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 51183683006 /path/to/artifacts --rerender` while they remain available.

## Charts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-speed-chrome-dark.png">
  <img src="./chart-speed-chrome-light.png" alt="How fast a connection can each test measure in Chrome? Download / Upload, Gbit/s: Graphite Meter 18.7 / 7.7; LibreSpeed (Go) 12.0 / 7.5; LibreSpeed (PHP) 11.9 / 7.6; LibreSpeed (Rust) 12.1 / 7.5; OpenSpeedTest 10.5 / 8.0." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-speed-firefox-dark.png">
  <img src="./chart-speed-firefox-light.png" alt="How fast a connection can each test measure in Firefox? Download, not ranked / Upload, Gbit/s: Graphite Meter 6.1 / 9.2; LibreSpeed (Go) 2.3 / 6.2; LibreSpeed (PHP) 2.2 / 6.1; LibreSpeed (Rust) 2.2 / 6.1; OpenSpeedTest 3.5 / 7.0." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-speed-command-line-dark.png">
  <img src="./chart-speed-command-line-light.png" alt="How fast are the command-line clients? Download / Upload, Gbit/s: Graphite Meter 122 / 202; LibreSpeed 29 / 18; iperf3 (reference) 34 / 66." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-speed-10-gigabit-dark.png">
  <img src="./chart-speed-10-gigabit-light.png" alt="How much of a 10 Gbit/s line do they reach in Chrome? Download / Upload, Gbit/s: Graphite Meter 9.6 / 7.4; LibreSpeed (Go) 9.3 / 7.7; LibreSpeed (PHP) 9.4 / 7.7; LibreSpeed (Rust) 9.4 / 7.7; OpenSpeedTest 9.2 / 7.9; iperf3 (reference) 9.6 / 9.6." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-accuracy-dark.png">
  <img src="./chart-accuracy-light.png" alt="How far is the upload result from the real speed? In Chrome / In Firefox, %: Graphite Meter +0.1 % / 0.0 %; LibreSpeed (Go) -0.7 % / -3.9 %; LibreSpeed (PHP) -1.3 % / -4.0 %; LibreSpeed (Rust) -0.6 % / -4.0 %; OpenSpeedTest -0.3 % / -1.1 %." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-loss-light-dark.png">
  <img src="./chart-loss-light-light.png" alt="What do they report when 0.1 % of packets get lost? Download / Upload, Mbit/s: Graphite Meter 84 / 89; LibreSpeed (Go) 95 / 59; LibreSpeed (PHP) 96 / 36; LibreSpeed (Rust) 102 / 56; OpenSpeedTest 75 / 89; iperf3 (reference) 51 / 49." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-loss-heavy-dark.png">
  <img src="./chart-loss-heavy-light.png" alt="What do they report when 1 % of packets get lost? Download / Upload, Mbit/s: Graphite Meter 20.0 / 19.8; LibreSpeed (Go) 16.9 / 9.7; LibreSpeed (PHP) 16.8 / 9.7; LibreSpeed (Rust) 17.4 / 9.6; OpenSpeedTest 19.6 / 19.9; iperf3 (reference) 12.8 / 12.8." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-server-cpu-dark.png">
  <img src="./chart-server-cpu-light.png" alt="How much work does the server have to do? Download / Upload, s/GB: Graphite Meter 0.06 / 0.06; LibreSpeed (Go) 0.24 / 3.62; LibreSpeed (PHP) 0.27 / 3.60; LibreSpeed (Rust) 0.19 / 2.64; OpenSpeedTest 0.10 / 2.89; iperf3 (reference) 0.19 / 2.82." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-server-cpu-nginx-dark.png">
  <img src="./chart-server-cpu-nginx-light.png" alt="How much work is it behind an nginx reverse proxy? Download / Upload, s/GB: Graphite Meter 1.19 / 4.91; LibreSpeed (PHP) 2.17 / 3.93; OpenSpeedTest 1.57 / 3.90." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-server-memory-dark.png">
  <img src="./chart-server-memory-light.png" alt="How much memory does the server need? 100 Mbit/s line / 1 Gbit/s line, MB: Graphite Meter 8.2 / 15.2; LibreSpeed (Go) 33.7 / 48.0; LibreSpeed (PHP) 64.2 / 78.6; LibreSpeed (Rust) 8.1 / 22.4; OpenSpeedTest 11.5 / 29.2; iperf3 (reference) 5.6 / 19.2." width="700">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./chart-browser-cpu-dark.png">
  <img src="./chart-browser-cpu-light.png" alt="How hard does each test make Chrome work? 100 Mbit/s line / No speed limit, s/GB: Graphite Meter 60.5 / 1.27; LibreSpeed (Go) 36.2 / 1.54; LibreSpeed (PHP) 37.3 / 1.55; LibreSpeed (Rust) 37.8 / 1.55; OpenSpeedTest 43.3 / 1.59." width="700">
</picture>

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter | 0.15.0 |
| Graphite Meter without loaded latency | 0.15.0 |
| LibreSpeed (Go) | 1.1.6 |
| LibreSpeed (PHP) | 6.3.3 |
| LibreSpeed (Rust) | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.15.0 |
| Graphite Meter Terminal without loaded latency | 0.15.0 |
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
| Graphite Meter · Chrome | **956.4** / **957.3** | **9.57** / 8.13 | 20.0 / 19.8 |
| Graphite Meter without loaded latency · Chrome | **956.4** / 956.8 | 9.56 / **9.05** | 19.6 / 19.8 |
| LibreSpeed (Go) · Chrome | 954.5 / 950.0 | 9.54 / 8.47 | 16.9 / 9.7 |
| LibreSpeed (PHP) · Chrome | 955.0 / 944.0 | 9.53 / 8.47 | 16.8 / 9.7 |
| LibreSpeed (Rust) · Chrome | 954.5 / 951.0 | 9.53 / 8.42 | 17.4 / 9.6 |
| OpenSpeedTest · Chrome | 955.2 / 953.8 | 9.55 / 8.45 | 19.6 / 19.9 |
| Graphite Meter Terminal | 956.3 / **956.7** | **9.56** / **9.56** | 19.5 / 19.5 |
| Graphite Meter Terminal without loaded latency | **956.4** / **956.7** | **9.56** / **9.56** | 19.4 / 19.5 |
| LibreSpeed CLI | 940.5 / 873.6 | 9.36 / 8.12 | 10.9 / 11.3 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 12.8 / 12.8 |

### Lines that lose packets

**These results are not a ranking.** A lost packet makes the sender slow down, so on these lines a transfer starts fast and gets slower for about four
seconds. Each test runs for its own length, opens its connections at its own times and leaves out its own part of the start. The
speed it reports therefore depends on that timing, not only on the server. This run did not record what crossed the line in each second, so no
test is marked as best, for downloads or for uploads. Later runs record it and compare the same seconds of every transfer. Tests that open more
connections usually get more through on such a line, whatever the server.

"Whole transfer" is the average speed on the line from start to end, measured by the bench without packet headers. A tool that
leaves out the fast start reports less than that.

**0.1 % of packets lost, 1 Gbit/s line, Chrome**

| Download / upload, Mbit/s | Reported by the tool | Whole transfer | Length (s) | Reported against whole transfer (%) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter | 84 / 89 | 109 / 106 | 11.3 / 13.1 | -21 / -11 |
| LibreSpeed (Go) | 95 / 59 | 118 / 78 | 6.9 / 9.9 | -20 / -26 |
| LibreSpeed (PHP) | 96 / 36 | 125 / 54 | 6.9 / 11.2 | -19 / -31 |
| LibreSpeed (Rust) | 102 / 56 | 126 / 73 | 6.9 / 10.2 | -22 / -23 |
| OpenSpeedTest | 75 / 89 | 108 / 106 | 14.7 / 12.8 | -27 / -16 |
| iperf3 (reference) | 51 / 49 | 77 / 73 | 12.3 / 12.2 | -34 / -32 |

**1 % of packets lost, 100 Mbit/s line, Chrome**

| Download / upload, Mbit/s | Reported by the tool | Whole transfer | Length (s) | Reported against whole transfer (%) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter | 20.0 / 19.8 | 23.2 / 20.4 | 11.3 / 12.8 | -13 / -3 |
| LibreSpeed (Go) | 16.9 / 9.7 | 17.9 / 10.7 | 11.3 / 15.8 | -7 / -8 |
| LibreSpeed (PHP) | 16.8 / 9.7 | 17.9 / 10.6 | 11.3 / 15.8 | -8 / -7 |
| LibreSpeed (Rust) | 17.4 / 9.6 | 18.5 / 10.4 | 11.1 / 15.8 | -6 / -8 |
| OpenSpeedTest | 19.6 / 19.9 | 20.9 / 20.6 | 14.7 / 12.4 | -7 / -2 |
| iperf3 (reference) | 12.8 / 12.8 | 14.9 / 15.0 | 12.3 / 12.2 | -14 / -14 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter’s same-pass upload difference from OpenSpeedTest in Chrome was **-0.67 Gbit/s** (middle 50% -0.77 to -0.15). Graphite Meter reported more on **3/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 8.13 [7.12, 9.35] (n=15) | -15.0 [-25.5, -2.3] (n=15) |
| Graphite Meter without loaded latency · Chrome | 9.05 [8.16, 9.56] (n=15) | -5.3 [-14.7, 0.0] (n=15) |
| LibreSpeed (Go) · Chrome | 8.47 [7.57, 9.48] (n=15) | -11.4 [-20.8, -0.9] (n=15) |
| LibreSpeed (PHP) · Chrome | 8.47 [7.52, 9.44] (n=15) | -11.4 [-21.3, -1.3] (n=15) |
| LibreSpeed (Rust) · Chrome | 8.42 [7.52, 9.43] (n=15) | -12.0 [-21.3, -1.4] (n=15) |
| OpenSpeedTest · Chrome | 8.45 [7.86, 9.50] (n=15) | -11.7 [-17.8, -0.7] (n=15) |
| Graphite Meter · Firefox | 8.96 [7.56, 9.55] (n=15) | -6.4 [-20.9, -0.2] (n=15) |
| Graphite Meter without loaded latency · Firefox | 9.44 [8.25, 9.56] (n=15) | -1.4 [-13.8, 0.0] (n=15) |
| LibreSpeed (Go) · Firefox | 6.50 [6.17, 7.27] (n=15) | -32.0 [-35.5, -24.0] (n=15) |
| LibreSpeed (PHP) · Firefox | 6.42 [6.18, 7.31] (n=15) | -32.9 [-35.4, -23.5] (n=15) |
| LibreSpeed (Rust) · Firefox | 6.41 [6.13, 7.17] (n=15) | -32.9 [-35.9, -25.1] (n=15) |
| OpenSpeedTest · Firefox | 7.12 [6.89, 7.85] (n=15) | -25.5 [-28.0, -17.9] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.12 [8.04, 8.37] (n=15) | -15.1 [-15.9, -12.5] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.6 minutes apart (maximum 9.9).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | **0.0** [0.0, 0.0] (n=15) | +0.1 [+0.1, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| LibreSpeed (Go) · Chrome | -0.2 [-0.3, -0.1] (n=15) | -0.7 [-0.9, -0.2] (n=15) |
| LibreSpeed (PHP) · Chrome | -0.1 [-0.2, 0.0] (n=15) | -1.3 [-1.6, -1.0] (n=15) |
| LibreSpeed (Rust) · Chrome | -0.2 [-0.4, -0.2] (n=15) | -0.6 [-1.0, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, 0.0] (n=15) | -0.3 [-0.4, -0.1] (n=15) |
| Graphite Meter · Firefox | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| LibreSpeed (Go) · Firefox | -2.0 [-3.1, -1.7] (n=15) | -3.9 [-4.6, -3.1] (n=15) |
| LibreSpeed (PHP) · Firefox | -1.3 [-2.9, -0.7] (n=15) | -4.0 [-4.5, -3.8] (n=15) |
| LibreSpeed (Rust) · Firefox | -1.3 [-3.7, -0.8] (n=15) | -4.0 [-4.8, -3.8] (n=15) |
| OpenSpeedTest · Firefox | -0.2 [-0.3, -0.1] (n=15) | -1.1 [-2.0, -0.4] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.7 [-1.9, -1.3] (n=15) | -8.7 [-8.8, -8.5] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Downloads in Firefox can start fast and get slower after a few seconds, and each test counts different seconds. This run did not record what crossed the line in each second, so it does not rank them.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 18.6 / 7.7 | 28.4 / 13.6 | 1.28 |
| Graphite Meter without loaded latency · Chrome | **19.9** / **8.5** | 29.4 / 14.3 | 1.08 |
| LibreSpeed (Go) · Chrome | 11.7 / 7.8 | 17.3 / 12.5 | 1.50 |
| LibreSpeed (PHP) · Chrome | 11.6 / 7.9 | 17.2 / 12.5 | 1.52 |
| LibreSpeed (Rust) · Chrome | 11.5 / 7.8 | 17.5 / 12.5 | 1.54 |
| OpenSpeedTest · Chrome | 10.6 / 8.1 | 14.9 / 13.2 | 1.55 |
| Graphite Meter · Firefox | 5.9 / 9.5 | 8.7 / 17.8 | 2.27 |
| Graphite Meter without loaded latency · Firefox | 6.5 / **9.9** | 9.1 / 18.0 | 1.85 |
| LibreSpeed (Go) · Firefox | 2.3 / 6.0 | 3.4 / 8.7 | 3.58 |
| LibreSpeed (PHP) · Firefox | 2.3 / 6.1 | 3.6 / 8.3 | 3.60 |
| LibreSpeed (Rust) · Firefox | 2.3 / 6.3 | 3.4 / 8.6 | 3.55 |
| OpenSpeedTest · Firefox | 3.7 / 6.9 | 5.9 / 9.8 | 3.12 |
| Graphite Meter Terminal | 121.2 / 194.8 | 232.7 / 361.8 | 0.03 |
| Graphite Meter Terminal without loaded latency | **123.2** / **211.2** | 230.8 / 285.1 | 0.03 |
| LibreSpeed CLI | 34.3 / 20.5 | 47.6 / 26.4 | 0.29 |
| iperf3 (reference) | 36.3 / 69.5 | 64.5 / 94.9 | 0.18 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 3/3 on AWS-kernel VMs, 12/12 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 1 | 145.1 | 135.3 | 11.9 | 46.7 | 1/1 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 2 | 184.3 | 165.0 | 20.8 | 70.0 | 2/2 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 5 | 181.4 | 158.1 | 14.8 | 60.1 | 5/5 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 3 | 203.6 | 223.3 | 20.5 | 75.1 | 3/3 |
| Intel(R) Xeon(R) 6973P-C (7.0.0-1020-azure) | 1 | 340.5 | 244.0 | 23.8 | 94.5 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 3 | 337.3 | 233.3 | 26.1 | 85.0 | 3/3 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 956.4 / 957.3 | 0.067 | 0.068 | 15.2 |
| Graphite Meter without loaded latency · Chrome | 956.4 / 956.8 | **0.065** | **0.064** | **14.9** |
| LibreSpeed (Go) · Chrome | 954.5 / 950.0 | 0.249 | 4.091 | 48.0 |
| LibreSpeed (PHP) · Chrome | 955.0 / 944.0 | 0.278 | 3.992 | 78.6 |
| LibreSpeed (Rust) · Chrome | 954.5 / 951.0 | 0.190 | 2.777 | 22.4 |
| OpenSpeedTest · Chrome | 955.2 / 953.8 | 0.115 | 3.521 | 29.2 |
| Graphite Meter Terminal | 956.3 / 956.7 | 0.058 | 0.054 | **14.8** |
| Graphite Meter Terminal without loaded latency | 956.4 / 956.7 | **0.055** | **0.053** | 15.0 |
| LibreSpeed CLI | 940.5 / 873.6 | 0.238 | 3.635 | 67.0 |
| iperf3 (reference) | 956.4 / 956.4 | 0.185 | 3.467 | 19.2 |
| Graphite Meter · Firefox | 956.3 / 956.5 | 0.067 | 0.069 | 15.0 |
| Graphite Meter without loaded latency · Firefox | 956.3 / 956.6 | **0.065** | **0.065** | **14.9** |
| LibreSpeed (Go) · Firefox | 937.0 / 919.5 | 0.241 | 3.806 | 51.4 |
| LibreSpeed (PHP) · Firefox | 944.0 / 918.5 | 0.297 | 3.744 | 84.1 |
| LibreSpeed (Rust) · Firefox | 943.5 / 918.5 | 0.190 | 3.129 | 25.9 |
| OpenSpeedTest · Firefox | 954.5 / 945.8 | 0.117 | 3.498 | 29.3 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 6.5 / 6.5 | 0.05 | 0.05 | 0.12 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.5 | 0.05 | 0.05 | 0.11 |
| LibreSpeed (Go) · Chrome | 7.0 / 8.5 | 0.22 | 4.16 | 4.39 |
| LibreSpeed (PHP) · Chrome | 7.0 / 8.4 | 0.24 | 4.07 | 4.34 |
| LibreSpeed (Rust) · Chrome | 7.0 / 8.6 | 0.16 | 2.78 | 2.96 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.21 | 5.42 | 5.69 |
| Graphite Meter Terminal | 11.4 / 11.5 | 0.08 | 0.08 | 0.17 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.4 | 0.08 | 0.08 | 0.15 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.47 | 6.57 | 7.03 |
| iperf3 (reference) | 12.1 / 12.1 | 0.28 | 5.23 | 5.76 |
| Graphite Meter · Firefox | 6.5 / 6.5 | 0.05 | 0.05 | 0.12 |
| Graphite Meter without loaded latency · Firefox | 6.5 / 6.5 | 0.05 | 0.05 | 0.11 |
| LibreSpeed (Go) · Firefox | 6.8 / 8.2 | 0.20 | 3.47 | 3.69 |
| LibreSpeed (PHP) · Firefox | 6.8 / 8.1 | 0.24 | 3.48 | 3.75 |
| LibreSpeed (Rust) · Firefox | 6.8 / 8.2 | 0.16 | 2.62 | 2.79 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.22 | 5.01 | 5.30 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | +0.1 [-0.1, +0.3] (n=15) | -0.4 [-0.9, -0.1] (n=15) | -0.003 [-0.007, -0.001] (n=15) | -0.001 [-0.008, -0.001] (n=15) | -0.01 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Firefox | 0.0 [-0.1, +0.3] (n=15) | 0.0 [-0.6, +0.6] (n=15) | -0.002 [-0.003, 0.000] (n=15) | -0.005 [-0.007, +0.002] (n=15) | -0.01 [-0.02, -0.01] (n=15) |
| 1 Gbit/s | Terminal | 0.0 [-0.1, +0.2] (n=15) | 0.0 [-0.2, 0.0] (n=15) | -0.002 [-0.005, -0.001] (n=15) | -0.003 [-0.005, 0.000] (n=15) | -0.02 [-0.03, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [-0.001, +0.001] (n=15) | -0.001 [-0.003, +0.003] (n=15) | -0.07 [-0.09, -0.01] (n=15) |
| Unshaped | Terminal | -1,300.0 [-2,115.0, +952.5] (n=15) | -9,800.0 [-56,875.0, +15,282.5] (n=15) | +0.001 [0.000, +0.001] (n=15) | 0.000 [0.000, +0.001] (n=15) | -0.10 [-0.31, +0.01] (n=15) |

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
| Graphite Meter · Chrome | 957.3 | 1,000.3 | 953.9 [951.7, 957.7] (n=15) | 27/30 |
| Graphite Meter without loaded latency · Chrome | 956.8 | 995.6 | 956.1 [952.8, 957.8] (n=15) | 21/30 |
| LibreSpeed (Go) · Chrome | 950.0 | 992.4 | 955.9 [939.9, 963.9] (n=15) | 8/30 |
| LibreSpeed (PHP) · Chrome | 944.0 | 985.9 | 956.1 [935.4, 960.1] (n=15) | 1/30 |
| LibreSpeed (Rust) · Chrome | 951.0 | 993.8 | 927.2 [922.9, 936.4] (n=15) | 11/30 |
| OpenSpeedTest · Chrome | 953.8 | 1,000.0 | 974.5 [968.8, 976.3] (n=15) | 8/30 |
| Graphite Meter · Firefox | 956.5 | 997.8 | 948.0 [944.5, 954.8] (n=15) | 19/30 |
| Graphite Meter without loaded latency · Firefox | 956.6 | 996.6 | 949.9 [946.9, 954.4] (n=15) | 21/30 |
| LibreSpeed (Go) · Firefox | 919.5 | 969.4 | 889.1 [850.6, 893.9] (n=15) | 0/30 |
| LibreSpeed (PHP) · Firefox | 918.5 | 967.7 | 893.3 [834.8, 906.1] (n=15) | 0/30 |
| LibreSpeed (Rust) · Firefox | 918.5 | 963.1 | 840.2 [786.1, 893.1] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 945.8 | 999.1 | 946.0 [901.2, 967.3] (n=15) | 1/30 |
| Graphite Meter Terminal | 956.7 | 998.4 | 973.9 [973.1, 975.9] (n=15) | 28/30 |
| Graphite Meter Terminal without loaded latency | 956.7 | 1,000.6 | 981.0 [978.7, 982.0] (n=15) | 27/30 |
| LibreSpeed CLI | 873.6 | 1,000.3 | 942.0 [924.6, 943.9] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 998.9 | 981.8 [978.7, 984.3] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 28.7 | 31.0 | 29.6 [29.5, 29.6] (n=15) | 20/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 31.2 | 29.6 [29.6, 29.6] (n=15) | 15/30 |
| LibreSpeed (Go) · Chrome | 27.6 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 1/30 |
| LibreSpeed (PHP) · Chrome | 29.0 | 31.1 | 29.8 [29.7, 29.8] (n=15) | 28/30 |
| LibreSpeed (Rust) · Chrome | 27.4 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 0/30 |
| OpenSpeedTest · Chrome | 29.0 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 25/30 |
| Graphite Meter · Firefox | 28.7 | 31.0 | 29.5 [29.5, 29.6] (n=15) | 22/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 31.1 | 29.6 [29.5, 29.6] (n=15) | 18/30 |
| LibreSpeed (Go) · Firefox | 29.6 | 31.0 | 29.7 [29.6, 29.7] (n=15) | 30/30 |
| LibreSpeed (PHP) · Firefox | 29.8 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 29/30 |
| LibreSpeed (Rust) · Firefox | 29.0 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 23/30 |
| OpenSpeedTest · Firefox | 29.3 | 31.1 | 29.7 [29.6, 29.8] (n=15) | 27/30 |
| Graphite Meter Terminal | 28.6 | 31.0 | 29.7 [29.6, 29.7] (n=15) | 14/30 |
| Graphite Meter Terminal without loaded latency | 28.6 | 31.0 | 29.7 [29.6, 29.7] (n=15) | 13/30 |
| LibreSpeed CLI | 29.0 | 31.2 | 29.7 [29.7, 29.7] (n=15) | 28/30 |
| iperf3 (reference) | 28.6 | 31.1 | 29.8 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.0 [-0.1, 0.0] (n=15) | +0.1 [+0.1, +0.2] (n=15) | 0.0 [0.0, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed (Go) · Chrome | -0.1 [-0.1, 0.0] (n=15) | 0.0 [-0.1, 0.0] (n=15) | -0.2 [-0.2, -0.2] (n=15) |
| LibreSpeed (PHP) · Chrome | +0.1 [0.0, +0.2] (n=15) | +0.1 [+0.1, +0.2] (n=15) | +0.3 [-0.1, +0.3] (n=15) |
| LibreSpeed (Rust) · Chrome | -0.1 [-0.1, 0.0] (n=15) | -0.1 [-0.1, 0.0] (n=15) | -0.2 [-0.2, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.2, +0.4] (n=15) | -0.2 [-0.2, +0.1] (n=15) | +0.5 [+0.3, +0.8] (n=15) |
| Graphite Meter · Firefox | -0.2 [-0.2, -0.2] (n=15) | +0.3 [+0.2, +0.8] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed (Go) · Firefox | +0.8 [+0.8, +0.9] (n=15) | +0.9 [+0.8, +1.3] (n=15) | +1.3 [+0.8, +1.6] (n=15) |
| LibreSpeed (PHP) · Firefox | +1.1 [+0.8, +1.4] (n=15) | +0.9 [+0.8, +1.3] (n=15) | +1.3 [+1.2, +1.8] (n=15) |
| LibreSpeed (Rust) · Firefox | +0.9 [+0.7, +1.3] (n=15) | +0.8 [+0.8, +1.0] (n=15) | +0.8 [+0.8, +1.3] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.2, +0.3] (n=15) | +0.8 [+0.5, +0.8] (n=15) | +0.8 [+0.6, +0.8] (n=15) |
| Graphite Meter Terminal | 0.0 [-0.1, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, -0.2] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | 0.0 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | 89.8 / 86.2 | 194.4 / 189.6 |
| Graphite Meter without loaded latency · Chrome | — / 86.1 | — / 189.6 |
| Graphite Meter · Firefox | 95.5 / 86.2 | 194.8 / 189.2 |
| Graphite Meter without loaded latency · Firefox | — / 86.5 | — / 189.9 |
| Graphite Meter Terminal | 97.2 / 93.9 | 200.5 / 196.2 |
| Graphite Meter Terminal without loaded latency | — / 94.1 | — / 197.0 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter · Chrome | +3.5 [+3.1, +4.2] (n=15) | +4.4 [+3.7, +6.4] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter · Firefox | +9.6 [+7.1, +13.9] (n=15) | +5.0 [+4.0, +6.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +2.9 [+1.9, +4.4] (n=15) | +3.5 [+2.3, +4.8] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |
### Figures by runner CPU

GitHub hands out runners with different CPUs at random, and the fastest model moves roughly two to four times as
much data through a browser as the slowest. Figures that depend on the CPU are therefore given for the same machine mix in every
run: the median for each of the five common CPU models, then their geometric mean, each model counting equally. Every tool runs
on every machine and gets the same treatment.

The number of machines is in brackets. 5 × EPYC 9V74, 3 × Xeon 6975P-C, 3 × Xeon 8573C, 2 × EPYC 9V45, 1 × EPYC 7763, 1 × another model.

**Download without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 27.6 | 18.6 | 23.6 | 16.8 | 11.3 | **18.7** |
| LibreSpeed (Go) · Chrome | 16.5 | 11.7 | 13.7 | 10.6 | 9.0 | **12.0** |
| LibreSpeed (PHP) · Chrome | 16.2 | 11.6 | 13.4 | 10.6 | 9.0 | **11.9** |
| LibreSpeed (Rust) · Chrome | 16.6 | 11.5 | 13.7 | 10.8 | 9.2 | **12.1** |
| OpenSpeedTest · Chrome | 14.4 | 10.6 | 11.6 | 9.7 | 7.4 | **10.5** |
| Graphite Meter · Firefox | 8.6 | 5.9 | 7.3 | 5.6 | 4.1 | **6.1** |
| LibreSpeed (Go) · Firefox | 3.3 | 2.3 | 2.5 | 2.0 | 1.6 | **2.3** |
| LibreSpeed (PHP) · Firefox | 3.4 | 2.3 | 2.4 | 2.0 | 1.4 | **2.2** |
| LibreSpeed (Rust) · Firefox | 3.1 | 2.3 | 2.6 | 2.0 | 1.5 | **2.2** |
| OpenSpeedTest · Firefox | 5.7 | 3.7 | 3.9 | 2.8 | 2.1 | **3.5** |
| Graphite Meter Terminal | 225.2 | 148.0 | 120.1 | 97.8 | 70.0 | **122.3** |
| LibreSpeed CLI | 46.9 | 34.3 | 43.6 | 19.3 | 14.5 | **28.7** |
| iperf3 (reference) | 61.0 | 36.3 | 40.8 | 22.5 | 23.3 | **34.3** |

**Upload without a speed limit (Gbit/s)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 13.1 | 7.7 | 9.1 | 7.1 | 4.3 | **7.7** |
| LibreSpeed (Go) · Chrome | 12.2 | 7.8 | 9.2 | 6.4 | 4.3 | **7.5** |
| LibreSpeed (PHP) · Chrome | 12.4 | 7.9 | 9.5 | 6.3 | 4.4 | **7.6** |
| LibreSpeed (Rust) · Chrome | 12.4 | 7.8 | 9.6 | 6.2 | 4.2 | **7.5** |
| OpenSpeedTest · Chrome | 13.1 | 8.1 | 10.1 | 6.6 | 4.6 | **8.0** |
| Graphite Meter · Firefox | 17.4 | 9.5 | 9.6 | 7.7 | 5.4 | **9.2** |
| LibreSpeed (Go) · Firefox | 8.5 | 6.0 | 7.2 | 5.5 | 4.4 | **6.2** |
| LibreSpeed (PHP) · Firefox | 8.1 | 6.1 | 6.9 | 5.6 | 4.4 | **6.1** |
| LibreSpeed (Rust) · Firefox | 8.2 | 6.3 | 7.2 | 5.4 | 4.3 | **6.1** |
| OpenSpeedTest · Firefox | 9.2 | 6.9 | 8.3 | 6.4 | 5.1 | **7.0** |
| Graphite Meter Terminal | 337.3 | 203.6 | 184.3 | 181.4 | 145.1 | **201.6** |
| LibreSpeed CLI | 26.1 | 20.5 | 20.8 | 14.8 | 11.9 | **18.1** |
| iperf3 (reference) | 85.0 | 75.1 | 70.0 | 60.1 | 46.7 | **66.0** |

**Download on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.56 | 9.57 | 9.57 | 9.57 | 9.57 | **9.57** |
| LibreSpeed (Go) · Chrome | 9.56 | 9.54 | 9.42 | 9.53 | 8.71 | **9.35** |
| LibreSpeed (PHP) · Chrome | 9.56 | 9.55 | 9.50 | 9.53 | 8.76 | **9.37** |
| LibreSpeed (Rust) · Chrome | 9.57 | 9.53 | 9.51 | 9.53 | 8.73 | **9.37** |
| OpenSpeedTest · Chrome | 9.57 | 9.55 | 9.57 | 9.52 | 7.75 | **9.16** |
| Graphite Meter · Firefox | 7.94 | 5.95 | 7.02 | 5.61 | 4.12 | **5.98** |
| LibreSpeed (Go) · Firefox | 3.38 | 2.44 | 2.56 | 2.06 | 1.66 | **2.35** |
| LibreSpeed (PHP) · Firefox | 3.15 | 2.53 | 2.69 | 2.15 | 1.46 | **2.32** |
| LibreSpeed (Rust) · Firefox | 3.34 | 2.50 | 2.59 | 2.10 | 1.67 | **2.37** |
| OpenSpeedTest · Firefox | 5.71 | 3.88 | 3.94 | 2.78 | 2.20 | **3.51** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 9.36 | 9.35 | 9.36 | 9.36 | 9.35 | **9.36** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Upload on a 10 Gbit/s line (Gbit/s)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 9.56 | 8.13 | 9.08 | 7.13 | 4.29 | **7.36** |
| LibreSpeed (Go) · Chrome | 9.55 | 8.47 | 9.41 | 7.63 | 4.70 | **7.71** |
| LibreSpeed (PHP) · Chrome | 9.54 | 8.47 | 9.41 | 7.56 | 4.76 | **7.72** |
| LibreSpeed (Rust) · Chrome | 9.54 | 8.42 | 9.43 | 7.55 | 4.78 | **7.71** |
| OpenSpeedTest · Chrome | 9.51 | 8.45 | 9.48 | 7.91 | 5.22 | **7.94** |
| Graphite Meter · Firefox | 9.56 | 8.96 | 9.26 | 7.53 | 5.15 | **7.90** |
| LibreSpeed (Go) · Firefox | 7.63 | 6.50 | 7.23 | 6.18 | 4.88 | **6.41** |
| LibreSpeed (PHP) · Firefox | 7.45 | 6.42 | 7.13 | 6.18 | 4.90 | **6.35** |
| LibreSpeed (Rust) · Firefox | 7.88 | 6.41 | 7.12 | 6.20 | 4.95 | **6.44** |
| OpenSpeedTest · Firefox | 8.51 | 6.86 | 8.07 | 6.96 | 5.54 | **7.11** |
| Graphite Meter Terminal | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |
| LibreSpeed CLI | 8.43 | 8.12 | 8.33 | 8.01 | 7.53 | **8.08** |
| iperf3 (reference) | 9.56 | 9.56 | 9.56 | 9.56 | 9.56 | **9.56** |

**Server CPU, download on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.038 | 0.048 | 0.081 | 0.076 | 0.088 | **0.063** |
| LibreSpeed (Go) · Chrome | 0.202 | 0.256 | 0.253 | 0.241 | 0.252 | **0.240** |
| LibreSpeed (PHP) · Chrome | 0.235 | 0.299 | 0.278 | 0.279 | 0.277 | **0.273** |
| LibreSpeed (Rust) · Chrome | 0.168 | 0.211 | 0.184 | 0.182 | 0.210 | **0.190** |
| OpenSpeedTest · Chrome | 0.055 | 0.087 | 0.128 | 0.121 | 0.147 | **0.102** |
| Graphite Meter · Firefox | 0.044 | 0.046 | 0.078 | 0.076 | 0.088 | **0.064** |
| LibreSpeed (Go) · Firefox | 0.197 | 0.254 | 0.232 | 0.241 | 0.252 | **0.234** |
| LibreSpeed (PHP) · Firefox | 0.263 | 0.325 | 0.292 | 0.295 | 0.297 | **0.294** |
| LibreSpeed (Rust) · Firefox | 0.159 | 0.225 | 0.177 | 0.190 | 0.214 | **0.192** |
| OpenSpeedTest · Firefox | 0.058 | 0.082 | 0.140 | 0.123 | 0.152 | **0.104** |
| Graphite Meter Terminal | 0.023 | 0.044 | 0.066 | 0.067 | 0.083 | **0.052** |
| LibreSpeed CLI | 0.181 | 0.243 | 0.232 | 0.241 | 0.246 | **0.227** |
| iperf3 (reference) | 0.137 | 0.214 | 0.142 | 0.185 | 0.346 | **0.193** |

**Server CPU, upload on a 1 Gbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.033 | 0.042 | 0.081 | 0.079 | 0.092 | **0.061** |
| LibreSpeed (Go) · Chrome | 2.271 | 3.364 | 4.207 | 4.714 | 4.091 | **3.618** |
| LibreSpeed (PHP) · Chrome | 2.038 | 3.549 | 4.303 | 4.843 | 3.992 | **3.597** |
| LibreSpeed (Rust) · Chrome | 1.555 | 2.281 | 3.001 | 3.549 | 3.408 | **2.642** |
| OpenSpeedTest · Chrome | 1.505 | 2.563 | 3.664 | 4.028 | 3.521 | **2.887** |
| Graphite Meter · Firefox | 0.038 | 0.045 | 0.082 | 0.086 | 0.095 | **0.065** |
| LibreSpeed (Go) · Firefox | 2.380 | 3.175 | 4.282 | 4.576 | 3.806 | **3.549** |
| LibreSpeed (PHP) · Firefox | 2.073 | 3.384 | 4.267 | 4.675 | 3.744 | **3.498** |
| LibreSpeed (Rust) · Firefox | 1.556 | 2.262 | 3.133 | 3.525 | 3.218 | **2.627** |
| OpenSpeedTest · Firefox | 1.554 | 2.491 | 3.591 | 3.984 | 3.550 | **2.875** |
| Graphite Meter Terminal | 0.023 | 0.040 | 0.064 | 0.062 | 0.077 | **0.049** |
| LibreSpeed CLI | 1.966 | 2.448 | 3.691 | 4.013 | 3.778 | **3.062** |
| iperf3 (reference) | 1.488 | 2.206 | 3.793 | 4.111 | 3.467 | **2.817** |

**Client CPU on a 100 Mbit/s line (s/GB)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 48.11 | 59.25 | 58.10 | 59.51 | 82.36 | **60.52** |
| LibreSpeed (Go) · Chrome | 32.98 | 33.54 | 32.81 | 34.12 | 49.90 | **36.16** |
| LibreSpeed (PHP) · Chrome | 33.74 | 35.43 | 32.71 | 36.06 | 51.25 | **37.31** |
| LibreSpeed (Rust) · Chrome | 34.42 | 35.41 | 34.57 | 36.12 | 50.44 | **37.76** |
| OpenSpeedTest · Chrome | 40.02 | 40.94 | 37.03 | 41.54 | 60.56 | **43.33** |
| Graphite Meter · Firefox | 79.00 | 98.53 | 92.63 | 105.89 | 126.28 | **99.27** |
| LibreSpeed (Go) · Firefox | 42.83 | 39.67 | 37.71 | 45.79 | 64.17 | **45.18** |
| LibreSpeed (PHP) · Firefox | 42.79 | 40.06 | 41.03 | 46.65 | 63.32 | **46.08** |
| LibreSpeed (Rust) · Firefox | 43.05 | 40.07 | 38.87 | 45.88 | 63.79 | **45.56** |
| OpenSpeedTest · Firefox | 55.36 | 54.54 | 50.94 | 61.17 | 84.39 | **60.25** |
| Graphite Meter Terminal | 0.26 | 0.26 | 0.30 | 0.33 | 0.38 | **0.30** |
| LibreSpeed CLI | 10.13 | 7.52 | 8.02 | 9.15 | 12.79 | **9.35** |
| iperf3 (reference) | 2.85 | 2.68 | 2.32 | 2.38 | 3.21 | **2.67** |

**Client CPU without a speed limit (s/GB)**

| Tool or client | Xeon 6975P-C (3) | Xeon 8573C (3) | EPYC 9V45 (2) | EPYC 9V74 (5) | EPYC 7763 (1) | Corrected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Graphite Meter · Chrome | 0.79 | 1.28 | 1.03 | 1.41 | 2.24 | **1.27** |
| LibreSpeed (Go) · Chrome | 1.03 | 1.50 | 1.31 | 1.78 | 2.38 | **1.54** |
| LibreSpeed (PHP) · Chrome | 1.04 | 1.52 | 1.32 | 1.79 | 2.38 | **1.55** |
| LibreSpeed (Rust) · Chrome | 1.04 | 1.54 | 1.30 | 1.78 | 2.41 | **1.55** |
| OpenSpeedTest · Chrome | 1.04 | 1.55 | 1.36 | 1.79 | 2.56 | **1.59** |
| Graphite Meter · Firefox | 1.26 | 2.27 | 1.99 | 2.61 | 3.66 | **2.22** |
| LibreSpeed (Go) · Firefox | 2.41 | 3.58 | 3.12 | 4.15 | 5.20 | **3.57** |
| LibreSpeed (PHP) · Firefox | 2.52 | 3.60 | 3.24 | 4.19 | 5.36 | **3.66** |
| LibreSpeed (Rust) · Firefox | 2.50 | 3.55 | 3.09 | 4.21 | 5.42 | **3.62** |
| OpenSpeedTest · Firefox | 2.12 | 3.12 | 2.71 | 3.68 | 4.80 | **3.16** |
| Graphite Meter Terminal | 0.03 | 0.03 | 0.02 | 0.03 | 0.04 | **0.03** |
| LibreSpeed CLI | 0.24 | 0.29 | 0.28 | 0.39 | 0.51 | **0.33** |
| iperf3 (reference) | 0.12 | 0.18 | 0.13 | 0.20 | 0.21 | **0.16** |


## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6973P-C (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.15.0, LibreSpeed 6.3.3, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.15.0, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.112, firefox 162.0.2.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.7 [95.7, 95.8] | +0.1 % | 20.2 (20.2) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.7 [95.7, 95.8] | +0.1 % | 20.0 (20.2) | 22.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.7 [95.7, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.7 [95.7, 95.8] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 95.6 [95.5, 95.6] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.6 [96.0, 97.5] | +1.0 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 93.0 [92.3, 94.1] | -2.8 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.2, 95.5] | -0.4 % | 95.3 [94.8, 96.1] | -0.4 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.5] | -0.4 % | 94.8 [94.4, 95.2] | -0.8 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.2 [95.0, 95.4] | -0.5 % | 95.3 [94.9, 96.5] | -0.4 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.2 [95.2, 95.4] | -0.5 % | 95.1 [94.5, 95.6] | -0.6 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.3 [95.1, 95.7] | -0.3 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.2 % | 96.2 [95.7, 96.6] | +0.6 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.6, 95.8] | +0.1 % | 96.3 [95.8, 96.9] | +0.7 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.5 [956.2, 956.6] | +0.0 % | 957.2 [956.7, 957.6] | +0.1 % | 20.2 (20.2) | 20.9 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.3 [956.3, 956.4] | -0.0 % | 956.7 [956.6, 956.8] | +0.0 % | 20.2 (20.2) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 954.7 [954.7, 954.7] | -0.2 % | 954.6 [954.6, 954.6] | -0.2 % | 20.2 (20.2) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.2, 949.3] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.3 [956.2, 956.4] | -0.0 % | 956.7 [956.6, 956.7] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.3 [956.1, 956.6] | -0.0 % | 956.7 [956.2, 957.2] | +0.0 % | 20.0 (20.2) | 33.0 (n/a) | 21.8 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 953.5 [953.1, 953.8] | -0.3 % | 953.7 [953.3, 954.1] | -0.3 % | 20.2 (20.2) | 20.8 (n/a) | 20.8 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 951.3 [947.2, 954.6] | n/a | 939.6 [938.9, 941.0] | n/a | 20.2 (20.2) | 20.6 (n/a) | 21.1 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.4 [956.2, 956.6] | -0.0 % | 956.8 [956.4, 957.3] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.4 [956.1, 956.5] | +0.0 % | 956.8 [956.2, 957.2] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 942.2 [937.1, 945.8] | n/a | 939.7 [938.9, 940.5] | n/a | 20.4 (20.2) | 20.6 (n/a) | 20.9 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.4] | +0.0 % | 956.4 [956.4, 956.5] | -0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.0 [953.3, 956.0] | -0.1 % | 945.0 [936.8, 950.0] | -1.2 % | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 943.2 [937.4, 943.9] | -1.4 % | 874.2 [872.2, 875.3] | -8.6 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 946.0 [929.5, 951.0] | -1.1 % | 916.5 [910.3, 923.8] | -4.2 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 952.0 [946.0, 956.8] | -0.5 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 935.0 [924.3, 943.8] | -2.2 % | 920.5 [915.0, 924.8] | -3.8 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 951.5 [949.3, 953.0] | -0.5 % | 413.0 [411.0, 414.0] | -56.8 % | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [952.3, 955.0] | -0.3 % | 951.0 [949.0, 958.0] | -0.6 % | 20.1 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 942.0 [922.5, 948.8] | -1.5 % | 917.0 [910.3, 922.8] | -4.1 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.4 [954.5, 956.2] | -0.1 % | 954.0 [951.5, 956.2] | -0.3 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 954.3 [953.1, 956.3] | -0.2 % | 946.2 [937.6, 951.8] | -1.1 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 953.7 [951.7, 954.2] | -0.3 % | 946.0 [942.4, 947.4] | -1.1 % | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9566.2 [9564.1, 9567.7] | +0.0 % | 8133.3 [7088.7, 9483.0] | -15.0 % | 2.1 (2.1) | 2.8 (n/a) | 3.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9540.0 [9540.0, 9540.0] | -0.3 % | 9540.0 [9540.0, 9540.0] | -0.3 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6150.0 [5780.0, 7887.5] | n/a | 7795.0 [7500.0, 8347.5] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 5953.3 [5643.1, 7259.9] | -37.8 % | 8956.4 [7570.1, 9555.8] | -6.4 % | 2.0 (2.1) | 3.0 (n/a) | 16.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 5801.8 [5670.7, 6743.2] | -39.3 % | 4658.9 [3400.7, 6069.5] | -51.3 % | 2.1 (2.1) | 2.8 (n/a) | 3.1 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2314.0 [2163.4, 2928.3] | n/a | 2139.4 [1817.2, 2799.3] | n/a | 2.1 (2.1) | 2.5 (n/a) | 4.7 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9565.0 [9562.5, 9566.6] | +0.0 % | 9052.7 [8119.8, 9562.7] | -5.3 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 6434.4 [6040.5, 7606.2] | -32.7 % | 9414.8 [8230.4, 9563.3] | -1.6 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2323.7 [2198.7, 2759.6] | n/a | 1546.8 [1473.2, 1764.9] | n/a | 2.2 (2.1) | 2.6 (n/a) | 3.2 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.3, 9564.4] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9530.5 [9509.0, 9566.5] | -0.4 % | 8469.5 [7556.5, 9476.8] | -11.4 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.2 [9354.9, 9355.6] | -2.2 % | 8132.6 [8016.7, 8376.0] | -15.0 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2471.0 [2128.5, 2769.8] | -74.2 % | 6420.0 [6182.0, 7215.5] | -32.9 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9537.5 [9492.3, 9557.0] | -0.3 % | 8470.0 [7624.5, 9501.8] | -11.4 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2373.0 [2084.0, 2708.3] | -75.2 % | 6521.5 [6115.0, 7188.0] | -31.8 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 5455.5 [4725.5, 6410.5] | -43.0 % | 3389.5 [3120.5, 3612.5] | -64.6 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9539.5 [9508.3, 9563.0] | -0.3 % | 8421.0 [7524.8, 9476.8] | -12.0 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2452.5 [2110.0, 2676.3] | -74.4 % | 6442.0 [6104.0, 7230.0] | -32.6 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9555.9 [9501.9, 9570.8] | -0.1 % | 8449.4 [7875.1, 9497.4] | -11.7 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 3793.4 [2798.1, 4521.1] | -60.3 % | 7090.5 [6883.6, 8110.4] | -25.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5694.2 [5076.7, 6979.5] | -40.5 % | 5057.1 [3641.1, 5903.2] | -47.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | 20.2 (20.2) | 90.0 (85.6) | 193.8 (188.5) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.6 [28.5, 28.7] | -0.1 % | 20.2 (20.2) | 97.5 (93.6) | 200.0 (195.8) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.5, 28.7] | -0.1 % | n/a (20.2) | n/a (94.0) | n/a (196.7) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.2) | 96.0 (86.7) | 195.0 (189.6) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.2) | n/a (85.2) | n/a (189.3) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.8, 287.0] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.2) | n/a (86.2) | n/a (188.9) |
| iperf3 (reference) | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.6 [28.6, 28.7] | -0.3 % | n/a (20.2) | n/a (176.6) | n/a (191.5) |
| LibreSpeed, chrome | 30/30 | payload | 286.5 [286.0, 287.0] | -0.1 % | 29.1 [28.8, 29.3] | +1.4 % | 20.3 (20.2) | n/a (155.4) | n/a (188.7) |
| LibreSpeed CLI | 30/30 | payload | 284.1 [282.5, 284.3] | -1.0 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.2) | n/a (173.6) | n/a (174.2) |
| LibreSpeed, firefox | 30/30 | payload | 286.5 [285.3, 288.0] | -0.1 % | 29.7 [29.4, 29.9] | +3.5 % | 21.0 (20.2) | n/a (153.5) | n/a (186.0) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 287.0 [286.0, 288.0] | +0.0 % | 27.4 [27.1, 27.8] | -4.5 % | 20.1 (20.2) | n/a (155.5) | n/a (167.1) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.5 [29.4, 29.8] | +2.8 % | 21.0 (20.2) | n/a (158.9) | n/a (185.5) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 27.4 [27.2, 27.6] | -4.7 % | 20.1 (20.2) | n/a (152.3) | n/a (169.5) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 29.1 [28.7, 29.5] | +1.6 % | 21.0 (20.2) | n/a (155.8) | n/a (186.6) |
| OpenSpeedTest, chrome | 30/30 | payload | 285.6 [285.0, 286.6] | -0.4 % | 29.1 [28.7, 29.2] | +1.2 % | 20.0 (20.2) | n/a (176.1) | n/a (197.6) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.1 [285.4, 286.5] | -0.3 % | 29.4 [29.0, 29.5] | +2.3 % | 20.0 (20.2) | n/a (178.1) | n/a (197.6) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 20.0 [19.3, 20.6] | n/a | 19.6 [19.1, 20.2] | n/a | 40.3 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.7 [18.9, 20.2] | n/a | 19.2 [18.6, 20.2] | n/a | 40.2 (40.2) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.4 [19.0, 20.1] | n/a | 19.7 [19.0, 20.3] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.5 [19.1, 20.1] | n/a | 20.0 [19.3, 20.8] | n/a | 41.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.7 [19.0, 20.0] | n/a | 19.6 [18.9, 20.4] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.8 [19.2, 20.6] | n/a | 20.0 [19.4, 20.4] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.7 [12.4, 13.2] | n/a | 12.6 [12.4, 13.2] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.6 [16.1, 17.6] | n/a | 9.6 [9.4, 10.1] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 10.9 [10.5, 11.7] | n/a | 11.1 [10.8, 11.8] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.4 [20.9, 22.3] | n/a | 9.6 [9.2, 10.1] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.9 [16.0, 17.7] | n/a | 9.7 [9.3, 10.3] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 20.8 [19.5, 22.1] | n/a | 9.7 [8.9, 10.3] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.9 [16.4, 18.1] | n/a | 9.6 [9.0, 10.2] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.8 [19.5, 21.7] | n/a | 9.8 [9.3, 10.2] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.4 [18.9, 20.1] | n/a | 19.6 [19.1, 20.6] | n/a | 40.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.3 [18.6, 20.3] | n/a | 20.4 [19.4, 21.3] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 84.2 [79.1, 88.0] | n/a | 89.8 [82.9, 97.6] | n/a | 40.2 (40.2) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 84.6 [77.2, 89.0] | n/a | 83.5 [78.7, 87.9] | n/a | 40.2 (40.2) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.1 [12.2, 15.6] | n/a | 12.9 [11.9, 15.3] | n/a | 40.2 (40.2) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 152.1 [99.4, 198.3] | n/a | 138.8 [91.2, 169.5] | n/a | 40.2 (40.2) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 83.6 [76.8, 90.1] | n/a | 83.3 [79.6, 88.5] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 85.5 [82.9, 89.0] | n/a | 91.6 [87.3, 98.0] | n/a | 40.0 (40.2) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.8 [13.5, 18.1] | n/a | 13.3 [11.6, 15.3] | n/a | 40.3 (40.2) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 90.6 [72.5, 130.0] | n/a | 25.9 [23.0, 29.5] | n/a | 40.3 (40.2) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 84.6 [81.8, 89.5] | n/a | 93.5 [88.0, 100.3] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 86.1 [81.0, 89.0] | n/a | 90.5 [84.0, 101.9] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 89.0 [65.2, 114.3] | n/a | 517.6 [515.6, 522.6] | n/a | 40.5 (40.2) | 40.3 (n/a) | 40.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 50.3 [47.8, 54.0] | n/a | 48.4 [47.5, 50.1] | n/a | n/a (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 94.1 [84.2, 106.5] | n/a | 35.6 [32.2, 37.5] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 53.6 [48.2, 66.6] | n/a | 45.2 [41.1, 50.9] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 130.0 [108.0, 143.5] | n/a | 36.0 [34.3, 37.8] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 89.3 [81.6, 105.0] | n/a | 50.8 [43.4, 68.5] | n/a | 40.2 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 129.0 [116.0, 148.8] | n/a | 40.1 [34.1, 43.4] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.1 [10.8, 14.4] | n/a | 12.3 [10.6, 13.6] | n/a | 40.3 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 97.8 [88.0, 112.8] | n/a | 50.8 [44.1, 63.7] | n/a | 40.1 (40.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 122.0 [112.3, 148.5] | n/a | 39.6 [34.1, 43.3] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 76.3 [70.8, 81.0] | n/a | 87.4 [80.9, 93.4] | n/a | 40.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 72.1 [68.6, 77.0] | n/a | 86.2 [78.3, 91.8] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.3 [10.0, 12.4] | n/a | 13.8 [12.8, 16.1] | n/a | 41.0 (40.2) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so there is no accuracy reference. The speed can change during a transfer and each tool counts different seconds, so reported rates do not rank the tools. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 280.2 [275.1, 283.2] | n/a | 275.2 [272.7, 277.2] | n/a | 160.3 (160.2) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 279.4 [276.5, 280.8] | n/a | 279.5 [276.2, 281.4] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 272.0 [266.2, 274.5] | n/a | 274.5 [272.8, 278.0] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 281.9 [278.6, 284.2] | n/a | 276.8 [272.7, 278.2] | n/a | 160.0 (160.2) | 162.0 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 271.7 [270.7, 273.5] | n/a | 257.0 [253.1, 258.0] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 271.7 [267.3, 273.3] | n/a | 251.5 [245.2, 255.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 200.5 [199.2, 201.9] | n/a | 228.4 [220.0, 258.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 269.5 [264.3, 273.0] | n/a | 225.0 [219.3, 235.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 229.3 [216.7, 236.5] | n/a | 121.5 [118.4, 123.1] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 274.0 [267.0, 277.0] | n/a | 226.5 [222.0, 232.0] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 267.5 [264.0, 270.8] | n/a | 233.5 [220.5, 242.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 273.5 [269.3, 277.0] | n/a | 230.0 [221.3, 235.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 270.0 [267.0, 273.0] | n/a | 219.0 [211.3, 232.3] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 273.0 [269.0, 277.0] | n/a | 223.5 [217.3, 234.3] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 271.0 [268.2, 276.3] | n/a | 272.4 [267.7, 276.7] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 270.9 [267.0, 275.6] | n/a | 272.0 [267.3, 275.6] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 81.2 [81.1, 81.3] | n/a | 20.3 (20.2) | 20.6 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.9, 80.9] | n/a | 20.2 (20.2) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.9 [80.9, 80.9] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.2 [81.2, 81.4] | n/a | 20.0 (20.2) | 22.3 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.3 [81.2, 81.4] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.3 [81.0, 81.4] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.8, 75.0] | n/a | 75.2 [75.1, 75.3] | n/a | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 70.8 [70.7, 71.0] | n/a | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.6, 69.2] | n/a | 20.3 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.4] | n/a | 70.7 [70.4, 70.9] | n/a | 21.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.7 [77.7, 77.7] | n/a | 70.9 [70.8, 71.1] | n/a | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.2 [80.0, 80.2] | n/a | 70.7 [70.3, 70.9] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 70.8 [70.7, 71.2] | n/a | 20.2 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [79.9, 80.2] | n/a | 70.7 [70.3, 71.0] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.3 [79.8, 80.6] | n/a | 21.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.4 [80.3, 80.4] | n/a | 80.3 [80.0, 80.6] | n/a | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.3 [956.1, 956.6] | -0.0 % | 957.0 [956.4, 957.5] | +0.1 % | 20.4 (20.2) | 21.0 (n/a) | 20.9 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 956.3 [956.0, 956.6] | -0.0 % | 956.7 [955.9, 957.3] | +0.0 % | 20.0 (20.2) | 32.5 (n/a) | 22.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 956.3 [956.0, 956.4] | -0.0 % | 957.1 [956.9, 957.7] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 956.4 [956.2, 956.6] | -0.0 % | 956.7 [955.9, 957.0] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.4] | -0.0 % | 956.4 [956.4, 956.5] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 953.5 [951.0, 954.8] | -0.3 % | 908.5 [895.3, 919.5] | -5.0 % | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 936.5 [921.3, 948.0] | -2.1 % | 877.5 [865.0, 894.0] | -8.3 % | 22.0 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 955.3 [954.4, 956.3] | -0.1 % | 925.0 [920.2, 937.8] | -3.3 % | 20.5 (20.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 955.5 [953.0, 956.3] | -0.1 % | 906.5 [895.8, 925.4] | -5.2 % | 20.0 (20.2) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.6 [382.5, 382.6] | -0.0 % | 382.9 [382.7, 383.1] | +0.1 % | 20.1 (20.2) | 20.8 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.6, 382.7] | +0.0 % | 20.2 (20.2) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.7 [382.6, 382.9] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.4, 383.0] | -0.0 % | 20.0 (20.2) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.6 [382.5, 382.6] | -0.0 % | 383.0 [382.9, 383.1] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.8 [382.5, 383.0] | +0.1 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.6] | +0.0 % | n/a (20.2) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 18623.0 [16780.3, 23945.1] | 7698.9 [7022.0, 9269.4] | 0.05 | 18 | 1.28 |
| Graphite Meter Terminal | 30/30 | 122300.0 [97940.0, 185900.0] | 204600.0 [162275.0, 289075.0] | 0.03 | 44 | 0.03 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16570.0 [15815.0, 19277.5] | 15975.0 [13787.5, 16702.5] | 0.49 | 8 | 0.40 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 6390.0 [5845.0, 7867.5] | 8525.0 [7050.0, 9537.5] | 1.03 | 12 | 0.93 |
| Graphite Meter Terminal without loaded latency | 30/30 | 123150.0 [96147.5, 199500.0] | 204600.0 [154150.0, 229025.0] | 0.03 | 36 | 0.02 |
| Graphite Meter Browser, firefox | 30/30 | 5938.1 [5568.9, 7326.3] | 9290.7 [7684.9, 10946.9] | 0.04 | 14 | 2.27 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 19923.3 [17470.1, 25272.3] | 8395.0 [7796.4, 10086.4] | 0.05 | 17 | 1.08 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6541.1 [6075.0, 8050.3] | 9844.5 [8386.7, 12094.3] | 0.03 | 14 | 1.85 |
| iperf3 (reference) | 30/30 | 36293.7 [22531.9, 43059.2] | 70277.7 [64476.3, 80708.5] | 0.14 | 81 | 0.18 |
| LibreSpeed, chrome | 30/30 | 11622.0 [10503.8, 13616.3] | 7855.5 [6344.5, 9550.0] | 0.42 | 80 | 1.52 |
| LibreSpeed CLI | 30/30 | 34262.9 [19361.8, 43606.9] | 20429.1 [14829.5, 22878.6] | 0.28 | 64 | 0.29 |
| LibreSpeed, firefox | 30/30 | 2281.5 [2050.3, 2640.3] | 6055.5 [5586.3, 7227.0] | 0.39 | 86 | 3.60 |
| LibreSpeed Go backend, chrome | 30/30 | 11733.5 [10573.5, 13767.0] | 7840.0 [6360.5, 9607.0] | 0.40 | 49 | 1.50 |
| LibreSpeed Go backend, firefox | 30/30 | 2345.0 [2045.0, 2608.0] | 5996.0 [5452.3, 7420.8] | 0.37 | 52 | 3.58 |
| LibreSpeed Rust backend, chrome | 30/30 | 11537.0 [10800.8, 14071.8] | 7840.0 [6402.0, 9624.3] | 0.34 | 23 | 1.54 |
| LibreSpeed Rust backend, firefox | 30/30 | 2314.5 [2021.3, 2643.8] | 6280.5 [5394.0, 7159.3] | 0.33 | 27 | 3.55 |
| OpenSpeedTest, chrome | 30/30 | 10560.3 [9531.8, 12284.5] | 8090.9 [6634.3, 10091.0] | 0.32 | 30 | 1.55 |
| OpenSpeedTest, firefox | 30/30 | 3710.9 [2768.4, 4565.1] | 6891.0 [6340.9, 8396.3] | 0.31 | 30 | 3.12 |
