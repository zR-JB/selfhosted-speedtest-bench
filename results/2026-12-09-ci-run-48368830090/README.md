# GitHub runner benchmark, 09.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 2cdf6eda1755cff88d3fe0672edd81a4a31d539f](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/2cdf6eda1755cff88d3fe0672edd81a4a31d539f) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/48368830090)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-09-ci-run-48195806173)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 48368830090 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 48368830090 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.10 |
| Graphite Meter without loaded latency | 0.14.10 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.10 |
| Graphite Meter Terminal without loaded latency | 0.14.10 |
| LibreSpeed CLI | 1.0.15 |
| Chrome | 159.0.8154.59 |
| Firefox | 162.0 |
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
| Graphite Meter Browser · Chrome | **956.1** / **955.9** | **9.56** / 5.22 | **19.9** / 20.3 |
| Graphite Meter without loaded latency · Chrome | 955.4 / **955.9** | **9.56** / **5.52** | 19.3 / 20.0 |
| LibreSpeed · Chrome | 954.5 / 944.5 | 9.53 / 4.01 | 17.0 / 9.7 |
| LibreSpeed Go backend · Chrome | 954.5 / 949.5 | 9.54 / 4.12 | 17.2 / 9.4 |
| LibreSpeed Rust backend · Chrome | 953.5 / 951.0 | 9.53 / 3.98 | 17.3 / 9.6 |
| OpenSpeedTest · Chrome | 951.0 / 952.6 | **9.56** / 4.13 | 19.4 / **21.6** |
| Graphite Meter Terminal | **956.8** / **956.5** | **9.56** / **9.56** | 19.4 / 19.5 |
| Graphite Meter Terminal without loaded latency | 956.7 / **956.5** | **9.56** / **9.56** | **19.8** / **19.8** |
| LibreSpeed CLI | 938.9 / 870.4 | 9.36 / 8.20 | 11.6 / 11.8 |
| iperf3 (reference) | 956.4 / 956.2 | 9.56 / 9.56 | 13.0 / 12.7 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+1.15 Gbit/s** (middle 50% +0.95 to +1.51). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.22 [4.47, 6.98] (n=15) | -45.4 [-53.3, -27.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 5.52 [4.57, 6.78] (n=15) | -42.2 [-52.2, -29.1] (n=15) |
| LibreSpeed · Chrome | 4.01 [3.48, 5.21] (n=15) | -58.0 [-63.6, -45.5] (n=15) |
| LibreSpeed Go backend · Chrome | 4.12 [3.53, 5.28] (n=15) | -56.9 [-63.1, -44.8] (n=15) |
| LibreSpeed Rust backend · Chrome | 3.98 [3.46, 5.26] (n=15) | -58.4 [-63.8, -45.0] (n=15) |
| OpenSpeedTest · Chrome | 4.13 [3.59, 5.46] (n=15) | -56.8 [-62.5, -42.9] (n=15) |
| Graphite Meter Browser · Firefox | 6.37 [5.52, 9.06] (n=15) | -33.4 [-42.3, -5.3] (n=15) |
| Graphite Meter without loaded latency · Firefox | 6.60 [5.90, 9.25] (n=15) | -31.0 [-38.4, -3.3] (n=15) |
| LibreSpeed · Firefox | 5.63 [4.33, 6.19] (n=15) | -41.1 [-54.7, -35.3] (n=15) |
| LibreSpeed Go backend · Firefox | 5.48 [4.24, 5.87] (n=15) | -42.7 [-55.7, -38.6] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.46 [4.15, 5.92] (n=15) | -42.9 [-56.6, -38.1] (n=15) |
| OpenSpeedTest · Firefox | 6.20 [4.78, 6.42] (n=15) | -35.2 [-50.0, -32.8] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.20 [8.10, 8.24] (n=15) | -14.2 [-15.3, -13.8] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.0 minutes apart (maximum 9.6).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **0.0** [-0.2, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.2, -0.1] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed · Chrome | -0.2 [-0.2, -0.1] (n=15) | -1.2 [-1.8, -1.1] (n=15) |
| LibreSpeed Go backend · Chrome | -0.2 [-0.4, 0.0] (n=15) | -0.7 [-1.0, -0.3] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.3 [-0.4, -0.1] (n=15) | -0.6 [-1.0, -0.3] (n=15) |
| OpenSpeedTest · Chrome | -0.6 [-0.9, -0.1] (n=15) | -0.3 [-0.5, -0.1] (n=15) |
| Graphite Meter Browser · Firefox | -0.9 [-1.2, -0.3] (n=15) | **0.0** [-0.1, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | -0.5 [-1.0, -0.3] (n=15) | -0.1 [-0.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -1.8 [-2.9, -0.4] (n=15) | -3.3 [-3.7, -2.9] (n=15) |
| LibreSpeed Go backend · Firefox | -2.0 [-2.8, -0.3] (n=15) | -3.3 [-4.1, -2.8] (n=15) |
| LibreSpeed Rust backend · Firefox | -2.2 [-4.0, -0.7] (n=15) | -3.5 [-4.5, -3.1] (n=15) |
| OpenSpeedTest · Firefox | **-0.2** [-0.6, -0.1] (n=15) | -0.7 [-1.0, -0.4] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| LibreSpeed CLI | -1.8 [-2.5, -1.4] (n=15) | -9.0 [-9.1, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | **19.2** / 7.9 | 27.5 / 14.2 | 1.19 |
| Graphite Meter without loaded latency · Chrome | 18.7 / **8.1** | 27.6 / 14.8 | 1.12 |
| LibreSpeed · Chrome | 13.8 / 5.6 | 17.2 / 11.3 | 1.52 |
| LibreSpeed Go backend · Chrome | 13.9 / 5.6 | 17.2 / 11.1 | 1.49 |
| LibreSpeed Rust backend · Chrome | 14.0 / 5.7 | 16.3 / 11.2 | 1.50 |
| OpenSpeedTest · Chrome | 12.9 / 6.0 | 16.8 / 11.8 | 1.52 |
| Graphite Meter Browser · Firefox | 6.1 / 8.2 | 7.6 / 18.3 | 2.09 |
| Graphite Meter without loaded latency · Firefox | **6.8** / **8.8** | 8.5 / 18.9 | 1.79 |
| LibreSpeed · Firefox | 2.5 / 6.2 | 3.4 / 8.7 | 3.43 |
| LibreSpeed Go backend · Firefox | 2.5 / 6.2 | 3.5 / 8.6 | 3.38 |
| LibreSpeed Rust backend · Firefox | 2.5 / 6.2 | 3.4 / 8.7 | 3.45 |
| OpenSpeedTest · Firefox | 4.0 / 7.0 | 6.0 / 9.2 | 2.96 |
| Graphite Meter Terminal | 61.0 / **100.5** | 88.9 / 174.7 | 0.15 |
| Graphite Meter Terminal without loaded latency | **61.1** / 99.2 | 89.4 / 174.2 | 0.15 |
| LibreSpeed CLI | 48.4 / 25.7 | 52.6 / 27.4 | 0.30 |
| iperf3 (reference) | 42.1 / 77.4 | 64.2 / 97.8 | 0.18 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 7/7 on AWS-kernel VMs, 8/8 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 2 | 54.9 | 54.9 | 15.7 | 44.6 | 2/2 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 3 | 94.4 | 95.3 | 23.7 | 72.7 | 3/3 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 2 | 75.3 | 74.9 | 18.2 | 43.3 | 2/2 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 78.8 | 78.7 | 23.4 | 57.1 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 7 | 171.3 | 171.1 | 26.2 | 92.7 | 7/7 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **5.3 / 4.8 s** (Chrome) and **6.4 / 6.6 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.7 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.6 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.1 / 955.9 | 0.291 | 0.351 | **22.5** |
| Graphite Meter without loaded latency · Chrome | 955.4 / 955.9 | 0.312 | **0.340** | 23.1 |
| LibreSpeed · Chrome | 954.5 / 944.5 | 0.526 | 6.323 | 78.1 |
| LibreSpeed Go backend · Chrome | 954.5 / 949.5 | 0.443 | 5.785 | 48.1 |
| LibreSpeed Rust backend · Chrome | 953.5 / 951.0 | 0.396 | 4.154 | 22.6 |
| OpenSpeedTest · Chrome | 951.0 / 952.6 | **0.174** | 3.955 | 29.5 |
| Graphite Meter Terminal | 956.8 / 956.5 | **0.147** | 0.200 | 24.2 |
| Graphite Meter Terminal without loaded latency | 956.7 / 956.5 | 0.169 | **0.190** | **24.0** |
| LibreSpeed CLI | 938.9 / 870.4 | 0.365 | 2.456 | 66.6 |
| iperf3 (reference) | 956.4 / 956.2 | 0.207 | 5.617 | 19.2 |
| Graphite Meter Browser · Firefox | 947.8 / 956.0 | 0.346 | 0.529 | 23.7 |
| Graphite Meter without loaded latency · Firefox | 951.8 / 955.7 | 0.316 | **0.501** | **23.5** |
| LibreSpeed · Firefox | 939.5 / 925.0 | 0.557 | 6.029 | 83.6 |
| LibreSpeed Go backend · Firefox | 937.0 / 924.5 | 0.541 | 5.646 | 52.0 |
| LibreSpeed Rust backend · Firefox | 935.0 / 923.0 | 0.460 | 4.187 | 26.3 |
| OpenSpeedTest · Firefox | 954.5 / 949.0 | **0.197** | 4.545 | 29.3 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.3 / 4.8 | 0.19 | 0.21 | 0.40 |
| Graphite Meter without loaded latency · Chrome | 5.3 / 4.8 | 0.22 | 0.23 | 0.42 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.45 | 6.43 | 6.98 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.5 | 0.38 | 6.02 | 6.43 |
| LibreSpeed Rust backend · Chrome | 7.0 / 8.6 | 0.33 | 4.27 | 4.62 |
| OpenSpeedTest · Chrome | 14.7 / 12.4 | 0.32 | 6.04 | 6.34 |
| Graphite Meter Terminal | 11.4 / 11.6 | 0.20 | 0.28 | 0.51 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.5 | 0.23 | 0.27 | 0.51 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.70 | 4.42 | 5.17 |
| iperf3 (reference) | 12.1 / 12.2 | 0.31 | 8.52 | 8.93 |
| Graphite Meter Browser · Firefox | 6.4 / 6.6 | 0.24 | 0.37 | 0.63 |
| Graphite Meter without loaded latency · Firefox | 5.9 / 5.0 | 0.21 | 0.28 | 0.55 |
| LibreSpeed · Firefox | 6.8 / 8.1 | 0.45 | 5.77 | 6.22 |
| LibreSpeed Go backend · Firefox | 6.8 / 8.2 | 0.44 | 5.42 | 5.94 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.2 | 0.38 | 3.98 | 4.36 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.36 | 6.84 | 7.18 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.6 [-1.2, 0.0] (n=15) | +0.2 [-0.5, +0.9] (n=15) | +0.010 [-0.010, +0.053] (n=15) | +0.007 [-0.020, +0.033] (n=15) | +0.02 [-0.05, +0.07] (n=15) |
| 1 Gbit/s | Firefox | +2.2 [-0.3, +4.4] (n=15) | -0.4 [-0.8, -0.1] (n=15) | -0.022 [-0.066, +0.020] (n=15) | -0.023 [-0.046, +0.015] (n=15) | -0.12 [-0.16, -0.05] (n=15) |
| 1 Gbit/s | Terminal | -0.1 [-0.3, +0.2] (n=15) | +0.2 [-0.4, +0.5] (n=15) | -0.003 [-0.007, +0.003] (n=15) | -0.004 [-0.014, +0.008] (n=15) | -0.02 [-0.03, +0.02] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [0.000, 0.000] (n=15) | 0.000 [-0.001, +0.001] (n=15) | -0.05 [-0.07, -0.02] (n=15) |
| Unshaped | Terminal | +85.0 [-847.5, +640.0] (n=15) | -150.0 [-650.0, +387.5] (n=15) | 0.000 [-0.001, +0.004] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.08 [-0.08, -0.06] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.9 | 987.3 | 935.2 [928.3, 943.4] (n=15) | 12/30 |
| Graphite Meter without loaded latency · Chrome | 955.9 | 989.8 | 935.0 [932.4, 943.0] (n=15) | 13/30 |
| LibreSpeed · Chrome | 944.5 | 966.2 | 950.8 [937.7, 955.7] (n=15) | 3/30 |
| LibreSpeed Go backend · Chrome | 949.5 | 966.1 | 954.9 [947.4, 959.3] (n=15) | 8/30 |
| LibreSpeed Rust backend · Chrome | 951.0 | 973.4 | 951.5 [939.0, 957.4] (n=15) | 8/30 |
| OpenSpeedTest · Chrome | 952.6 | 1,004.2 | 968.4 [967.3, 974.9] (n=15) | 9/30 |
| Graphite Meter Browser · Firefox | 956.0 | 998.6 | 940.5 [932.3, 951.9] (n=15) | 14/30 |
| Graphite Meter without loaded latency · Firefox | 955.7 | 1,001.5 | 938.6 [935.0, 947.4] (n=15) | 10/30 |
| LibreSpeed · Firefox | 925.0 | 965.6 | 928.2 [918.9, 934.0] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 924.5 | 965.6 | 925.5 [923.5, 930.5] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 923.0 | 965.0 | 923.1 [910.8, 926.8] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 949.0 | 966.3 | 961.3 [952.7, 968.2] (n=15) | 4/30 |
| Graphite Meter Terminal | 956.5 | 1,026.8 | 977.8 [977.1, 980.4] (n=15) | 19/30 |
| Graphite Meter Terminal without loaded latency | 956.5 | 1,029.0 | 984.1 [983.5, 986.1] (n=15) | 18/30 |
| LibreSpeed CLI | 870.4 | 969.5 | 929.7 [924.6, 938.5] (n=15) | 0/30 |
| iperf3 (reference) | 956.2 | 1,004.7 | 980.3 [979.5, 983.6] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 17/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 18/30 |
| LibreSpeed · Chrome | 29.7 | 30.9 | 29.8 [29.8, 29.9] (n=15) | 28/30 |
| LibreSpeed Go backend · Chrome | 29.0 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 14/30 |
| LibreSpeed Rust backend · Chrome | 28.9 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 15/30 |
| OpenSpeedTest · Chrome | 31.0 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 29/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 19/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 18/30 |
| LibreSpeed · Firefox | 29.1 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 20/30 |
| LibreSpeed Go backend · Firefox | 28.9 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 18/30 |
| LibreSpeed Rust backend · Firefox | 29.0 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 25/30 |
| OpenSpeedTest · Firefox | 30.9 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.5 [29.4, 29.7] (n=15) | 15/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.6 [29.6, 29.7] (n=15) | 19/30 |
| LibreSpeed CLI | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 29/30 |
| iperf3 (reference) | 28.6 | 30.9 | 29.8 [29.8, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.2] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.2, +0.2] (n=15) | -0.1 [-0.2, +0.3] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, +0.2] (n=15) | -0.1 [-0.1, +0.4] (n=15) | +0.4 [+0.3, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+1.3, +1.6] (n=15) | +1.4 [+1.3, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +1.4 [+0.9, +1.4] (n=15) | +0.9 [+0.8, +1.4] (n=15) | +1.3 [+0.8, +1.4] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.8, +1.4] (n=15) | +0.9 [+0.8, +1.3] (n=15) |
| OpenSpeedTest · Firefox | +0.3 [-0.1, +0.4] (n=15) | +0.8 [+0.3, +0.9] (n=15) | +0.8 [+0.4, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 170.0 / 160.2 | 193.2 / 187.9 |
| Graphite Meter without loaded latency · Chrome | — / 166.9 | — / 188.3 |
| Graphite Meter Browser · Firefox | 173.5 / 170.3 | 190.0 / 187.7 |
| Graphite Meter without loaded latency · Firefox | — / 166.7 | — / 187.7 |
| Graphite Meter Terminal | 173.0 / 167.2 | 197.5 / 193.5 |
| Graphite Meter Terminal without loaded latency | — / 167.9 | — / 193.4 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +7.2 [+5.6, +9.4] (n=15) | +4.6 [+3.0, +5.7] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +4.3 [+3.3, +6.0] (n=15) | +4.7 [+2.1, +5.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +4.9 [+4.2, +6.0] (n=15) | +4.1 [+3.6, +5.5] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.10, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.10, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.59, firefox 162.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.2 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.8, 96.0] | +0.3 % | 95.6 [95.6, 95.7] | -0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 95.9] | +0.3 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.7 [95.6, 95.8] | +0.1 % | 20.0 (20.1) | 20.8 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 95.6 [95.5, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.2 [95.9, 96.8] | +0.5 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.9 [91.2, 92.5] | -3.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 96.0 [95.5, 96.3] | +0.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.0 [94.1, 95.3] | -0.6 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.1, 95.5] | -0.4 % | 95.7 [95.1, 96.7] | +0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.3] | -0.4 % | 95.2 [94.5, 96.0] | -0.5 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.2, 95.4] | -0.4 % | 95.9 [95.1, 96.7] | +0.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 96.0 [95.7, 96.6] | +0.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 96.4 [95.8, 97.0] | +0.8 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.2 [955.1, 956.3] | -0.0 % | 956.1 [955.3, 956.4] | -0.0 % | 20.2 (20.1) | 21.1 (n/a) | 20.7 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.6 [956.4, 957.1] | +0.0 % | 956.4 [956.2, 956.6] | -0.0 % | 20.1 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.0, 953.2] | -0.3 % | 953.2 [953.2, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 938.0 [937.9, 938.2] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.6 [956.4, 957.0] | +0.0 % | 956.4 [955.8, 956.9] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 948.2 [944.2, 954.6] | -0.9 % | 955.9 [953.6, 957.4] | -0.1 % | 20.0 (20.1) | 21.0 (n/a) | 20.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.8 [948.9, 951.1] | -0.6 % | 944.3 [939.8, 948.1] | -1.3 % | 20.2 (20.1) | 20.6 (n/a) | 22.6 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 947.2 [946.5, 949.8] | n/a | 816.0 [763.9, 829.6] | n/a | 20.2 (20.1) | 20.5 (n/a) | 22.8 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.5 [954.4, 956.3] | -0.1 % | 956.2 [954.4, 956.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 951.5 [946.6, 954.0] | -0.5 % | 955.4 [954.8, 956.2] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 945.5 [943.5, 952.2] | n/a | 757.3 [712.8, 803.8] | n/a | 20.4 (20.1) | 20.4 (n/a) | 22.7 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | -0.0 % | 956.3 [955.6, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.5 [953.0, 956.0] | -0.2 % | 941.0 [934.3, 947.5] | -1.6 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 940.8 [932.9, 943.5] | -1.6 % | 870.1 [868.0, 871.8] | -9.0 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 941.0 [928.3, 953.0] | -1.6 % | 923.5 [917.8, 928.5] | -3.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.5 [951.3, 956.8] | -0.2 % | 950.0 [941.3, 956.3] | -0.7 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 942.5 [924.8, 951.8] | -1.5 % | 924.5 [921.3, 927.8] | -3.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 943.5 [937.3, 946.8] | -1.3 % | 414.0 [411.0, 416.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 953.5 [952.0, 955.0] | -0.3 % | 949.0 [943.3, 957.3] | -0.8 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 939.5 [917.5, 950.5] | -1.8 % | 923.0 [917.5, 927.8] | -3.5 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.0 [948.5, 955.6] | -0.6 % | 953.8 [948.8, 956.4] | -0.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 953.4 [949.9, 955.0] | -0.3 % | 951.0 [942.5, 953.8] | -0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 949.1 [946.9, 952.3] | -0.8 % | 934.3 [926.4, 939.1] | -2.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.1 [9562.1, 9564.6] | -0.0 % | 5248.7 [4393.5, 6966.6] | -45.1 % | 2.1 (2.1) | 2.8 (n/a) | 3.7 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9520.0, 9530.0] | -0.4 % | 9530.0 [9520.0, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6810.0 [6635.0, 6950.0] | n/a | 6495.0 [6270.0, 7650.0] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 5171.9 [4166.1, 6192.3] | -45.9 % | 6374.2 [5315.8, 9033.1] | -33.4 % | 2.0 (2.1) | 5.5 (n/a) | 28.3 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 7244.1 [5419.8, 7440.6] | -24.3 % | 4237.8 [2865.7, 4782.3] | -55.7 % | 2.1 (2.1) | 2.5 (n/a) | 2.9 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2420.0 [1940.7, 2564.9] | n/a | 1069.7 [801.5, 1581.7] | n/a | 2.1 (2.1) | 2.4 (n/a) | 5.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.4 [9560.4, 9563.7] | -0.0 % | 5533.6 [4518.3, 6801.1] | -42.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5762.4 [4473.9, 6941.2] | -39.7 % | 6629.7 [5708.5, 9267.0] | -30.7 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2407.5 [1968.0, 2521.1] | n/a | 994.6 [734.3, 1236.7] | n/a | 2.2 (2.1) | 2.6 (n/a) | 4.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.4] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9511.5 [9331.0, 9553.5] | -0.5 % | 4061.5 [3362.0, 5198.8] | -57.5 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.3 [9355.0, 9355.6] | -2.2 % | 8202.5 [8118.7, 8244.8] | -14.2 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2724.5 [2151.5, 3325.5] | -71.5 % | 5630.0 [4284.8, 6196.3] | -41.1 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9537.0 [9294.0, 9572.5] | -0.3 % | 4119.0 [3394.3, 5228.0] | -56.9 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2664.0 [2136.5, 3273.0] | -72.1 % | 5470.0 [4265.0, 5847.3] | -42.8 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4381.0 [4055.3, 4420.8] | -54.2 % | 3316.5 [2653.5, 3363.8] | -65.3 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9524.5 [9337.8, 9566.5] | -0.4 % | 4003.5 [3382.3, 5259.0] | -58.1 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2829.0 [2091.8, 3279.5] | -70.4 % | 5460.5 [4157.3, 5917.3] | -42.9 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9556.5 [9445.4, 9568.0] | -0.1 % | 4162.5 [3454.4, 5438.4] | -56.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 4132.1 [2934.8, 5574.3] | -56.8 % | 6116.8 [4808.5, 6438.6] | -36.0 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5689.9 [4521.7, 5857.4] | -40.5 % | 3896.9 [2657.8, 4249.6] | -59.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 171.9 (165.2) | 193.7 (188.5) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 175.5 (169.5) | 199.0 (194.5) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (169.0) | n/a (193.2) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 177.8 (172.6) | 190.0 (186.3) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (166.9) | n/a (188.2) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (171.7) | n/a (187.1) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.3 % | n/a (20.1) | n/a (178.0) | n/a (187.0) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 29.8 [29.3, 30.0] | +3.7 % | 20.3 (20.1) | n/a (162.6) | n/a (185.9) |
| LibreSpeed CLI | 30/30 | payload | 283.5 [282.6, 284.2] | -1.2 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (171.7) | n/a (172.9) |
| LibreSpeed, firefox | 30/30 | payload | 287.0 [285.0, 287.0] | +0.0 % | 29.1 [28.5, 29.4] | +1.4 % | 21.0 (20.1) | n/a (161.7) | n/a (186.6) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [284.3, 287.0] | -0.3 % | 28.6 [28.3, 29.7] | -0.1 % | 20.1 (20.1) | n/a (164.1) | n/a (166.4) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 285.5 [282.0, 286.0] | -0.5 % | 28.9 [28.5, 29.3] | +0.7 % | 21.0 (20.1) | n/a (160.5) | n/a (186.0) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.5 [286.0, 287.0] | -0.1 % | 28.6 [27.9, 29.7] | -0.1 % | 20.1 (20.1) | n/a (158.0) | n/a (169.9) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.0 [28.8, 29.5] | +1.1 % | 21.0 (20.1) | n/a (150.8) | n/a (187.7) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.9 [286.0, 287.6] | -0.0 % | 31.0 [30.1, 31.6] | +8.0 % | 20.0 (20.1) | n/a (157.6) | n/a (197.2) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.6 [285.8, 287.3] | -0.1 % | 31.0 [30.1, 31.4] | +7.9 % | 20.0 (20.1) | n/a (158.0) | n/a (197.0) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.8 [19.3, 20.3] | n/a | 20.3 [19.6, 21.1] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.2 [18.9, 20.0] | n/a | 19.7 [19.0, 20.1] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.9 [18.8, 20.5] | n/a | 19.8 [19.0, 20.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.6 [19.0, 20.1] | n/a | 20.0 [19.6, 20.6] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.5 [18.8, 20.2] | n/a | 20.2 [19.3, 20.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.2 [18.9, 20.1] | n/a | 20.2 [19.6, 20.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.9 [12.6, 13.3] | n/a | 12.7 [12.2, 13.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 17.1 [16.6, 17.5] | n/a | 9.5 [9.3, 10.2] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.5 [10.9, 12.0] | n/a | 11.8 [11.3, 12.8] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.4 [20.4, 22.3] | n/a | 9.5 [8.9, 10.1] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 17.1 [16.5, 17.8] | n/a | 9.4 [9.2, 9.8] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.0 [19.9, 21.9] | n/a | 9.6 [9.1, 10.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.8 [16.4, 17.4] | n/a | 9.5 [8.9, 10.1] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 21.6 [20.1, 22.8] | n/a | 9.5 [9.0, 10.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.6 [18.8, 19.8] | n/a | 21.6 [20.7, 22.7] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.2 [18.4, 19.7] | n/a | 21.8 [20.8, 22.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 86.6 [82.4, 96.1] | n/a | 104.5 [96.4, 109.4] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 90.5 [86.0, 95.6] | n/a | 88.2 [82.7, 91.9] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 13.8 [12.1, 16.3] | n/a | 14.5 [11.9, 16.0] | n/a | 40.3 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 98.7 [68.4, 113.5] | n/a | 154.8 [105.5, 214.3] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 87.7 [81.4, 92.9] | n/a | 86.8 [81.5, 94.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 88.8 [83.2, 96.0] | n/a | 96.8 [89.1, 102.7] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 14.7 [13.0, 19.0] | n/a | 14.0 [12.2, 16.2] | n/a | 40.3 (40.1) | 40.5 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 86.5 [68.2, 132.2] | n/a | 27.7 [23.9, 30.7] | n/a | 40.3 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 87.0 [82.3, 95.2] | n/a | 100.3 [94.6, 109.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 89.0 [83.6, 99.1] | n/a | 99.5 [94.0, 107.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 103.2 [81.3, 140.4] | n/a | 517.7 [515.4, 519.4] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.6 (n/a) |
| iperf3 (reference) | 30/30 | payload | 47.8 [45.4, 51.5] | n/a | 50.8 [46.0, 54.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 102.5 [91.9, 113.5] | n/a | 37.4 [34.2, 40.7] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 56.6 [49.6, 60.1] | n/a | 50.0 [45.3, 52.7] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 144.5 [125.5, 155.0] | n/a | 39.9 [34.2, 42.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 98.5 [86.7, 102.0] | n/a | 66.8 [57.1, 85.0] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 140.0 [129.3, 151.0] | n/a | 38.0 [32.2, 40.9] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 11.8 [10.8, 12.8] | n/a | 12.8 [11.1, 14.5] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 119.0 [91.7, 138.5] | n/a | 54.0 [46.3, 80.9] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 130.5 [121.3, 149.5] | n/a | 37.5 [34.6, 41.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 75.3 [71.4, 80.2] | n/a | 92.9 [88.1, 96.7] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.4 [75.9, 86.6] | n/a | 92.7 [88.1, 95.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.7 [10.7, 12.8] | n/a | 12.8 [10.5, 15.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 274.9 [265.3, 283.2] | n/a | 270.6 [267.1, 273.5] | n/a | 160.3 (160.2) | 160.3 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 282.8 [278.3, 284.5] | n/a | 283.1 [279.8, 284.9] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 274.9 [267.6, 276.8] | n/a | 281.3 [278.2, 282.7] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 271.4 [262.5, 280.8] | n/a | 268.7 [264.7, 271.6] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 259.5 [249.9, 274.6] | n/a | 253.8 [250.3, 257.3] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 265.6 [254.5, 273.3] | n/a | 254.5 [250.5, 257.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 213.7 [201.4, 231.5] | n/a | 203.8 [200.7, 240.3] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 271.0 [266.0, 274.0] | n/a | 239.0 [227.5, 245.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 220.9 [213.8, 225.6] | n/a | 122.6 [121.1, 123.1] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 271.0 [268.3, 275.0] | n/a | 227.0 [220.5, 233.8] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 271.5 [264.0, 276.0] | n/a | 233.0 [224.3, 236.5] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 273.0 [269.0, 276.8] | n/a | 230.0 [224.3, 238.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 270.5 [264.3, 277.0] | n/a | 231.0 [223.8, 236.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 274.5 [270.3, 276.8] | n/a | 225.0 [220.3, 230.3] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 272.8 [269.5, 275.5] | n/a | 275.8 [271.6, 277.7] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 271.3 [266.2, 274.1] | n/a | 275.2 [272.6, 276.7] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.5 [81.4, 81.6] | n/a | 20.4 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.9] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 81.4 [81.3, 81.5] | n/a | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.5 [81.4, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.5 [81.5, 81.6] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.2 [75.0, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.0 [70.0, 71.3] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.4 [69.3, 69.4] | n/a | 68.8 [68.8, 69.3] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.3] | n/a | 69.9 [69.8, 70.7] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 72.6 [72.2, 72.7] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 69.9 [69.8, 70.4] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.6, 77.8] | n/a | 72.2 [71.2, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 69.9 [69.9, 70.3] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 81.3 [80.5, 81.5] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.2 [80.6, 82.3] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.0 [948.1, 956.4] | -0.0 % | 956.0 [948.4, 956.6] | -0.0 % | 20.4 (20.1) | 21.6 (n/a) | 25.6 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 944.9 [936.2, 953.2] | -1.2 % | 955.3 [954.0, 956.4] | -0.1 % | 21.0 (20.1) | 36.5 (n/a) | 32.5 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 952.9 [937.8, 956.0] | -0.4 % | 955.8 [950.5, 956.5] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 948.3 [940.0, 954.2] | -0.8 % | 955.9 [954.8, 956.7] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.3 [956.1, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.0 [953.0, 956.8] | -0.1 % | 912.5 [905.3, 922.5] | -4.6 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 935.5 [918.3, 950.8] | -2.2 % | 890.0 [878.5, 899.0] | -6.9 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.0 [948.5, 953.5] | -0.6 % | 922.9 [918.5, 928.1] | -3.5 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 952.8 [949.5, 954.4] | -0.4 % | 918.7 [910.9, 924.3] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.7 [382.5, 383.1] | +0.0 % | 20.2 (20.1) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.7 [382.5, 382.8] | +0.0 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.8 [382.7, 383.1] | +0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.4, 382.5] | -0.0 % | 382.4 [382.3, 382.5] | -0.0 % | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.4 [382.3, 382.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.3, 382.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 19160.0 [13874.5, 25193.2] | 7900.5 [6015.5, 13427.6] | 0.07 | 13 | 1.19 |
| Graphite Meter Terminal | 30/30 | 61000.0 [41592.5, 87305.0] | 100535.0 [76542.5, 172050.0] | 0.09 | 11 | 0.15 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16925.0 [15020.0, 19820.0] | 17935.0 [16717.5, 19032.5] | 0.41 | 8 | 0.37 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 8520.0 [7742.5, 9380.0] | 7950.0 [7570.0, 9785.0] | 0.88 | 10 | 0.87 |
| Graphite Meter Terminal without loaded latency | 30/30 | 61085.0 [39210.0, 87985.0] | 99245.0 [76605.0, 171250.0] | 0.09 | 13 | 0.15 |
| Graphite Meter Browser, firefox | 30/30 | 6129.2 [4814.7, 7370.4] | 8250.5 [6747.6, 16818.5] | 0.15 | 10 | 2.09 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 19781.4 [14345.8, 25200.7] | 8098.3 [6389.3, 13754.9] | 0.07 | 12 | 1.09 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6824.2 [5037.4, 7996.5] | 8760.5 [7331.7, 17470.3] | 0.14 | 10 | 1.79 |
| iperf3 (reference) | 30/30 | 42641.1 [33247.9, 62090.2] | 77432.6 [48661.0, 92349.4] | 0.13 | 41 | 0.18 |
| LibreSpeed, chrome | 30/30 | 13737.0 [10452.3, 15450.3] | 5614.0 [4380.5, 10751.8] | 0.28 | 80 | 1.52 |
| LibreSpeed CLI | 30/30 | 48215.3 [31562.6, 49095.3] | 24945.8 [19630.9, 26321.8] | 0.21 | 71 | 0.30 |
| LibreSpeed, firefox | 30/30 | 2599.0 [1971.3, 3107.3] | 6283.0 [4656.8, 7566.3] | 0.27 | 84 | 3.41 |
| LibreSpeed Go backend, chrome | 30/30 | 13937.5 [10183.3, 15572.5] | 5630.0 [4379.5, 10736.0] | 0.30 | 49 | 1.49 |
| LibreSpeed Go backend, firefox | 30/30 | 2584.0 [2097.3, 3219.0] | 6268.0 [4716.5, 7588.5] | 0.27 | 52 | 3.38 |
| LibreSpeed Rust backend, chrome | 30/30 | 14021.5 [10281.3, 15111.0] | 5678.5 [4352.0, 10824.8] | 0.23 | 22 | 1.50 |
| LibreSpeed Rust backend, firefox | 30/30 | 2599.0 [2085.5, 3082.3] | 6174.5 [4747.8, 7742.5] | 0.21 | 26 | 3.44 |
| OpenSpeedTest, chrome | 30/30 | 12870.1 [9532.4, 14879.0] | 5950.6 [4507.8, 11346.4] | 0.16 | 24 | 1.52 |
| OpenSpeedTest, firefox | 30/30 | 4056.8 [2905.3, 5691.4] | 7056.1 [5653.6, 8890.8] | 0.21 | 22 | 2.96 |
