# GitHub runner benchmark, 14.12.2026

**5,474/5,474** retained runs completed across **15 runner jobs** (16 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at caa65aa88bf7be541108faf4fdb3f3a94656f861](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/caa65aa88bf7be541108faf4fdb3f3a94656f861) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/49352083662)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-14-ci-run-49261060578)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 49352083662 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 49352083662 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.13 |
| Graphite Meter without loaded latency | 0.14.13 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.13 |
| Graphite Meter Terminal without loaded latency | 0.14.13 |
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
| Graphite Meter Browser · Chrome | 955.2 / 955.5 | **9.56** / 5.01 | 19.0 / 20.6 |
| Graphite Meter without loaded latency · Chrome | 955.2 / **955.7** | **9.56** / **5.37** | **19.6** / 20.3 |
| LibreSpeed · Chrome | **957.0** / 941.5 | 9.48 / 4.16 | 16.8 / 9.5 |
| LibreSpeed Go backend · Chrome | 956.0 / 948.0 | 9.48 / 4.23 | 17.1 / 9.6 |
| LibreSpeed Rust backend · Chrome | 954.5 / 945.0 | 9.48 / 4.10 | 16.8 / 9.7 |
| OpenSpeedTest · Chrome | 952.0 / 946.2 | 9.54 / 4.21 | 19.1 / **22.2** |
| Graphite Meter Terminal | 956.5 / **956.3** | **9.56** / **9.56** | 18.8 / **19.8** |
| Graphite Meter Terminal without loaded latency | **956.6** / 956.2 | **9.56** / **9.56** | **19.1** / 19.5 |
| LibreSpeed CLI | 942.1 / 869.7 | 9.36 / 8.21 | 11.2 / 12.1 |
| iperf3 (reference) | 956.4 / 955.6 | 9.56 / 9.56 | 13.1 / 12.9 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.79 Gbit/s** (middle 50% +0.27 to +1.01). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.01 [3.15, 6.45] (n=15) | -47.7 [-67.1, -32.5] (n=15) |
| Graphite Meter without loaded latency · Chrome | 5.37 [3.46, 6.75] (n=15) | -43.8 [-63.8, -29.4] (n=15) |
| LibreSpeed · Chrome | 4.16 [2.61, 5.24] (n=15) | -56.5 [-72.7, -45.3] (n=15) |
| LibreSpeed Go backend · Chrome | 4.23 [2.64, 5.29] (n=15) | -55.8 [-72.4, -44.7] (n=15) |
| LibreSpeed Rust backend · Chrome | 4.10 [2.60, 5.24] (n=15) | -57.1 [-72.8, -45.2] (n=15) |
| OpenSpeedTest · Chrome | 4.21 [2.76, 5.45] (n=15) | -55.9 [-71.2, -43.0] (n=15) |
| Graphite Meter Browser · Firefox | 5.73 [3.88, 8.74] (n=15) | -40.1 [-59.4, -8.6] (n=15) |
| Graphite Meter without loaded latency · Firefox | 6.02 [4.02, 8.60] (n=15) | -37.1 [-58.0, -10.1] (n=15) |
| LibreSpeed · Firefox | 5.45 [3.56, 5.88] (n=15) | -43.0 [-62.8, -38.6] (n=15) |
| LibreSpeed Go backend · Firefox | 5.35 [3.64, 5.95] (n=15) | -44.1 [-61.9, -37.8] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.13 [3.54, 5.77] (n=15) | -46.4 [-62.9, -39.7] (n=15) |
| OpenSpeedTest · Firefox | 6.17 [4.05, 6.35] (n=15) | -35.5 [-57.7, -33.6] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.21 [7.68, 8.22] (n=15) | -14.2 [-19.6, -14.1] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.4 minutes apart (maximum 10.3).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | -0.1 [-1.9, 0.0] (n=15) | **0.0** [-5.4, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.4, -0.1] (n=15) | **0.0** [-3.2, 0.0] (n=15) |
| LibreSpeed · Chrome | +0.1 [-0.2, +0.1] (n=15) | -1.5 [-5.3, -1.1] (n=15) |
| LibreSpeed Go backend · Chrome | **0.0** [-0.1, 0.0] (n=15) | -0.9 [-2.4, -0.3] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.2 [-0.4, -0.1] (n=15) | -1.0 [-3.0, -0.3] (n=15) |
| OpenSpeedTest · Chrome | -0.5 [-0.8, -0.1] (n=15) | -1.1 [-5.8, -0.6] (n=15) |
| Graphite Meter Browser · Firefox | -1.0 [-4.9, -0.2] (n=15) | **-0.1** [-5.8, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | -0.6 [-3.6, 0.0] (n=15) | **-0.1** [-4.3, 0.0] (n=15) |
| LibreSpeed · Firefox | -3.0 [-5.1, -0.2] (n=15) | -3.6 [-5.9, -2.8] (n=15) |
| LibreSpeed Go backend · Firefox | -3.3 [-5.1, -0.7] (n=15) | -3.2 [-5.4, -2.9] (n=15) |
| LibreSpeed Rust backend · Firefox | -2.2 [-6.3, -0.3] (n=15) | -3.2 [-5.9, -2.8] (n=15) |
| OpenSpeedTest · Firefox | **-0.3** [-2.8, -0.1] (n=15) | -0.8 [-4.2, -0.2] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| LibreSpeed CLI | -1.5 [-1.6, -1.4] (n=15) | -9.0 [-9.2, -8.8] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 18.8 / 7.2 | 30.9 / 13.2 | 1.28 |
| Graphite Meter without loaded latency · Chrome | **19.9** / **7.9** | 33.9 / 14.7 | 1.10 |
| LibreSpeed · Chrome | 13.3 / 5.3 | 16.7 / 11.1 | 1.59 |
| LibreSpeed Go backend · Chrome | 14.0 / 5.6 | 16.5 / 11.1 | 1.50 |
| LibreSpeed Rust backend · Chrome | 13.6 / 5.5 | 16.5 / 11.1 | 1.54 |
| OpenSpeedTest · Chrome | 11.7 / 5.7 | 16.8 / 11.7 | 1.66 |
| Graphite Meter Browser · Firefox | 5.4 / 7.0 | 7.3 / 16.8 | 2.43 |
| Graphite Meter without loaded latency · Firefox | **5.6** / **7.5** | 7.5 / 17.1 | 2.11 |
| LibreSpeed · Firefox | 2.4 / 5.9 | 3.4 / 8.3 | 3.51 |
| LibreSpeed Go backend · Firefox | 2.3 / 6.0 | 3.4 / 8.8 | 3.50 |
| LibreSpeed Rust backend · Firefox | 2.4 / 5.8 | 3.5 / 8.4 | 3.56 |
| OpenSpeedTest · Firefox | 3.9 / 6.9 | 6.0 / 9.4 | 3.02 |
| Graphite Meter Terminal | 43.4 / **98.5** | 86.0 / 242.4 | 0.16 |
| Graphite Meter Terminal without loaded latency | 43.4 / 97.9 | 86.5 / 251.0 | 0.15 |
| LibreSpeed CLI | **48.3** / 24.6 | 51.7 / 26.8 | 0.30 |
| iperf3 (reference) | 42.2 / 76.7 | 63.2 / 97.5 | 0.19 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 6/6 on AWS-kernel VMs, 9/9 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 4 | 64.8 | 66.9 | 15.5 | 43.6 | 4/4 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 2 | 98.9 | 100.5 | 24.9 | 77.4 | 2/2 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 2 | 86.9 | 87.3 | 17.9 | 43.2 | 2/2 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 93.7 | 92.7 | 22.2 | 57.0 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 6 | 233.8 | 237.1 | 26.3 | 94.2 | 6/6 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **6.6 / 6.5 s** (Chrome) and **11.3 / 7.7 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.7 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.4 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 955.2 / 955.5 | 0.267 | 0.319 | 15.8 |
| Graphite Meter without loaded latency · Chrome | 955.2 / 955.7 | 0.267 | **0.300** | **15.5** |
| LibreSpeed · Chrome | 957.0 / 941.5 | 0.579 | 6.325 | 78.1 |
| LibreSpeed Go backend · Chrome | 956.0 / 948.0 | 0.507 | 5.518 | 48.1 |
| LibreSpeed Rust backend · Chrome | 954.5 / 945.0 | 0.411 | 4.167 | 22.6 |
| OpenSpeedTest · Chrome | 952.0 / 946.2 | **0.192** | 3.585 | 29.4 |
| Graphite Meter Terminal | 956.5 / 956.3 | **0.137** | 0.292 | **15.7** |
| Graphite Meter Terminal without loaded latency | 956.6 / 956.2 | 0.139 | **0.267** | 16.0 |
| LibreSpeed CLI | 942.1 / 869.7 | 0.354 | 2.595 | 66.5 |
| iperf3 (reference) | 956.4 / 955.6 | 0.223 | 6.581 | 19.2 |
| Graphite Meter Browser · Firefox | 946.5 / 954.3 | 0.242 | 0.388 | 15.5 |
| Graphite Meter without loaded latency · Firefox | 950.3 / 954.5 | 0.248 | **0.387** | **15.4** |
| LibreSpeed · Firefox | 927.5 / 921.5 | 0.574 | 5.994 | 83.5 |
| LibreSpeed Go backend · Firefox | 925.0 / 925.0 | 0.556 | 5.577 | 51.6 |
| LibreSpeed Rust backend · Firefox | 935.5 / 925.5 | 0.471 | 4.049 | 26.1 |
| OpenSpeedTest · Firefox | 953.2 / 948.4 | **0.217** | 4.385 | 29.4 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.6 / 6.5 | 0.21 | 0.27 | 0.47 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.5 | 0.21 | 0.26 | 0.44 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.49 | 6.44 | 6.90 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.5 | 0.42 | 5.70 | 6.16 |
| LibreSpeed Rust backend · Chrome | 7.0 / 8.6 | 0.35 | 4.29 | 4.66 |
| OpenSpeedTest · Chrome | 14.7 / 12.4 | 0.35 | 5.45 | 5.78 |
| Graphite Meter Terminal | 11.4 / 11.4 | 0.19 | 0.41 | 0.62 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.4 | 0.19 | 0.37 | 0.61 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.69 | 4.56 | 5.34 |
| iperf3 (reference) | 12.1 / 12.2 | 0.34 | 9.86 | 10.35 |
| Graphite Meter Browser · Firefox | 11.3 / 7.7 | 0.24 | 0.34 | 0.58 |
| Graphite Meter without loaded latency · Firefox | 7.0 / 6.5 | 0.23 | 0.30 | 0.55 |
| LibreSpeed · Firefox | 6.8 / 8.2 | 0.47 | 5.72 | 6.25 |
| LibreSpeed Go backend · Firefox | 6.9 / 8.2 | 0.45 | 5.36 | 5.85 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.2 | 0.39 | 3.92 | 4.33 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.40 | 6.70 | 7.12 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | +0.1 [-0.4, +12.9] (n=15) | +0.5 [-0.4, +19.8] (n=15) | -0.016 [-0.034, +0.003] (n=15) | -0.028 [-0.044, +0.011] (n=15) | -0.04 [-0.06, -0.02] (n=15) |
| 1 Gbit/s | Firefox | +4.8 [+1.3, +11.5] (n=15) | +0.6 [-0.4, +11.2] (n=15) | +0.023 [+0.005, +0.067] (n=15) | -0.003 [-0.016, +0.026] (n=15) | -0.02 [-0.06, +0.02] (n=15) |
| 1 Gbit/s | Terminal | +0.2 [-0.1, +0.6] (n=15) | +0.1 [-0.4, +0.3] (n=15) | -0.004 [-0.010, +0.003] (n=15) | -0.005 [-0.017, +0.008] (n=15) | -0.03 [-0.04, +0.03] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | +0.002 [-0.003, +0.005] (n=15) | -0.001 [-0.002, +0.001] (n=15) | -0.01 [-0.11, +0.01] (n=15) |
| Unshaped | Terminal | +225.0 [-527.5, +445.0] (n=15) | +1,845.0 [-365.0, +3,845.0] (n=15) | 0.000 [-0.001, +0.003] (n=15) | -0.001 [-0.003, 0.000] (n=15) | -0.08 [-0.09, -0.07] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.5 | 966.2 | 947.4 [911.6, 951.0] (n=15) | 9/30 |
| Graphite Meter without loaded latency · Chrome | 955.7 | 969.1 | 948.7 [929.7, 952.5] (n=15) | 8/30 |
| LibreSpeed · Chrome | 941.5 | 967.0 | 949.5 [913.6, 954.6] (n=15) | 0/30 |
| LibreSpeed Go backend · Chrome | 948.0 | 965.3 | 953.7 [939.6, 957.9] (n=15) | 4/30 |
| LibreSpeed Rust backend · Chrome | 945.0 | 965.1 | 947.9 [925.8, 955.0] (n=15) | 9/30 |
| OpenSpeedTest · Chrome | 946.2 | 963.3 | 967.4 [920.7, 975.9] (n=15) | 1/30 |
| Graphite Meter Browser · Firefox | 954.3 | 968.1 | 949.6 [907.8, 953.3] (n=15) | 8/30 |
| Graphite Meter without loaded latency · Firefox | 954.5 | 968.2 | 947.0 [918.9, 954.1] (n=15) | 7/30 |
| LibreSpeed · Firefox | 921.5 | 964.4 | 932.6 [901.6, 934.5] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 925.0 | 963.8 | 924.6 [900.4, 931.5] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 925.5 | 964.0 | 922.8 [894.9, 929.0] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 948.4 | 965.5 | 951.1 [921.4, 967.7] (n=15) | 4/30 |
| Graphite Meter Terminal | 956.3 | 987.4 | 976.9 [975.7, 978.2] (n=15) | 16/30 |
| Graphite Meter Terminal without loaded latency | 956.2 | 976.0 | 981.7 [979.1, 982.6] (n=15) | 19/30 |
| LibreSpeed CLI | 869.7 | 965.6 | 937.9 [928.8, 941.2] (n=15) | 0/30 |
| iperf3 (reference) | 955.6 | 977.7 | 979.9 [979.1, 980.9] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 14/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 17/30 |
| LibreSpeed · Chrome | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 25/30 |
| LibreSpeed Go backend · Chrome | 28.6 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 17/30 |
| LibreSpeed Rust backend · Chrome | 28.6 | 30.9 | 29.8 [29.8, 29.9] (n=15) | 14/30 |
| OpenSpeedTest · Chrome | 30.8 | 30.8 | 29.7 [29.7, 29.8] (n=15) | 29/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 17/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 17/30 |
| LibreSpeed · Firefox | 29.1 | 30.8 | 29.8 [29.8, 29.8] (n=15) | 22/30 |
| LibreSpeed Go backend · Firefox | 29.4 | 30.8 | 29.8 [29.7, 29.9] (n=15) | 27/30 |
| LibreSpeed Rust backend · Firefox | 28.9 | 30.8 | 29.8 [29.7, 29.8] (n=15) | 24/30 |
| OpenSpeedTest · Firefox | 30.7 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.4 [29.3, 29.4] (n=15) | 15/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 18/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 29/30 |
| iperf3 (reference) | 28.7 | 30.8 | 29.8 [29.8, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.1 [+0.1, +0.1] (n=15) | +0.2 [+0.2, +0.3] (n=15) | +0.1 [+0.1, +0.2] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.2, +0.2] (n=15) | +0.2 [+0.1, +0.2] (n=15) | -0.1 [-0.1, +0.3] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | +0.4 [-0.1, +0.9] (n=15) | +0.4 [-0.1, +0.9] (n=15) | +0.4 [+0.1, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | +0.4 [+0.1, +1.0] (n=15) | -0.1 [-0.1, +0.3] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+0.9, +1.9] (n=15) | +1.4 [+1.1, +1.6] (n=15) | +1.8 [+1.4, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.4] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.3] (n=15) | +0.9 [+0.9, +1.3] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.1, +0.4] (n=15) | +0.9 [+0.4, +0.9] (n=15) | +0.8 [+0.8, +0.9] (n=15) |
| Graphite Meter Terminal | 0.0 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 143.6 / 134.8 | 190.9 / 188.1 |
| Graphite Meter without loaded latency · Chrome | — / 140.2 | — / 186.7 |
| Graphite Meter Browser · Firefox | 155.5 / 130.4 | 193.0 / 186.8 |
| Graphite Meter without loaded latency · Firefox | — / 139.8 | — / 187.0 |
| Graphite Meter Terminal | 181.5 / 173.3 | 199.5 / 196.1 |
| Graphite Meter Terminal without loaded latency | — / 178.3 | — / 195.2 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +10.5 [+8.2, +11.1] (n=15) | +3.3 [+1.9, +4.4] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +21.9 [+16.3, +27.8] (n=15) | +5.4 [+3.6, +7.2] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +5.9 [+5.2, +6.9] (n=15) | +3.8 [+2.7, +4.0] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 16 left out from blocks on a busy host. Hosts: AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.13, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.13, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.59, firefox 162.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.2 (20.1) | 20.7 (n/a) | 20.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.8, 96.0] | +0.2 % | 95.9 [95.8, 95.9] | +0.2 % | 20.1 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 95.9] | +0.2 % | 95.9 [95.8, 95.9] | +0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.0 (20.1) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.5, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.3 [95.9, 96.9] | +0.6 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.8 [91.4, 93.0] | -4.0 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.8 [95.3, 96.6] | +0.2 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.5] | -0.4 % | 95.5 [94.7, 96.1] | -0.1 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.6 [95.2, 96.4] | -0.0 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.4 [94.7, 95.9] | -0.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.2, 95.6] | -0.3 % | 95.2 [94.9, 95.8] | -0.5 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 95.7 [95.3, 96.5] | +0.0 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.5, 95.7] | +0.1 % | 96.5 [95.9, 97.0] | +0.9 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 955.5 [936.1, 956.1] | -0.1 % | 955.7 [885.2, 956.3] | -0.1 % | 20.2 (20.1) | 24.0 (n/a) | 21.1 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.5 [956.3, 956.7] | +0.0 % | 956.3 [955.5, 956.4] | -0.0 % | 20.1 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [951.8, 953.2] | -0.3 % | 953.2 [953.1, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.2, 949.3] | n/a | 948.8 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.6 [956.4, 957.3] | +0.0 % | 956.3 [955.8, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 945.9 [906.4, 954.8] | -1.1 % | 955.1 [881.7, 956.0] | -0.1 % | 20.0 (20.1) | 38.3 (n/a) | 23.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.4 [945.5, 950.8] | -0.6 % | 929.2 [881.4, 941.5] | -2.8 % | 20.2 (20.1) | 21.1 (n/a) | 23.8 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 949.6 [846.4, 951.2] | n/a | 762.8 [528.4, 829.2] | n/a | 20.2 (20.1) | 20.7 (n/a) | 23.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.7 [952.7, 955.8] | -0.2 % | 955.6 [911.7, 956.3] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 948.5 [921.5, 955.9] | -0.8 % | 954.4 [900.4, 955.4] | -0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 944.8 [854.9, 947.0] | n/a | 723.3 [487.7, 742.5] | n/a | 20.4 (20.1) | 20.9 (n/a) | 23.2 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.2 [955.1, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 956.0 [954.0, 958.0] | -0.0 % | 942.5 [892.3, 947.0] | -1.5 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 943.3 [940.1, 944.0] | -1.4 % | 869.9 [866.0, 871.8] | -9.0 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 929.5 [905.0, 950.8] | -2.8 % | 920.5 [899.0, 929.8] | -3.8 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 956.0 [954.0, 957.8] | -0.0 % | 951.0 [940.3, 954.8] | -0.6 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 937.0 [911.5, 949.8] | -2.0 % | 924.0 [896.8, 931.8] | -3.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 945.0 [917.0, 946.8] | -1.2 % | 414.0 [411.0, 414.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [952.3, 956.0] | -0.3 % | 947.0 [920.8, 957.0] | -1.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 938.0 [895.8, 953.5] | -1.9 % | 925.5 [894.5, 928.8] | -3.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.5 [949.0, 954.7] | -0.5 % | 945.3 [883.0, 950.3] | -1.2 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 952.9 [928.5, 955.9] | -0.4 % | 952.1 [902.1, 954.0] | -0.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 947.3 [941.3, 950.6] | -1.0 % | 934.9 [879.0, 938.1] | -2.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9560.8 [9558.2, 9564.9] | -0.0 % | 5006.4 [2833.2, 6457.4] | -47.7 % | 2.1 (2.1) | 3.5 (n/a) | 4.2 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [8165.0, 9530.0] | -0.4 % | 9530.0 [8467.5, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6440.0 [5077.5, 6927.5] | n/a | 6415.0 [5615.0, 7610.0] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 5209.5 [3627.6, 6394.8] | -45.5 % | 5728.5 [3543.9, 8742.2] | -40.1 % | 2.0 (2.1) | 24.0 (n/a) | 21.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6656.3 [3605.0, 7038.1] | -30.4 % | 3692.0 [1648.0, 4337.7] | -61.4 % | 2.1 (2.1) | 3.0 (n/a) | 3.6 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2309.9 [1321.0, 2413.8] | n/a | 832.3 [540.0, 1528.4] | n/a | 2.1 (2.1) | 2.7 (n/a) | 6.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9561.2 [9558.9, 9562.6] | -0.0 % | 5348.1 [3139.2, 6748.3] | -44.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5039.1 [3570.3, 6285.2] | -47.3 % | 5977.0 [3705.2, 8599.9] | -37.5 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2306.2 [1325.0, 2370.9] | n/a | 747.4 [492.4, 1124.1] | n/a | 2.3 (2.1) | 2.8 (n/a) | 4.3 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.2 [9564.1, 9564.3] | +0.0 % | 9564.2 [9564.1, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9431.0 [8436.3, 9557.0] | -1.4 % | 4155.5 [2349.8, 5227.0] | -56.6 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.4 [9354.9, 9356.2] | -2.2 % | 8187.9 [7644.3, 8235.6] | -14.4 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2509.0 [1745.5, 3170.3] | -73.8 % | 5414.5 [3433.0, 5777.5] | -43.4 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9452.0 [8388.3, 9546.3] | -1.2 % | 4178.0 [2384.0, 5282.5] | -56.3 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2555.0 [1738.3, 3133.0] | -73.3 % | 5245.0 [3527.3, 5928.5] | -45.2 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4159.0 [3840.0, 4390.5] | -56.5 % | 3302.0 [1879.0, 3367.3] | -65.5 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9455.5 [8345.3, 9545.0] | -1.1 % | 4079.5 [2346.8, 5259.0] | -57.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2533.0 [1857.0, 3171.5] | -73.5 % | 5128.5 [3363.3, 5798.5] | -46.4 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9534.4 [8661.9, 9558.5] | -0.3 % | 4159.1 [2501.2, 5461.5] | -56.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 3892.7 [2355.4, 5561.9] | -59.3 % | 6072.6 [3847.3, 6387.2] | -36.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5622.0 [4093.7, 5835.8] | -41.2 % | 3758.6 [1821.2, 4215.9] | -60.7 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 146.3 (136.6) | 191.6 (188.0) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | 20.1 (20.1) | 181.5 (174.4) | 199.5 (196.2) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (175.8) | n/a (195.3) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 157.5 (135.2) | 192.5 (186.6) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (140.8) | n/a (186.3) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.8, 286.9] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (136.6) | n/a (187.3) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.2 % | n/a (20.1) | n/a (176.9) | n/a (187.3) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [284.0, 286.8] | -0.3 % | 29.4 [29.0, 30.0] | +2.5 % | 20.3 (20.1) | n/a (162.3) | n/a (186.1) |
| LibreSpeed CLI | 30/30 | payload | 283.4 [282.8, 283.7] | -1.2 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (173.6) | n/a (172.7) |
| LibreSpeed, firefox | 30/30 | payload | 285.0 [283.3, 286.0] | -0.7 % | 29.1 [28.7, 29.4] | +1.6 % | 21.0 (20.1) | n/a (162.3) | n/a (186.9) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [284.0, 287.0] | -0.3 % | 28.9 [27.9, 29.7] | +0.5 % | 20.1 (20.1) | n/a (164.0) | n/a (167.0) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 286.0 [283.3, 287.0] | -0.3 % | 29.3 [29.3, 29.5] | +2.1 % | 21.0 (20.1) | n/a (158.6) | n/a (186.1) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 28.4 [28.0, 29.1] | -1.2 % | 20.1 (20.1) | n/a (157.3) | n/a (169.9) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 29.0 [28.8, 29.3] | +1.1 % | 21.0 (20.1) | n/a (153.6) | n/a (188.1) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.7 [285.5, 287.2] | -0.1 % | 31.1 [29.8, 31.5] | +8.4 % | 20.0 (20.1) | n/a (159.5) | n/a (196.1) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.6 [286.0, 287.6] | -0.1 % | 31.1 [29.9, 31.6] | +8.2 % | 20.0 (20.1) | n/a (164.6) | n/a (196.2) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 29/29 | payload | 19.1 [18.3, 20.0] | n/a | 20.3 [19.4, 21.3] | n/a | 40.4 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 29/29 | payload | 18.8 [18.1, 19.5] | n/a | 19.7 [19.1, 20.4] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 29/29 | payload | 18.9 [18.3, 19.5] | n/a | 19.9 [19.2, 20.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 29/29 | payload | 19.5 [19.0, 20.0] | n/a | 20.9 [20.3, 21.3] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 29/29 | payload | 19.3 [18.7, 20.0] | n/a | 20.3 [19.7, 21.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 29/29 | payload | 18.9 [18.4, 19.5] | n/a | 20.5 [19.9, 21.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 29/29 | payload | 13.0 [12.4, 13.6] | n/a | 12.8 [12.5, 13.4] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 29/29 | payload | 16.4 [15.9, 17.4] | n/a | 9.7 [9.0, 10.1] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 29/29 | payload | 11.0 [10.4, 11.9] | n/a | 11.8 [11.3, 12.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 29/29 | payload | 20.9 [20.4, 22.4] | n/a | 9.7 [9.0, 10.1] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 29/29 | payload | 17.0 [16.7, 17.7] | n/a | 9.4 [8.9, 10.0] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 29/29 | payload | 21.1 [19.9, 21.6] | n/a | 9.3 [8.8, 9.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 29/29 | payload | 16.6 [16.3, 17.4] | n/a | 9.8 [9.3, 10.1] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 29/29 | payload | 21.4 [20.3, 22.1] | n/a | 9.4 [9.0, 9.9] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 29/29 | payload | 19.2 [18.6, 20.3] | n/a | 22.3 [21.2, 22.7] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 29/29 | payload | 19.6 [18.4, 20.2] | n/a | 21.8 [20.9, 22.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 83.4 [79.3, 89.7] | n/a | 101.7 [94.1, 110.6] | n/a | 40.2 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 85.1 [77.0, 89.4] | n/a | 83.5 [80.3, 91.2] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.2 [12.7, 16.8] | n/a | 14.0 [11.8, 16.8] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 87.7 [71.9, 142.4] | n/a | 130.8 [95.0, 176.6] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 85.5 [80.1, 88.4] | n/a | 86.6 [81.9, 92.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 88.9 [83.1, 94.2] | n/a | 103.5 [95.9, 112.3] | n/a | 40.0 (40.1) | 42.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.3 [14.3, 18.0] | n/a | 14.3 [11.3, 16.7] | n/a | 40.3 (40.1) | 40.5 (n/a) | 40.5 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 85.1 [70.7, 116.9] | n/a | 28.5 [25.4, 30.4] | n/a | 40.3 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 87.3 [82.4, 91.3] | n/a | 101.0 [94.4, 109.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 86.6 [81.9, 91.8] | n/a | 98.9 [93.6, 105.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 103.3 [80.6, 123.6] | n/a | 505.8 [447.0, 515.8] | n/a | 40.5 (40.1) | 40.4 (n/a) | 41.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 49.6 [46.6, 52.3] | n/a | 50.4 [46.8, 53.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 105.5 [95.2, 122.3] | n/a | 38.0 [35.0, 40.8] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 55.0 [48.5, 62.1] | n/a | 51.6 [49.1, 55.2] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 153.5 [135.3, 177.5] | n/a | 37.8 [34.5, 40.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 105.5 [84.7, 121.3] | n/a | 55.5 [46.2, 69.0] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 139.5 [124.5, 160.8] | n/a | 37.6 [36.1, 41.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 11.9 [11.2, 13.6] | n/a | 12.9 [11.4, 15.2] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 102.5 [92.2, 113.8] | n/a | 57.5 [45.6, 77.5] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 139.0 [124.3, 159.8] | n/a | 37.3 [33.8, 41.6] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 77.8 [73.5, 83.2] | n/a | 95.1 [90.9, 102.3] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 79.5 [73.5, 84.2] | n/a | 92.2 [83.0, 101.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.6 [10.5, 13.1] | n/a | 14.3 [12.4, 16.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 267.4 [259.0, 282.7] | n/a | 273.0 [269.9, 277.4] | n/a | 160.3 (160.2) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 278.8 [274.7, 283.3] | n/a | 276.1 [268.9, 280.5] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 275.9 [268.8, 278.5] | n/a | 275.1 [269.1, 279.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 278.6 [264.8, 281.3] | n/a | 272.2 [265.7, 276.2] | n/a | 160.0 (160.2) | 163.5 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 260.1 [247.9, 275.4] | n/a | 255.6 [251.4, 258.7] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 270.5 [247.0, 275.7] | n/a | 252.3 [248.7, 255.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 221.7 [201.8, 231.1] | n/a | 223.6 [203.9, 242.0] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 269.0 [261.3, 273.0] | n/a | 231.0 [221.3, 243.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 226.2 [215.8, 231.1] | n/a | 122.6 [122.0, 123.1] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 273.0 [270.0, 276.8] | n/a | 236.0 [223.0, 241.8] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 269.5 [264.5, 274.0] | n/a | 225.0 [218.3, 237.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 274.0 [268.0, 276.8] | n/a | 228.5 [222.3, 239.0] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 270.5 [267.0, 273.0] | n/a | 232.5 [227.5, 239.5] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 272.5 [269.0, 278.0] | n/a | 224.0 [217.0, 230.0] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 269.6 [266.3, 272.3] | n/a | 274.9 [272.9, 277.5] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 271.8 [267.7, 275.1] | n/a | 273.9 [270.9, 276.6] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.7 [80.6, 81.1] | n/a | 20.3 (20.1) | 20.8 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.7, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.7 [80.6, 80.8] | n/a | 20.0 (20.1) | 24.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 80.7 [80.6, 81.1] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.8 [80.7, 81.1] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.1 [75.0, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 70.7 [70.0, 71.3] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.4 [69.3, 69.4] | n/a | 69.2 [68.8, 69.4] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.1, 80.3] | n/a | 69.8 [69.8, 69.9] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.5 [72.0, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 69.9 [69.7, 70.6] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.5 [71.5, 72.7] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 69.9 [69.9, 71.0] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.8 [80.5, 81.4] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.0 [80.6, 82.2] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 950.9 [934.0, 955.7] | -0.6 % | 954.6 [854.8, 956.3] | -0.2 % | 20.4 (20.1) | 27.3 (n/a) | 29.3 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 943.6 [933.3, 950.2] | -1.3 % | 955.3 [875.1, 956.6] | -0.1 % | 21.0 (20.1) | 41.0 (n/a) | 32.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 949.8 [937.2, 955.1] | -0.7 % | 953.3 [880.4, 956.1] | -0.3 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 945.0 [934.0, 951.1] | -1.2 % | 955.4 [892.5, 956.3] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.5 [956.4, 956.5] | +0.0 % | 956.3 [955.4, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 952.0 [949.3, 955.8] | -0.5 % | 906.0 [866.5, 918.3] | -5.3 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 931.0 [890.8, 952.8] | -2.7 % | 887.0 [868.8, 900.5] | -7.3 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.8 [949.3, 953.3] | -0.5 % | 920.2 [847.7, 925.8] | -3.8 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.5 [923.8, 953.3] | -0.5 % | 914.8 [886.6, 920.9] | -4.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.6 [382.5, 382.9] | +0.0 % | 20.2 (20.1) | 20.9 (n/a) | 20.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 383.3 [383.0, 383.5] | +0.2 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 383.3 [383.1, 383.6] | +0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.6 [382.4, 382.6] | -0.0 % | 382.5 [382.4, 382.8] | -0.0 % | 20.0 (20.1) | 24.5 (n/a) | 21.5 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.5, 382.9] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.5 [382.3, 382.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.6] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 18486.9 [9279.9, 28072.8] | 7055.2 [3622.3, 11819.1] | 0.09 | 11 | 1.30 |
| Graphite Meter Terminal | 30/30 | 43425.0 [36235.0, 84895.0] | 97365.0 [73385.0, 231725.0] | 0.11 | 16 | 0.16 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16080.0 [12142.5, 19490.0] | 16840.0 [11865.0, 18995.0] | 0.43 | 8 | 0.40 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7815.0 [5672.5, 8872.5] | 7605.0 [6577.5, 8122.5] | 0.96 | 11 | 0.93 |
| Graphite Meter Terminal without loaded latency | 30/30 | 43395.0 [35302.5, 85512.5] | 99255.0 [74647.5, 234225.0] | 0.11 | 16 | 0.15 |
| Graphite Meter Browser, firefox | 30/30 | 5400.1 [3949.7, 6979.2] | 6997.8 [4307.1, 15192.4] | 0.16 | 10 | 2.50 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 19041.7 [9470.2, 28430.8] | 7774.5 [4181.1, 12842.8] | 0.08 | 11 | 1.14 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 5611.4 [3975.0, 6973.3] | 7487.2 [4652.8, 15918.4] | 0.16 | 11 | 2.13 |
| iperf3 (reference) | 30/30 | 42242.2 [30517.9, 61933.5] | 76274.9 [44247.2, 93184.4] | 0.13 | 24 | 0.19 |
| LibreSpeed, chrome | 30/30 | 13180.5 [8802.8, 15195.8] | 5340.0 [3018.8, 10777.5] | 0.29 | 80 | 1.59 |
| LibreSpeed CLI | 30/30 | 47825.5 [27452.3, 49050.1] | 24285.9 [16149.3, 26265.0] | 0.21 | 70 | 0.30 |
| LibreSpeed, firefox | 30/30 | 2402.5 [1698.5, 3032.5] | 5909.5 [3802.0, 7472.8] | 0.27 | 84 | 3.53 |
| LibreSpeed Go backend, chrome | 30/30 | 13973.5 [8655.3, 15321.0] | 5468.5 [3052.8, 10703.8] | 0.30 | 49 | 1.52 |
| LibreSpeed Go backend, firefox | 30/30 | 2312.5 [1834.8, 3063.8] | 5955.0 [3755.0, 7526.5] | 0.28 | 52 | 3.53 |
| LibreSpeed Rust backend, chrome | 30/30 | 13445.0 [8878.5, 15224.8] | 5501.5 [2999.0, 10744.0] | 0.24 | 23 | 1.57 |
| LibreSpeed Rust backend, firefox | 30/30 | 2442.5 [1734.8, 3069.0] | 5623.0 [3679.5, 7585.8] | 0.21 | 26 | 3.70 |
| OpenSpeedTest, chrome | 30/30 | 11148.7 [8172.4, 14804.0] | 5594.8 [3129.3, 11347.1] | 0.18 | 24 | 1.72 |
| OpenSpeedTest, firefox | 30/30 | 3728.2 [2335.8, 5699.8] | 6938.6 [4598.1, 8886.7] | 0.22 | 21 | 3.09 |
