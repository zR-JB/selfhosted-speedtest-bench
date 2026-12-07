# GitHub runner benchmark, 07.12.2026

**5,483/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at c36e8457212a321f66fc50603286a35dc3c8ed3b](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/c36e8457212a321f66fc50603286a35dc3c8ed3b) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/47782372448)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-02-ci-run-46830451132)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 47782372448 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 47782372448 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.7 |
| Graphite Meter without loaded latency | 0.14.7 |
| LibreSpeed | 6.3.1 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.7 |
| Graphite Meter Terminal without loaded latency | 0.14.7 |
| LibreSpeed CLI | 1.0.15 |
| Chrome | 158.0.8127.107 |
| Firefox | 161.0.1 |
| iperf3 (reference) | 3.19.1 |

## Overview data

We take each VM’s median over its retained passes, then summarize across VMs. A VM contributes once,
with up to two passes. Large marks show medians across VMs. Lines span the middle 50%, and small
marks show VM values where plotted. The spreads describe these runners. Sample sizes and exact
values are in the linked tables.

### Shaped throughput

Download / upload medians. Browser rows use Chrome. The loss test uses a 100 Mbit/s link, 1% loss in each direction and 40 ms RTT.

| Tool or client | 1 Gbit/s (Mbit/s) | 10 Gbit/s (Gbit/s) | 1% loss (Mbit/s) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | **956.3** / 955.5 | **9.56** / 4.97 | 19.5 / 20.3 |
| Graphite Meter without loaded latency · Chrome | 954.7 / **955.8** | **9.56** / **5.14** | **19.8** / 20.4 |
| LibreSpeed · Chrome | 955.0 / 948.0 | 9.50 / 3.94 | 16.8 / 9.8 |
| LibreSpeed Go backend · Chrome | 955.5 / 949.0 | 9.55 / 3.94 | 17.1 / 9.8 |
| LibreSpeed Rust backend · Chrome | 954.0 / 947.5 | 9.43 / 3.81 | 16.8 / 9.7 |
| OpenSpeedTest · Chrome | 952.5 / 949.0 | 9.55 / 4.03 | 19.1 / **21.8** |
| Graphite Meter Terminal | **957.2** / **956.7** | **9.56** / **9.56** | **19.6** / **20.0** |
| Graphite Meter Terminal without loaded latency | 957.0 / 956.4 | **9.56** / **9.56** | 19.5 / 19.2 |
| LibreSpeed CLI | 942.3 / 869.6 | 9.36 / 8.17 | 11.3 / 11.6 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 13.1 / 12.8 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.87 Gbit/s** (middle 50% +0.85 to +1.08). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 4.97 [4.16, 6.51] (n=15) | -48.0 [-56.5, -32.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 5.14 [4.24, 6.59] (n=15) | -46.2 [-55.7, -31.1] (n=15) |
| LibreSpeed · Chrome | 3.94 [3.25, 5.15] (n=15) | -58.8 [-66.1, -46.1] (n=15) |
| LibreSpeed Go backend · Chrome | 3.94 [3.25, 5.17] (n=15) | -58.8 [-66.0, -45.9] (n=15) |
| LibreSpeed Rust backend · Chrome | 3.81 [3.17, 5.15] (n=15) | -60.2 [-66.8, -46.2] (n=15) |
| OpenSpeedTest · Chrome | 4.03 [3.31, 5.41] (n=15) | -57.8 [-65.4, -43.5] (n=15) |
| Graphite Meter Browser · Firefox | 6.18 [5.08, 9.02] (n=15) | -35.4 [-46.9, -5.7] (n=15) |
| Graphite Meter without loaded latency · Firefox | 6.58 [5.40, 9.15] (n=15) | -31.2 [-43.5, -4.3] (n=15) |
| LibreSpeed · Firefox | 5.18 [4.23, 5.91] (n=15) | -45.8 [-55.7, -38.2] (n=15) |
| LibreSpeed Go backend · Firefox | 5.29 [4.22, 5.93] (n=15) | -44.6 [-55.9, -38.0] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.01 [4.13, 5.97] (n=15) | -47.6 [-56.9, -37.6] (n=15) |
| OpenSpeedTest · Firefox | 5.20 [4.63, 6.38] (n=14) | -45.7 [-51.5, -33.3] (n=14) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.17 [8.08, 8.23] (n=15) | -14.5 [-15.5, -13.9] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.0 minutes apart (maximum 9.9).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **0.0** [-0.1, 0.0] (n=15) | **-0.1** [-0.2, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.2, 0.0] (n=15) | **-0.1** [-0.1, 0.0] (n=15) |
| LibreSpeed · Chrome | -0.1 [-0.2, +0.1] (n=15) | -0.7 [-1.0, -0.6] (n=15) |
| LibreSpeed Go backend · Chrome | -0.1 [-0.3, 0.0] (n=15) | -0.8 [-1.1, -0.4] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.2 [-0.4, 0.0] (n=15) | -0.9 [-1.2, -0.6] (n=15) |
| OpenSpeedTest · Chrome | -0.3 [-0.9, -0.2] (n=15) | -0.8 [-0.9, -0.2] (n=15) |
| Graphite Meter Browser · Firefox | -0.9 [-1.4, -0.2] (n=15) | **0.0** [-0.1, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | -0.6 [-0.9, -0.1] (n=15) | -0.1 [-0.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -2.0 [-3.5, -0.9] (n=15) | -3.1 [-3.8, -2.8] (n=15) |
| LibreSpeed Go backend · Firefox | -2.0 [-4.0, -0.6] (n=15) | -3.3 [-4.0, -2.8] (n=15) |
| LibreSpeed Rust backend · Firefox | -2.4 [-3.2, -0.7] (n=15) | -3.5 [-3.7, -2.8] (n=15) |
| OpenSpeedTest · Firefox | **-0.5** [-1.1, -0.3] (n=15) | -0.4 [-0.8, -0.3] (n=15) |
| Graphite Meter Terminal | **+0.1** [+0.1, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | **+0.1** [0.0, +0.1] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.5 [-1.9, -1.3] (n=15) | -9.0 [-9.1, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 18.4 / 7.4 | 26.8 / 13.6 | 1.20 |
| Graphite Meter without loaded latency · Chrome | **19.4** / **7.7** | 27.4 / 14.2 | 1.12 |
| LibreSpeed · Chrome | 12.4 / 5.3 | 17.0 / 11.0 | 1.69 |
| LibreSpeed Go backend · Chrome | 12.2 / 5.3 | 16.6 / 11.2 | 1.70 |
| LibreSpeed Rust backend · Chrome | 13.3 / 5.4 | 15.8 / 11.3 | 1.57 |
| OpenSpeedTest · Chrome | 11.6 / 5.6 | 15.9 / 11.6 | 1.67 |
| Graphite Meter Browser · Firefox | 6.1 / 8.1 | 7.5 / 18.3 | 2.08 |
| Graphite Meter without loaded latency · Firefox | **6.5** / **8.6** | 8.5 / 18.9 | 1.85 |
| LibreSpeed · Firefox | 2.4 / 5.7 | 3.4 / 8.4 | 3.67 |
| LibreSpeed Go backend · Firefox | 2.6 / 6.0 | 3.4 / 8.4 | 3.50 |
| LibreSpeed Rust backend · Firefox | 2.5 / 6.1 | 3.4 / 8.6 | 3.39 |
| OpenSpeedTest · Firefox | 3.5 / 6.6 | 5.6 / 9.3 | 3.28 |
| Graphite Meter Terminal | **60.8** / **97.6** | 88.8 / 175.5 | 0.15 |
| Graphite Meter Terminal without loaded latency | 60.4 / 94.7 | 88.8 / 175.0 | 0.15 |
| LibreSpeed CLI | 47.5 / 25.0 | 52.2 / 26.7 | 0.30 |
| iperf3 (reference) | 40.2 / 73.3 | 63.4 / 96.5 | 0.19 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 6/6 on AWS-kernel VMs, 9/9 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 2 | 97.8 | 96.1 | 25.2 | 74.9 | 2/2 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 5 | 75.0 | 74.9 | 17.8 | 43.1 | 5/5 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 2 | 78.3 | 77.9 | 22.9 | 56.4 | 2/2 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 6 | 171.8 | 172.5 | 25.7 | 93.4 | 6/6 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **5.2 / 5.3 s** (Chrome) and **11.3 / 6.4 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.3 s**, Graphite Meter Terminal **11.4 / 11.6 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.1 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.3 / 955.5 | 0.166 | 0.490 | 31.2 |
| Graphite Meter without loaded latency · Chrome | 954.7 / 955.8 | **0.147** | **0.419** | 31.2 |
| LibreSpeed · Chrome | 955.0 / 948.0 | 0.476 | 6.429 | 78.4 |
| LibreSpeed Go backend · Chrome | 955.5 / 949.0 | 0.402 | 5.988 | 48.2 |
| LibreSpeed Rust backend · Chrome | 954.0 / 947.5 | 0.381 | 4.393 | **22.5** |
| OpenSpeedTest · Chrome | 952.5 / 949.0 | 0.175 | 3.963 | 29.5 |
| Graphite Meter Terminal | 957.2 / 956.7 | **0.111** | 0.210 | **31.5** |
| Graphite Meter Terminal without loaded latency | 957.0 / 956.4 | 0.123 | **0.208** | **31.5** |
| LibreSpeed CLI | 942.3 / 869.6 | 0.295 | 2.480 | 66.8 |
| iperf3 (reference) | 956.4 / 956.4 | 0.172 | 5.542 | 19.3 |
| Graphite Meter Browser · Firefox | 947.1 / 956.2 | 0.154 | 0.481 | 31.2 |
| Graphite Meter without loaded latency · Firefox | 950.6 / 956.0 | **0.135** | **0.464** | 31.2 |
| LibreSpeed · Firefox | 937.5 / 926.5 | 0.546 | 5.978 | 83.8 |
| LibreSpeed Go backend · Firefox | 937.0 / 925.0 | 0.492 | 5.642 | 51.9 |
| LibreSpeed Rust backend · Firefox | 933.5 / 922.0 | 0.474 | 4.251 | **26.2** |
| OpenSpeedTest · Firefox | 951.3 / 952.0 | 0.219 | 4.666 | 29.5 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.2 / 5.3 | 0.12 | 0.29 | 0.42 |
| Graphite Meter without loaded latency · Chrome | 5.5 / 5.8 | 0.12 | 0.27 | 0.40 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.40 | 6.53 | 6.95 |
| LibreSpeed Go backend · Chrome | 7.0 / 8.5 | 0.34 | 6.02 | 6.42 |
| LibreSpeed Rust backend · Chrome | 6.9 / 8.6 | 0.32 | 4.50 | 4.83 |
| OpenSpeedTest · Chrome | 14.8 / 12.3 | 0.32 | 6.03 | 6.46 |
| Graphite Meter Terminal | 11.4 / 11.6 | 0.16 | 0.30 | 0.47 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.5 | 0.17 | 0.30 | 0.46 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.58 | 4.46 | 5.35 |
| iperf3 (reference) | 12.1 / 12.1 | 0.26 | 8.41 | 8.79 |
| Graphite Meter Browser · Firefox | 11.3 / 6.4 | 0.17 | 0.37 | 0.48 |
| Graphite Meter without loaded latency · Firefox | 11.3 / 6.3 | 0.14 | 0.30 | 0.43 |
| LibreSpeed · Firefox | 6.8 / 8.1 | 0.44 | 5.73 | 6.15 |
| LibreSpeed Go backend · Firefox | 6.8 / 8.1 | 0.40 | 5.41 | 5.84 |
| LibreSpeed Rust backend · Firefox | 6.9 / 8.2 | 0.38 | 4.06 | 4.49 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.40 | 7.05 | 7.45 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -1.2 [-1.7, -0.7] (n=15) | +0.6 [-0.8, +1.6] (n=15) | -0.007 [-0.038, +0.017] (n=15) | -0.001 [-0.015, +0.034] (n=15) | -0.02 [-0.06, +0.05] (n=15) |
| 1 Gbit/s | Firefox | +1.1 [-0.1, +5.0] (n=15) | -0.7 [-1.3, +0.9] (n=15) | -0.021 [-0.028, -0.002] (n=15) | -0.014 [-0.043, +0.021] (n=15) | -0.06 [-0.10, -0.01] (n=15) |
| 1 Gbit/s | Terminal | -0.2 [-0.5, +0.2] (n=15) | -0.1 [-0.4, +0.1] (n=15) | -0.001 [-0.026, +0.013] (n=15) | +0.001 [-0.008, +0.012] (n=15) | -0.01 [-0.04, +0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [0.000, 0.000] (n=15) | 0.000 [-0.001, +0.001] (n=15) | -0.05 [-0.07, -0.02] (n=15) |
| Unshaped | Terminal | -120.0 [-870.0, +380.0] (n=15) | -100.0 [-517.5, +795.0] (n=15) | +0.001 [0.000, +0.004] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.06 [-0.08, -0.05] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.5 | 968.7 | 940.4 [930.1, 946.9] (n=15) | 14/30 |
| Graphite Meter without loaded latency · Chrome | 955.8 | 969.7 | 936.7 [930.8, 943.4] (n=15) | 12/30 |
| LibreSpeed · Chrome | 948.0 | 967.6 | 955.6 [943.7, 957.8] (n=15) | 3/30 |
| LibreSpeed Go backend · Chrome | 949.0 | 967.0 | 955.7 [941.9, 961.1] (n=15) | 6/30 |
| LibreSpeed Rust backend · Chrome | 947.5 | 967.0 | 950.9 [941.4, 954.2] (n=15) | 5/30 |
| OpenSpeedTest · Chrome | 949.0 | 965.5 | 970.8 [962.6, 975.4] (n=15) | 8/30 |
| Graphite Meter Browser · Firefox | 956.2 | 969.1 | 941.8 [932.9, 949.7] (n=15) | 13/30 |
| Graphite Meter without loaded latency · Firefox | 956.0 | 971.4 | 940.9 [937.3, 948.5] (n=15) | 13/30 |
| LibreSpeed · Firefox | 926.5 | 964.7 | 925.5 [923.9, 934.0] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 925.0 | 965.0 | 931.0 [925.1, 934.3] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 922.0 | 966.2 | 926.6 [923.7, 930.5] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 952.0 | 967.9 | 959.8 [953.9, 966.0] (n=15) | 6/30 |
| Graphite Meter Terminal | 956.7 | 999.9 | 978.6 [978.1, 980.0] (n=15) | 23/30 |
| Graphite Meter Terminal without loaded latency | 956.4 | 988.6 | 986.5 [985.1, 987.1] (n=15) | 18/30 |
| LibreSpeed CLI | 869.6 | 960.8 | 938.7 [935.7, 939.4] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 967.3 | 983.2 [980.7, 985.0] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 31.2 | 29.4 [29.4, 29.5] (n=15) | 15/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 31.2 | 29.4 [29.4, 29.4] (n=15) | 18/30 |
| LibreSpeed · Chrome | 29.6 | 31.2 | 29.8 [29.8, 29.9] (n=15) | 30/30 |
| LibreSpeed Go backend · Chrome | 28.6 | 31.2 | 29.8 [29.7, 29.8] (n=15) | 15/30 |
| LibreSpeed Rust backend · Chrome | 28.4 | 31.2 | 29.8 [29.7, 29.8] (n=15) | 14/30 |
| OpenSpeedTest · Chrome | 30.4 | 31.2 | 29.7 [29.7, 29.8] (n=15) | 29/30 |
| Graphite Meter Browser · Firefox | 28.7 | 31.2 | 29.4 [29.3, 29.4] (n=15) | 16/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.3, 29.5] (n=15) | 18/30 |
| LibreSpeed · Firefox | 29.1 | 31.2 | 29.8 [29.7, 29.8] (n=15) | 20/30 |
| LibreSpeed Go backend · Firefox | 29.3 | 31.2 | 29.8 [29.8, 29.8] (n=15) | 24/30 |
| LibreSpeed Rust backend · Firefox | 29.1 | 31.2 | 29.8 [29.7, 29.8] (n=15) | 25/30 |
| OpenSpeedTest · Firefox | 30.6 | 31.2 | 29.8 [29.8, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 31.1 | 29.5 [29.4, 29.6] (n=15) | 16/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 31.1 | 29.6 [29.6, 29.6] (n=15) | 18/30 |
| LibreSpeed CLI | 29.3 | 31.1 | 29.7 [29.7, 29.8] (n=15) | 30/30 |
| iperf3 (reference) | 28.6 | 31.1 | 29.8 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.2 [+0.2, +0.3] (n=15) | +0.3 [+0.2, +0.3] (n=15) | +0.3 [+0.3, +0.5] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.1, +0.2] (n=15) | -0.1 [-0.2, +0.4] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [-0.1, 0.0] (n=15) | 0.0 [-0.1, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | +0.3 [-0.1, +0.8] (n=15) | +0.3 [-0.1, +0.4] (n=15) | +0.4 [+0.3, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | +0.9 [+0.8, +0.9] (n=15) | +0.9 [+0.8, +1.4] (n=15) | +0.9 [+0.8, +0.9] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+0.9, +1.9] (n=15) | +1.4 [+1.1, +1.4] (n=15) | +1.4 [+1.3, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.8, +1.3] (n=15) | +0.9 [+0.8, +1.4] (n=15) | +1.3 [+1.1, +1.4] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.8, +0.9] (n=15) | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.4] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.1, +0.4] (n=15) | +0.8 [+0.4, +0.9] (n=15) | +0.8 [+0.4, +0.8] (n=15) |
| Graphite Meter Terminal | 0.0 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | 0.0 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 163.6 / 156.4 | 192.5 / 187.2 |
| Graphite Meter without loaded latency · Chrome | — / 151.5 | — / 186.1 |
| Graphite Meter Browser · Firefox | 181.5 / 172.9 | 195.2 / 189.0 |
| Graphite Meter without loaded latency · Firefox | — / 151.3 | — / 188.6 |
| Graphite Meter Terminal | 179.5 / 172.4 | 199.5 / 194.1 |
| Graphite Meter Terminal without loaded latency | — / 175.7 | — / 194.6 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +8.2 [+6.7, +10.5] (n=15) | +5.3 [+3.4, +6.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +9.2 [+7.8, +9.8] (n=15) | +4.6 [+3.3, +6.2] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +6.7 [+6.1, +7.7] (n=15) | +4.9 [+3.9, +6.2] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.7, LibreSpeed 6.3.1, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.7, LibreSpeed CLI 1.0.15. Browsers: chrome 158.0.8127.107, firefox 161.0.1.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.4 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.8 [95.6, 95.9] | +0.1 % | 95.6 [95.6, 95.8] | -0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 95.7 [95.6, 95.9] | +0.0 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 21.0 (20.1) | 22.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.5 [96.0, 97.5] | +1.0 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 92.2 [91.4, 93.5] | -3.6 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.0, 95.4] | -0.4 % | 95.8 [95.3, 96.4] | +0.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.3] | -0.4 % | 95.2 [94.8, 95.5] | -0.5 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.5 [95.0, 96.0] | -0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.5 [94.8, 96.1] | -0.1 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.2, 95.6] | -0.4 % | 95.7 [95.2, 96.1] | +0.0 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.6 [95.4, 95.6] | -0.0 % | 96.2 [95.6, 96.5] | +0.5 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.6 [95.4, 95.7] | -0.0 % | 96.9 [96.4, 97.5] | +1.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.3 [955.8, 956.5] | -0.0 % | 956.1 [954.9, 956.7] | -0.0 % | 20.4 (20.1) | 21.1 (n/a) | 20.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 957.0 [956.5, 957.6] | +0.1 % | 956.6 [956.4, 956.9] | +0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.2, 953.2] | -0.3 % | 953.2 [953.1, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.1 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 938.1 [937.8, 938.2] | n/a | 948.8 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 956.9 [956.5, 957.4] | +0.1 % | 956.4 [956.2, 956.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 947.9 [943.2, 954.6] | -0.9 % | 956.2 [955.3, 956.8] | -0.0 % | 21.0 (20.1) | 37.3 (n/a) | 22.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 951.0 [950.8, 951.1] | -0.6 % | 942.3 [934.4, 945.2] | -1.5 % | 20.4 (20.1) | 22.4 (n/a) | 23.0 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 947.8 [946.9, 950.8] | n/a | 788.3 [711.6, 819.8] | n/a | 20.4 (20.1) | 20.5 (n/a) | 22.5 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.1 [954.2, 955.9] | -0.1 % | 956.2 [955.2, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 951.0 [948.2, 955.8] | -0.6 % | 956.3 [955.1, 956.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 946.0 [944.1, 953.5] | n/a | 747.6 [666.7, 821.5] | n/a | 20.5 (20.1) | 20.5 (n/a) | 21.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.4] | -0.0 % | 956.4 [956.3, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.5 [953.3, 957.0] | -0.1 % | 949.0 [943.5, 951.8] | -0.8 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 943.4 [938.0, 944.1] | -1.4 % | 869.6 [868.3, 871.0] | -9.1 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 939.0 [924.3, 948.5] | -1.8 % | 923.5 [919.3, 929.0] | -3.4 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 955.0 [953.0, 956.8] | -0.1 % | 950.5 [940.3, 954.8] | -0.6 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 935.5 [920.0, 953.5] | -2.2 % | 924.5 [915.3, 930.0] | -3.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 945.0 [943.0, 947.8] | -1.2 % | 414.5 [414.0, 417.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [951.3, 955.0] | -0.3 % | 947.0 [941.0, 954.8] | -1.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 937.5 [922.5, 951.0] | -2.0 % | 924.0 [918.0, 931.5] | -3.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.5 [948.0, 954.8] | -0.5 % | 950.9 [946.9, 956.3] | -0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.3 [944.9, 954.2] | -0.5 % | 951.4 [945.9, 955.0] | -0.5 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 948.5 [946.6, 951.1] | -0.8 % | 935.0 [928.2, 938.4] | -2.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.1 [9560.3, 9564.2] | -0.0 % | 4829.0 [4164.8, 6450.2] | -49.5 % | 2.2 (2.1) | 2.8 (n/a) | 4.0 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9530.0, 9530.0] | -0.4 % | 9530.0 [9512.5, 9530.0] | -0.4 % | 2.1 (2.1) | 5.7 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6840.0 [6520.0, 6952.5] | n/a | 6995.0 [6302.5, 7367.5] | n/a | 2.1 (2.1) | 3.4 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 4932.8 [4315.7, 6464.2] | -48.4 % | 6166.0 [5103.9, 8974.3] | -35.5 % | 3.0 (2.1) | 25.0 (n/a) | 65.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6637.3 [5288.3, 7329.2] | -30.6 % | 3954.2 [2603.6, 4676.3] | -58.7 % | 2.2 (2.1) | 3.3 (n/a) | 3.0 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2343.5 [1858.9, 2446.8] | n/a | 1013.6 [755.5, 1549.0] | n/a | 2.2 (2.1) | 2.4 (n/a) | 4.9 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9563.4 [9561.8, 9565.4] | -0.0 % | 5144.6 [4245.3, 6548.4] | -46.2 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5533.1 [4474.5, 6899.0] | -42.1 % | 6582.2 [5398.6, 9213.4] | -31.2 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2344.1 [1934.4, 2479.9] | n/a | 923.4 [691.8, 1182.1] | n/a | 2.2 (2.1) | 2.5 (n/a) | 4.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.2 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9526.5 [9388.5, 9552.3] | -0.4 % | 3936.5 [3216.0, 5162.5] | -58.8 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.4 [9355.0, 9356.3] | -2.2 % | 8143.9 [8073.6, 8220.6] | -14.8 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2467.0 [2106.8, 3119.0] | -74.2 % | 4997.0 [4222.0, 5854.8] | -47.8 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9535.0 [9356.0, 9569.5] | -0.3 % | 3936.5 [3245.3, 5162.0] | -58.8 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2539.0 [2053.5, 3159.3] | -73.5 % | 5185.0 [4215.3, 5936.0] | -45.8 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4198.0 [4095.3, 4433.0] | -56.1 % | 3237.5 [2472.0, 3320.5] | -66.1 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9450.5 [9343.5, 9549.0] | -1.2 % | 3783.5 [3178.3, 5129.8] | -60.4 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2568.0 [2058.3, 3229.3] | -73.1 % | 4872.5 [4114.5, 6008.5] | -49.1 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9545.4 [9368.0, 9564.3] | -0.2 % | 4034.3 [3302.2, 5408.3] | -57.8 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 25/30 | payload | 3137.6 [2603.6, 5012.8] | -67.2 % | 4797.7 [4508.4, 6335.4] | -49.8 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5392.4 [4385.9, 5753.8] | -43.6 % | 3650.2 [2426.4, 4126.5] | -61.8 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

- OpenSpeedTest, firefox, rep 1: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

- OpenSpeedTest, firefox, rep 2: harness-error: Error: Command failed: sudo podman exec sb-client node /driver/main.js {"adapter":"openspeedtest","browser":"firefox","binary":"/browsers/firefox-161.0.1/firefox/firefox","url":"http://10.71.2.10:3000/?clean","options":{},"chromeArgs":["--ignore-certificate-errors-spki-list=cQuc/EfCXYnc1NjSSDrQq869ABvX1uxf2UH9FMycXeM=","--origin-to-force-quic-on=10.71.2.10:7249"],"screenshot":"/results/screens/accuracy-10000-2-openspeedtest-firefox.png","timeoutMs":180000}

- OpenSpeedTest, firefox, rep 2: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

- OpenSpeedTest, firefox, rep 1: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

- OpenSpeedTest, firefox, rep 2: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.4 (20.1) | 159.5 (147.9) | 192.9 (187.9) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | 20.1 (20.1) | 176.5 (171.5) | 199.0 (194.2) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (175.5) | n/a (194.2) |
| Graphite Meter Browser, firefox | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | 21.0 (20.1) | 181.8 (173.8) | 195.0 (188.7) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (144.9) | n/a (187.0) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (150.4) | n/a (188.7) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.3 % | n/a (20.1) | n/a (175.9) | n/a (187.2) |
| LibreSpeed, chrome | 30/30 | payload | 286.5 [285.0, 287.0] | -0.1 % | 29.6 [29.2, 30.0] | +3.0 % | 20.3 (20.1) | n/a (162.5) | n/a (186.4) |
| LibreSpeed CLI | 30/30 | payload | 283.3 [281.9, 284.2] | -1.3 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (171.7) | n/a (172.7) |
| LibreSpeed, firefox | 30/30 | payload | 285.0 [283.3, 287.0] | -0.7 % | 29.0 [28.6, 29.4] | +1.1 % | 21.0 (20.1) | n/a (161.8) | n/a (185.9) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [283.0, 287.0] | -0.3 % | 28.7 [28.0, 29.7] | +0.0 % | 20.1 (20.1) | n/a (162.9) | n/a (166.7) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 285.5 [283.0, 286.8] | -0.5 % | 29.3 [28.9, 29.4] | +2.1 % | 21.0 (20.1) | n/a (161.6) | n/a (186.2) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 28.4 [27.6, 29.7] | -1.0 % | 20.1 (20.1) | n/a (159.2) | n/a (168.6) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 29.0 [28.8, 29.4] | +1.1 % | 21.0 (20.1) | n/a (149.8) | n/a (187.0) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.9 [285.8, 287.7] | -0.0 % | 30.2 [29.6, 31.4] | +5.3 % | 20.0 (20.1) | n/a (158.6) | n/a (197.0) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.7 [285.9, 288.1] | -0.1 % | 30.9 [30.0, 31.2] | +7.5 % | 20.0 (20.1) | n/a (166.0) | n/a (196.8) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.4 [19.0, 20.1] | n/a | 20.6 [19.7, 21.0] | n/a | 40.4 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.5 [19.2, 20.2] | n/a | 19.9 [19.2, 20.7] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 19.5 [18.9, 19.9] | n/a | 19.4 [18.8, 20.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.5 [19.0, 20.5] | n/a | 19.9 [19.4, 20.8] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.7 [19.4, 20.2] | n/a | 20.5 [19.7, 20.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 20.0 [19.3, 20.6] | n/a | 20.4 [19.7, 21.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.9 [12.5, 13.6] | n/a | 12.9 [12.6, 13.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.7 [16.1, 17.4] | n/a | 9.8 [9.3, 10.2] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.2 [10.8, 11.8] | n/a | 11.3 [10.9, 11.8] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 20.6 [20.0, 21.6] | n/a | 9.4 [9.1, 10.0] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 17.1 [16.7, 17.9] | n/a | 9.5 [9.1, 10.3] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 20.6 [20.0, 21.6] | n/a | 9.9 [9.1, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.7 [16.1, 17.5] | n/a | 9.8 [9.4, 10.2] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.9 [19.6, 22.2] | n/a | 9.4 [9.0, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.3 [18.5, 19.8] | n/a | 21.6 [20.9, 22.3] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.3 [18.8, 19.9] | n/a | 21.6 [20.5, 22.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 88.0 [82.1, 97.5] | n/a | 104.1 [98.2, 113.1] | n/a | 40.4 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 93.1 [87.9, 97.5] | n/a | 86.9 [81.9, 94.4] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.1 [12.7, 16.0] | n/a | 14.8 [13.0, 17.0] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 96.9 [72.7, 127.3] | n/a | 148.6 [127.5, 196.9] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 91.1 [86.2, 95.9] | n/a | 87.3 [84.2, 91.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 94.5 [82.9, 100.5] | n/a | 104.1 [89.0, 112.4] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 14.6 [12.3, 17.3] | n/a | 15.6 [12.6, 18.1] | n/a | 40.4 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 88.0 [61.0, 125.9] | n/a | 28.3 [24.0, 32.2] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 94.6 [86.7, 99.9] | n/a | 95.5 [90.3, 103.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 89.2 [81.5, 96.4] | n/a | 97.9 [93.7, 103.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 97.7 [70.5, 124.2] | n/a | 27.9 [24.2, 33.5] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| iperf3 (reference) | 30/30 | payload | 49.5 [47.6, 51.9] | n/a | 51.8 [49.1, 55.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 96.8 [82.3, 111.3] | n/a | 37.3 [34.5, 41.7] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 58.6 [50.6, 63.6] | n/a | 48.9 [45.3, 52.6] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 142.5 [124.3, 163.5] | n/a | 36.8 [32.8, 39.1] | n/a | 41.5 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 92.5 [83.8, 106.8] | n/a | 52.3 [49.2, 68.9] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 127.5 [114.8, 155.0] | n/a | 37.1 [33.6, 41.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.1 [10.6, 13.8] | n/a | 12.8 [11.2, 14.4] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 104.0 [90.4, 118.5] | n/a | 60.9 [46.5, 76.4] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 139.0 [109.5, 165.0] | n/a | 37.2 [35.8, 42.0] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 76.2 [72.0, 81.5] | n/a | 94.7 [89.8, 102.2] | n/a | 40.5 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.3 [72.9, 82.3] | n/a | 93.4 [85.6, 101.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 12.1 [10.3, 13.1] | n/a | 14.8 [11.6, 18.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 271.8 [263.5, 278.6] | n/a | 263.2 [254.3, 267.8] | n/a | 160.5 (160.2) | 160.3 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 281.8 [278.1, 285.2] | n/a | 282.8 [279.8, 285.7] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 277.3 [272.6, 279.8] | n/a | 280.4 [278.0, 283.5] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 272.6 [261.2, 282.8] | n/a | 266.6 [261.9, 268.5] | n/a | 161.0 (160.2) | 161.5 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 271.3 [257.1, 278.2] | n/a | 256.0 [249.9, 257.4] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 273.4 [260.6, 279.2] | n/a | 256.0 [253.5, 258.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 218.9 [201.0, 230.4] | n/a | 213.3 [202.5, 230.7] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 269.0 [265.3, 272.0] | n/a | 236.0 [232.0, 240.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 225.0 [219.3, 233.8] | n/a | 122.8 [122.0, 123.1] | n/a | 160.2 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 274.0 [271.0, 277.8] | n/a | 237.0 [227.3, 243.0] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 271.0 [269.0, 272.8] | n/a | 231.5 [222.8, 237.3] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 272.5 [267.0, 278.0] | n/a | 232.0 [226.3, 238.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 269.0 [266.0, 273.0] | n/a | 233.0 [229.0, 241.5] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 275.0 [271.3, 278.0] | n/a | 230.0 [220.3, 237.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 271.0 [269.3, 273.4] | n/a | 275.9 [273.1, 278.1] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 270.6 [267.6, 274.3] | n/a | 275.0 [269.8, 276.4] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.7, 80.8] | n/a | 20.4 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.9] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.3 [80.7, 81.4] | n/a | 21.0 (20.1) | 22.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.1 [80.7, 81.4] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.7, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.2 [75.1, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 70.9 [70.1, 71.4] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.8, 69.3] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.4] | n/a | 69.9 [69.8, 71.0] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.5 [71.7, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.1 [79.9, 80.4] | n/a | 70.0 [69.8, 70.4] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 71.3 [71.0, 72.5] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 70.0 [69.9, 70.6] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 81.0 [80.8, 81.4] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.2 [80.1, 80.3] | n/a | 81.3 [80.5, 82.3] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 955.5 [953.8, 956.3] | -0.1 % | 943.1 [922.9, 955.7] | -1.4 % | 20.4 (20.1) | 21.6 (n/a) | 26.9 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 949.6 [944.4, 953.2] | -0.7 % | 956.2 [955.1, 956.8] | -0.0 % | 21.0 (20.1) | 38.5 (n/a) | 26.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.4 [949.4, 955.2] | -0.2 % | 948.5 [931.0, 955.7] | -0.8 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 952.7 [949.8, 954.2] | -0.4 % | 955.9 [955.2, 956.5] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.3 [955.7, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [952.3, 956.0] | -0.3 % | 920.0 [910.0, 926.8] | -3.8 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 935.5 [907.8, 945.8] | -2.2 % | 891.0 [871.0, 901.5] | -6.8 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.0 [949.5, 953.1] | -0.6 % | 924.9 [917.5, 928.2] | -3.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.7 [945.8, 954.7] | -0.5 % | 921.5 [914.9, 923.4] | -3.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.3, 382.7] | -0.0 % | 20.3 (20.1) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.6 [382.5, 382.8] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.6 [382.5, 382.9] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.3, 382.5] | -0.0 % | 382.6 [382.5, 382.9] | +0.0 % | 21.0 (20.1) | 22.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 383.0] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.6 [382.4, 383.2] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.5 [382.5, 382.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 18400.7 [13310.9, 26036.2] | 7306.1 [5543.6, 12983.1] | 0.06 | 17 | 1.21 |
| Graphite Meter Terminal | 30/30 | 60425.0 [45587.5, 87697.5] | 97415.0 [75587.5, 170750.0] | 0.10 | 18 | 0.15 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16165.0 [14582.5, 19115.0] | 17010.0 [16575.0, 18287.5] | 0.43 | 9 | 0.39 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7830.0 [7665.0, 8790.0] | 7925.0 [7322.5, 8665.0] | 0.94 | 10 | 0.91 |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | 60045.0 [44107.5, 87802.5] | 94720.0 [76790.0, 171950.0] | 0.10 | 17 | 0.15 |
| Graphite Meter Browser, firefox | 30/30 | 6076.3 [4859.0, 7271.1] | 8121.9 [6442.4, 16663.6] | 0.14 | 16 | 2.08 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 18785.9 [13505.1, 25596.6] | 7484.9 [5853.8, 13010.3] | 0.06 | 17 | 1.15 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6431.2 [5154.4, 8017.2] | 8550.6 [6903.5, 17929.2] | 0.14 | 16 | 1.88 |
| iperf3 (reference) | 30/30 | 40651.8 [27273.1, 62573.6] | 73326.2 [43415.8, 91930.8] | 0.14 | 22 | 0.19 |
| LibreSpeed, chrome | 30/30 | 12359.0 [10267.8, 15712.8] | 5312.5 [4121.3, 10663.5] | 0.29 | 80 | 1.69 |
| LibreSpeed CLI | 30/30 | 47499.8 [28313.3, 48826.0] | 24670.8 [17913.2, 25735.3] | 0.21 | 69 | 0.30 |
| LibreSpeed, firefox | 30/30 | 2329.0 [2030.8, 3125.3] | 5731.5 [4564.3, 7573.0] | 0.28 | 85 | 3.67 |
| LibreSpeed Go backend, chrome | 30/30 | 12206.0 [10186.3, 15679.8] | 5324.0 [4137.5, 10762.8] | 0.30 | 49 | 1.70 |
| LibreSpeed Go backend, firefox | 30/30 | 2515.0 [2092.8, 3053.0] | 5943.5 [4545.8, 7828.8] | 0.28 | 52 | 3.56 |
| LibreSpeed Rust backend, chrome | 30/30 | 12893.5 [10002.8, 15019.0] | 5275.0 [4061.3, 10727.8] | 0.23 | 22 | 1.64 |
| LibreSpeed Rust backend, firefox | 30/30 | 2424.5 [2089.0, 3064.0] | 5943.5 [4647.8, 7589.5] | 0.21 | 26 | 3.41 |
| OpenSpeedTest, chrome | 30/30 | 11211.0 [9262.8, 14944.6] | 5529.9 [4217.6, 11355.8] | 0.17 | 24 | 1.70 |
| OpenSpeedTest, firefox | 28/30 | 3319.0 [2557.4, 5304.1] | 5892.6 [5167.3, 8356.4] | 0.21 | 22 | 3.59 |
