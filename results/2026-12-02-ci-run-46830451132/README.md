# GitHub runner benchmark, 02.12.2026

**5,488/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at fbfa61091f424783b2f45201592ffb7e8b4d2a0c](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/fbfa61091f424783b2f45201592ffb7e8b4d2a0c) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/46830451132)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-11-22-ci-run-45042843187)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 46830451132 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 46830451132 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.6 |
| Graphite Meter without loaded latency | 0.14.6 |
| LibreSpeed | 6.3.1 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.6 |
| Graphite Meter Terminal without loaded latency | 0.14.6 |
| LibreSpeed CLI | 1.0.15 |
| Chrome | 158.0.8127.91 |
| Firefox | 161.0 |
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
| Graphite Meter Browser · Chrome | **956.1** / 935.7 | **9.56** / 3.98 | **19.8** / 19.7 |
| Graphite Meter without loaded latency · Chrome | 955.6 / 940.4 | **9.56** / **4.02** | 19.7 / 19.3 |
| LibreSpeed · Chrome | 954.5 / 944.0 | 9.28 / 3.55 | 16.4 / 9.7 |
| LibreSpeed Go backend · Chrome | 955.0 / 947.0 | 9.41 / 3.60 | 16.5 / 9.6 |
| LibreSpeed Rust backend · Chrome | 955.0 / **949.0** | 9.30 / 3.53 | 17.3 / 9.5 |
| OpenSpeedTest · Chrome | 951.5 / 948.9 | 9.34 / 3.68 | 19.2 / **22.2** |
| Graphite Meter Terminal | 956.4 / 956.1 | **9.56** / **9.56** | **19.5** / **20.0** |
| Graphite Meter Terminal without loaded latency | **956.5** / **956.3** | **9.56** / **9.56** | 19.2 / **20.0** |
| LibreSpeed CLI | 942.5 / 869.4 | 9.36 / 8.15 | 11.3 / 12.3 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 12.8 / 13.0 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.31 Gbit/s** (middle 50% +0.23 to +0.45). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 3.98 [3.53, 5.80] (n=15) | -58.4 [-63.1, -39.3] (n=15) |
| Graphite Meter without loaded latency · Chrome | 4.02 [3.65, 5.77] (n=15) | -57.9 [-61.8, -39.7] (n=15) |
| LibreSpeed · Chrome | 3.55 [3.18, 5.24] (n=15) | -62.9 [-66.8, -45.2] (n=15) |
| LibreSpeed Go backend · Chrome | 3.60 [3.13, 5.23] (n=15) | -62.4 [-67.3, -45.3] (n=15) |
| LibreSpeed Rust backend · Chrome | 3.53 [3.12, 5.26] (n=15) | -63.1 [-67.4, -45.0] (n=15) |
| OpenSpeedTest · Chrome | 3.68 [3.25, 5.45] (n=15) | -61.5 [-66.0, -43.0] (n=15) |
| Graphite Meter Browser · Firefox | 5.62 [5.04, 9.16] (n=15) | -41.2 [-47.3, -4.2] (n=15) |
| Graphite Meter without loaded latency · Firefox | 5.92 [5.33, 9.27] (n=15) | -38.1 [-44.3, -3.1] (n=15) |
| LibreSpeed · Firefox | 4.42 [3.86, 6.12] (n=15) | -53.7 [-59.7, -36.1] (n=15) |
| LibreSpeed Go backend · Firefox | 4.36 [3.83, 6.00] (n=15) | -54.4 [-60.0, -37.3] (n=15) |
| LibreSpeed Rust backend · Firefox | 4.24 [3.96, 6.01] (n=15) | -55.7 [-58.6, -37.1] (n=15) |
| OpenSpeedTest · Firefox | 4.63 [3.96, 6.46] (n=14) | -51.6 [-58.6, -32.5] (n=14) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.15 [7.87, 8.22] (n=15) | -14.8 [-17.7, -14.1] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.2 minutes apart (maximum 10.4).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **0.0** [-0.1, 0.0] (n=15) | -2.2 [-3.8, -0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.2, 0.0] (n=15) | -1.7 [-3.0, 0.0] (n=15) |
| LibreSpeed · Chrome | -0.2 [-0.4, 0.0] (n=15) | -1.3 [-1.9, -0.8] (n=15) |
| LibreSpeed Go backend · Chrome | -0.1 [-0.2, 0.0] (n=15) | -1.0 [-2.1, -0.3] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.1 [-0.3, -0.1] (n=15) | **-0.8** [-1.3, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.5 [-0.6, -0.2] (n=15) | **-0.8** [-1.4, -0.5] (n=15) |
| Graphite Meter Browser · Firefox | -0.7 [-1.4, -0.2] (n=15) | -1.5 [-5.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | **-0.3** [-0.9, -0.2] (n=15) | **-0.2** [-2.2, 0.0] (n=15) |
| LibreSpeed · Firefox | -2.6 [-4.2, -0.7] (n=15) | -3.7 [-4.7, -3.2] (n=15) |
| LibreSpeed Go backend · Firefox | -3.0 [-5.4, -0.9] (n=15) | -3.2 [-4.7, -2.8] (n=15) |
| LibreSpeed Rust backend · Firefox | -3.0 [-4.6, -0.5] (n=15) | -3.2 [-4.6, -3.0] (n=15) |
| OpenSpeedTest · Firefox | -0.6 [-1.1, -0.2] (n=15) | -0.9 [-1.3, -0.2] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed CLI | -1.5 [-1.8, -1.3] (n=15) | -9.1 [-9.5, -9.0] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | **13.8** / 6.0 | 26.7 / 13.4 | 1.64 |
| Graphite Meter without loaded latency · Chrome | 13.7 / **6.2** | 26.4 / 13.7 | 1.54 |
| LibreSpeed · Chrome | 10.5 / 4.8 | 16.7 / 11.0 | 2.05 |
| LibreSpeed Go backend · Chrome | 10.3 / 4.9 | 17.3 / 11.2 | 2.02 |
| LibreSpeed Rust backend · Chrome | 10.6 / 4.9 | 16.5 / 11.1 | 2.06 |
| OpenSpeedTest · Chrome | 9.7 / 4.9 | 17.2 / 11.8 | 2.06 |
| Graphite Meter Browser · Firefox | 5.0 / 7.6 | 7.9 / 18.7 | 2.54 |
| Graphite Meter without loaded latency · Firefox | **5.1** / **8.0** | 8.6 / 18.8 | 2.21 |
| LibreSpeed · Firefox | 2.4 / 4.8 | 3.4 / 9.0 | 4.45 |
| LibreSpeed Go backend · Firefox | 2.2 / 4.7 | 3.4 / 8.9 | 4.43 |
| LibreSpeed Rust backend · Firefox | 2.1 / 4.7 | 3.4 / 8.7 | 4.44 |
| OpenSpeedTest · Firefox | 2.9 / 5.4 | 6.1 / 9.6 | 4.28 |
| Graphite Meter Terminal | 62.1 / **77.7** | 93.6 / 174.1 | 0.15 |
| Graphite Meter Terminal without loaded latency | **62.2** / **77.7** | 93.6 / 174.1 | 0.15 |
| LibreSpeed CLI | 39.3 / 22.3 | 52.0 / 27.3 | 0.35 |
| iperf3 (reference) | 41.1 / 58.7 | 64.3 / 98.7 | 0.21 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 6/6 on AWS-kernel VMs, 9/9 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 3 | 54.5 | 54.6 | 15.3 | 43.5 | 3/3 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 96.1 | 96.0 | 24.8 | 75.7 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 2 | 74.4 | 74.4 | 18.0 | 42.5 | 2/2 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 77.7 | 77.7 | 22.0 | 55.9 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 6 | 170.8 | 172.0 | 26.2 | 95.7 | 6/6 |
| Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (7.0.0-1020-azure) | 2 | 76.6 | 76.2 | 21.9 | 58.0 | 2/2 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.1 / 935.7 | 0.302 | **0.626** | 28.8 |
| Graphite Meter without loaded latency · Chrome | 955.6 / 940.4 | 0.254 | 0.655 | 28.9 |
| LibreSpeed · Chrome | 954.5 / 944.0 | 0.533 | 6.175 | 77.8 |
| LibreSpeed Go backend · Chrome | 955.0 / 947.0 | 0.472 | 5.490 | 48.1 |
| LibreSpeed Rust backend · Chrome | 955.0 / 949.0 | 0.403 | 3.979 | **22.6** |
| OpenSpeedTest · Chrome | 951.5 / 948.9 | **0.188** | 3.668 | 29.5 |
| Graphite Meter Terminal | 956.4 / 956.1 | 0.161 | **0.874** | **28.8** |
| Graphite Meter Terminal without loaded latency | 956.5 / 956.3 | **0.151** | 0.894 | **28.8** |
| LibreSpeed CLI | 942.5 / 869.4 | 0.392 | 2.483 | 66.3 |
| iperf3 (reference) | 956.4 / 956.4 | 0.241 | 5.475 | 19.3 |
| Graphite Meter Browser · Firefox | 949.8 / 941.3 | 0.318 | 0.782 | 29.3 |
| Graphite Meter without loaded latency · Firefox | 953.1 / 954.8 | 0.297 | **0.684** | 29.2 |
| LibreSpeed · Firefox | 931.5 / 920.5 | 0.568 | 6.008 | 83.1 |
| LibreSpeed Go backend · Firefox | 927.5 / 925.0 | 0.579 | 5.521 | 51.8 |
| LibreSpeed Rust backend · Firefox | 928.0 / 924.5 | 0.466 | 4.027 | **26.3** |
| OpenSpeedTest · Firefox | 950.3 / 948.0 | **0.229** | 4.312 | 29.4 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 0.20 | 0.59 | 0.79 |
| Graphite Meter without loaded latency · Chrome | 0.19 | 0.55 | 0.73 |
| LibreSpeed · Chrome | 0.45 | 6.34 | 6.76 |
| LibreSpeed Go backend · Chrome | 0.40 | 5.59 | 6.00 |
| LibreSpeed Rust backend · Chrome | 0.34 | 4.12 | 4.47 |
| OpenSpeedTest · Chrome | 0.34 | 5.57 | 5.88 |
| Graphite Meter Terminal | 0.23 | 1.26 | 1.55 |
| Graphite Meter Terminal without loaded latency | 0.21 | 1.29 | 1.52 |
| LibreSpeed CLI | 0.76 | 4.47 | 5.19 |
| iperf3 (reference) | 0.37 | 8.31 | 8.68 |
| Graphite Meter Browser · Firefox | 0.36 | 0.78 | 1.17 |
| Graphite Meter without loaded latency · Firefox | 0.32 | 0.68 | 1.00 |
| LibreSpeed · Firefox | 0.47 | 5.72 | 6.23 |
| LibreSpeed Go backend · Firefox | 0.47 | 5.21 | 5.58 |
| LibreSpeed Rust backend · Firefox | 0.39 | 3.89 | 4.22 |
| OpenSpeedTest · Firefox | 0.41 | 6.48 | 6.77 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.7 [-1.1, +0.1] (n=15) | +3.1 [+0.1, +5.1] (n=15) | -0.034 [-0.061, -0.011] (n=15) | -0.013 [-0.046, +0.001] (n=15) | -0.02 [-0.12, +0.01] (n=15) |
| 1 Gbit/s | Firefox | +1.2 [+0.1, +9.8] (n=15) | +3.0 [+0.3, +16.8] (n=15) | -0.024 [-0.040, +0.018] (n=15) | -0.043 [-0.201, +0.021] (n=15) | -0.06 [-0.19, 0.00] (n=15) |
| 1 Gbit/s | Terminal | +0.1 [-0.2, +0.4] (n=15) | 0.0 [-0.4, +0.2] (n=15) | -0.006 [-0.033, +0.003] (n=15) | +0.006 [-0.049, +0.023] (n=15) | -0.03 [-0.11, +0.02] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [-0.001, 0.000] (n=15) | +0.001 [-0.002, +0.001] (n=15) | -0.05 [-0.07, -0.03] (n=15) |
| Unshaped | Terminal | +50.0 [-160.0, +162.5] (n=15) | +115.0 [-370.0, +627.5] (n=15) | 0.000 [0.000, 0.000] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.08 [-0.10, -0.07] (n=15) |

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
| Graphite Meter Browser · Chrome | 935.7 | 981.3 | 934.9 [908.1, 943.2] (n=15) | 1/30 |
| Graphite Meter without loaded latency · Chrome | 940.4 | 995.6 | 938.3 [932.7, 947.3] (n=15) | 4/30 |
| LibreSpeed · Chrome | 944.0 | 966.0 | 951.8 [948.3, 957.2] (n=15) | 2/30 |
| LibreSpeed Go backend · Chrome | 947.0 | 964.7 | 947.8 [934.1, 957.2] (n=15) | 4/30 |
| LibreSpeed Rust backend · Chrome | 949.0 | 964.6 | 951.0 [939.5, 957.1] (n=15) | 6/30 |
| OpenSpeedTest · Chrome | 948.9 | 964.4 | 969.5 [962.1, 975.1] (n=15) | 4/30 |
| Graphite Meter Browser · Firefox | 941.3 | 979.8 | 930.5 [918.4, 939.2] (n=15) | 3/30 |
| Graphite Meter without loaded latency · Firefox | 954.8 | 991.9 | 945.7 [924.5, 949.6] (n=15) | 4/30 |
| LibreSpeed · Firefox | 920.5 | 964.3 | 923.4 [913.3, 927.9] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 925.0 | 964.1 | 918.8 [911.6, 929.5] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 924.5 | 964.2 | 926.4 [917.7, 931.1] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 948.0 | 965.8 | 954.1 [934.4, 959.0] (n=15) | 4/30 |
| Graphite Meter Terminal | 956.1 | 975.0 | 978.1 [977.4, 979.2] (n=15) | 11/30 |
| Graphite Meter Terminal without loaded latency | 956.3 | 976.8 | 984.9 [978.0, 985.9] (n=15) | 8/30 |
| LibreSpeed CLI | 869.4 | 963.3 | 938.1 [930.8, 939.7] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 977.0 | 981.2 [980.1, 986.0] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.8 | 29.4 [29.4, 29.5] (n=15) | 18/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 20/30 |
| LibreSpeed · Chrome | 29.4 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 26/30 |
| LibreSpeed Go backend · Chrome | 28.8 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 15/30 |
| LibreSpeed Rust backend · Chrome | 28.5 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 11/30 |
| OpenSpeedTest · Chrome | 30.7 | 30.9 | 29.7 [29.6, 29.7] (n=15) | 30/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.8 | 29.4 [29.4, 29.5] (n=15) | 19/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.4] (n=15) | 19/30 |
| LibreSpeed · Firefox | 28.9 | 30.8 | 29.7 [29.7, 29.8] (n=15) | 23/30 |
| LibreSpeed Go backend · Firefox | 28.9 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 22/30 |
| LibreSpeed Rust backend · Firefox | 29.1 | 30.9 | 29.8 [29.8, 29.9] (n=15) | 23/30 |
| OpenSpeedTest · Firefox | 30.6 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 29/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.5 [29.4, 29.6] (n=15) | 19/30 |
| Graphite Meter Terminal without loaded latency | 28.6 | 30.9 | 29.6 [29.6, 29.7] (n=15) | 16/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 28/30 |
| iperf3 (reference) | 28.6 | 30.8 | 29.8 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.3 [+0.2, +0.3] (n=15) | +0.3 [+0.3, +0.3] (n=15) | +0.4 [+0.3, +0.5] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.2, +0.3] (n=15) | -0.1 [-0.1, +0.4] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [-0.1, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | +0.4 [-0.1, +0.9] (n=15) | +0.3 [-0.1, +0.9] (n=15) | +0.8 [+0.3, +0.9] (n=15) |
| Graphite Meter Browser · Firefox | +0.9 [+0.9, +0.9] (n=15) | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.8, +0.9] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+1.1, +1.9] (n=15) | +1.4 [+1.1, +1.9] (n=15) | +1.8 [+1.4, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.4] (n=15) | +1.4 [+1.1, +1.8] (n=15) |
| LibreSpeed Rust backend · Firefox | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.6] (n=15) |
| OpenSpeedTest · Firefox | +0.4 [-0.1, +0.4] (n=15) | +0.9 [+0.8, +0.9] (n=15) | +0.9 [+0.6, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 179.6 / 177.4 | 194.9 / 190.7 |
| Graphite Meter without loaded latency · Chrome | — / 180.0 | — / 186.9 |
| Graphite Meter Browser · Firefox | 187.5 / 179.3 | 193.0 / 189.3 |
| Graphite Meter without loaded latency · Firefox | — / 178.8 | — / 187.0 |
| Graphite Meter Terminal | 175.5 / 169.8 | 200.5 / 194.9 |
| Graphite Meter Terminal without loaded latency | — / 174.0 | — / 194.5 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +4.5 [+3.0, +7.6] (n=15) | +4.2 [+3.7, +5.3] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +8.8 [+7.0, +11.0] (n=15) | +4.6 [+3.7, +6.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +5.7 [+3.9, +6.7] (n=15) | +5.0 [+3.9, +6.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.6, LibreSpeed 6.3.1, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.6, LibreSpeed CLI 1.0.15. Browsers: chrome 158.0.8127.91, firefox 161.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.4 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 21.0 (20.1) | 22.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.7 [95.6, 95.7] | +0.1 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.0 [95.8, 96.8] | +0.4 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.9 [91.8, 92.5] | -3.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.5 [95.2, 95.6] | -0.1 % | 95.5 [95.1, 96.3] | -0.1 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.1 [94.4, 95.6] | -0.6 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.1, 95.6] | -0.4 % | 95.5 [95.1, 96.0] | -0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.5 [95.0, 96.0] | -0.1 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.0, 95.6] | -0.3 % | 95.5 [95.0, 96.3] | -0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.6 [95.4, 95.6] | -0.0 % | 96.2 [95.8, 96.6] | +0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.5 [95.3, 95.7] | -0.1 % | 96.3 [96.0, 97.1] | +0.7 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.2 [955.4, 956.4] | -0.0 % | 941.3 [925.6, 956.1] | -1.6 % | 20.4 (20.1) | 21.3 (n/a) | 30.2 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.4 [956.4, 956.5] | -0.0 % | 956.3 [954.8, 956.4] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.1, 953.2] | -0.3 % | 953.1 [953.1, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.1 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 937.8 [937.7, 938.2] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 956.5 [956.4, 956.7] | +0.0 % | 956.3 [954.4, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 951.1 [940.3, 955.6] | -0.6 % | 952.1 [901.4, 956.1] | -0.5 % | 21.0 (20.1) | 38.0 (n/a) | 25.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.9 [950.3, 951.0] | -0.6 % | 938.7 [927.5, 947.8] | -1.8 % | 20.4 (20.1) | 22.2 (n/a) | 23.1 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 947.7 [945.4, 952.0] | n/a | 804.2 [700.9, 834.2] | n/a | 20.4 (20.1) | 20.5 (n/a) | 22.6 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.5 [954.2, 956.2] | -0.1 % | 943.0 [925.2, 956.2] | -1.4 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 952.3 [947.2, 955.4] | -0.4 % | 954.4 [934.4, 956.1] | -0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 945.9 [942.2, 953.4] | n/a | 751.0 [651.2, 799.2] | n/a | 20.5 (20.1) | 20.5 (n/a) | 22.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | -0.0 % | 956.4 [956.3, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [952.0, 956.0] | -0.3 % | 944.0 [934.5, 949.8] | -1.3 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 943.1 [937.4, 944.2] | -1.4 % | 869.4 [866.1, 871.5] | -9.1 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 935.0 [911.0, 950.0] | -2.2 % | 921.5 [906.0, 930.3] | -3.6 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 955.0 [953.3, 956.8] | -0.1 % | 947.0 [928.0, 955.0] | -1.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 931.0 [899.0, 948.0] | -2.7 % | 924.0 [906.8, 930.5] | -3.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 943.0 [935.3, 945.8] | -1.4 % | 414.0 [413.0, 414.8] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.5 [953.0, 956.0] | -0.2 % | 949.0 [942.0, 953.5] | -0.8 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 934.5 [904.3, 952.0] | -2.3 % | 921.0 [910.0, 928.8] | -3.7 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 952.1 [949.5, 954.5] | -0.4 % | 948.4 [943.3, 951.9] | -0.8 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.0 [944.1, 954.8] | -0.6 % | 949.0 [941.4, 952.3] | -0.8 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 948.4 [945.8, 950.2] | -0.8 % | 928.5 [917.0, 932.4] | -2.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9561.5 [9519.0, 9563.4] | -0.0 % | 3976.6 [3512.7, 5763.3] | -58.4 % | 2.2 (2.1) | 3.2 (n/a) | 4.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9405.0, 9530.0] | -0.4 % | 9530.0 [9522.5, 9530.0] | -0.4 % | 2.1 (2.1) | 6.8 (n/a) | 2.3 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6555.0 [5952.5, 6992.5] | n/a | 6375.0 [6240.0, 7502.5] | n/a | 2.1 (2.1) | 3.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 4455.8 [3822.6, 6569.3] | -53.4 % | 5624.4 [5023.7, 9123.0] | -41.2 % | 3.0 (2.1) | 28.3 (n/a) | 75.3 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 5425.3 [4299.9, 7016.9] | -43.3 % | 3295.4 [2601.5, 4752.8] | -65.5 % | 2.2 (2.1) | 3.3 (n/a) | 3.1 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 1972.4 [1708.9, 2584.3] | n/a | 904.3 [754.2, 1545.6] | n/a | 2.2 (2.1) | 2.4 (n/a) | 4.9 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.6 [9548.3, 9564.0] | -0.0 % | 4020.8 [3659.0, 5762.9] | -58.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 4675.0 [3949.4, 7126.2] | -51.1 % | 5920.4 [5308.9, 9230.3] | -38.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 1983.9 [1806.1, 2559.5] | n/a | 833.2 [692.5, 1201.9] | n/a | 2.2 (2.1) | 2.6 (n/a) | 4.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9458.5 [8832.3, 9552.3] | -1.1 % | 3548.0 [3142.0, 5218.0] | -62.9 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.2 [9354.8, 9356.0] | -2.2 % | 8151.8 [7854.6, 8215.5] | -14.8 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2211.0 [2045.8, 3265.8] | -76.9 % | 4424.0 [3905.0, 6013.0] | -53.7 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9458.0 [8953.0, 9549.8] | -1.1 % | 3598.0 [3115.0, 5259.0] | -62.4 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2346.5 [2029.3, 3280.5] | -75.5 % | 4385.5 [3817.3, 5999.3] | -54.1 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4168.0 [3587.3, 4483.8] | -56.4 % | 2856.0 [2440.8, 3344.5] | -70.1 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9384.0 [8965.5, 9538.5] | -1.9 % | 3532.5 [3102.8, 5227.0] | -63.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2381.5 [2010.0, 3299.3] | -75.1 % | 4335.0 [3937.0, 5982.0] | -54.7 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9350.9 [8716.9, 9558.2] | -2.2 % | 3679.2 [3268.1, 5469.5] | -61.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 28/30 | payload | 2982.4 [2593.0, 5450.6] | -68.8 % | 4584.9 [3906.6, 6431.1] | -52.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 4451.6 [3857.7, 5818.1] | -53.5 % | 3021.5 [2402.7, 4138.3] | -68.4 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

- OpenSpeedTest, firefox, rep 1: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

- OpenSpeedTest, firefox, rep 2: harness-error: Error: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.4 (20.1) | 182.1 (178.5) | 195.8 (190.6) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 177.0 (172.9) | 199.5 (194.7) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.5, 28.7] | -0.0 % | n/a (20.1) | n/a (176.4) | n/a (194.3) |
| Graphite Meter Browser, firefox | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 21.0 (20.1) | 189.8 (181.5) | 195.0 (190.3) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (180.7) | n/a (187.7) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (178.9) | n/a (186.7) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.8, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.3 % | n/a (20.1) | n/a (177.0) | n/a (187.6) |
| LibreSpeed, chrome | 30/30 | payload | 287.0 [285.3, 287.0] | +0.0 % | 29.6 [28.9, 30.0] | +3.0 % | 20.3 (20.1) | n/a (157.7) | n/a (186.0) |
| LibreSpeed CLI | 30/30 | payload | 283.2 [281.8, 283.6] | -1.3 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (171.6) | n/a (173.5) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [283.0, 287.0] | -0.3 % | 29.3 [28.6, 29.4] | +1.9 % | 21.0 (20.1) | n/a (159.4) | n/a (185.7) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 287.0 [285.3, 287.0] | +0.0 % | 28.6 [27.8, 29.3] | -0.1 % | 20.1 (20.1) | n/a (165.8) | n/a (167.8) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 286.0 [282.8, 287.0] | -0.3 % | 29.2 [28.8, 29.3] | +1.8 % | 21.0 (20.1) | n/a (162.4) | n/a (186.5) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 28.2 [27.9, 28.9] | -1.7 % | 20.1 (20.1) | n/a (160.6) | n/a (169.6) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.3, 287.0] | -0.3 % | 28.9 [28.7, 29.6] | +0.9 % | 21.0 (20.1) | n/a (150.3) | n/a (188.3) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.6 [285.9, 287.2] | -0.1 % | 30.3 [29.9, 31.5] | +5.6 % | 20.0 (20.1) | n/a (155.6) | n/a (197.5) |
| OpenSpeedTest, firefox | 30/30 | payload | 287.3 [286.2, 287.6] | +0.1 % | 30.3 [29.8, 31.3] | +5.4 % | 20.0 (20.1) | n/a (158.2) | n/a (197.8) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.7 [19.4, 20.6] | n/a | 19.7 [18.0, 20.7] | n/a | 40.4 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.6 [18.8, 20.2] | n/a | 19.7 [19.3, 20.7] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 19.4 [19.0, 19.7] | n/a | 19.8 [19.4, 20.5] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.7 [19.0, 20.1] | n/a | 19.9 [19.0, 20.8] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.7 [19.2, 20.3] | n/a | 19.5 [18.6, 20.5] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.7 [19.2, 20.6] | n/a | 20.4 [19.7, 20.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.7 [12.3, 13.3] | n/a | 12.9 [12.3, 13.4] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.6 [16.0, 17.8] | n/a | 9.6 [9.2, 10.0] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.3 [10.6, 11.8] | n/a | 12.3 [11.3, 12.9] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 20.8 [19.5, 22.1] | n/a | 9.5 [9.1, 9.7] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.9 [15.9, 17.3] | n/a | 9.5 [8.8, 10.1] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.0 [20.3, 21.4] | n/a | 9.2 [8.9, 9.6] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 17.3 [16.5, 17.7] | n/a | 9.5 [9.3, 10.0] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 21.0 [19.9, 21.8] | n/a | 9.4 [9.1, 9.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.1 [18.7, 19.6] | n/a | 21.9 [21.0, 22.9] | n/a | 40.5 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.6 [18.9, 20.4] | n/a | 21.1 [20.3, 23.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 92.1 [87.7, 96.5] | n/a | 88.0 [83.0, 99.5] | n/a | 40.4 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 91.2 [81.5, 94.7] | n/a | 86.9 [82.8, 91.8] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.2 [10.7, 17.3] | n/a | 12.9 [11.3, 14.5] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 96.5 [58.7, 129.6] | n/a | 158.3 [110.6, 190.1] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 89.1 [84.5, 98.3] | n/a | 88.0 [83.6, 92.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 91.9 [85.9, 100.0] | n/a | 98.8 [90.1, 104.0] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 13.9 [12.4, 15.9] | n/a | 15.6 [12.1, 18.4] | n/a | 40.5 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 106.1 [69.2, 182.5] | n/a | 27.5 [24.3, 30.4] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 91.2 [86.7, 95.7] | n/a | 98.8 [91.8, 105.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 90.2 [85.3, 97.0] | n/a | 97.9 [90.7, 107.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 95.2 [72.7, 113.5] | n/a | 29.1 [25.3, 33.4] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| iperf3 (reference) | 30/30 | payload | 51.0 [46.2, 55.5] | n/a | 51.3 [47.7, 54.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.0 [85.6, 116.0] | n/a | 38.3 [35.1, 44.7] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 55.7 [50.6, 63.0] | n/a | 50.0 [44.6, 55.2] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 139.5 [128.3, 155.8] | n/a | 38.1 [34.4, 43.6] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 98.8 [90.7, 115.0] | n/a | 59.5 [49.2, 79.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 124.0 [118.0, 138.0] | n/a | 38.8 [36.9, 40.9] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.5 [11.5, 14.0] | n/a | 12.8 [12.3, 13.9] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [88.6, 119.8] | n/a | 52.0 [47.2, 64.6] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 141.5 [123.0, 159.8] | n/a | 39.4 [35.8, 44.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 78.6 [74.1, 82.4] | n/a | 93.3 [88.3, 99.2] | n/a | 40.5 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 76.3 [70.7, 80.2] | n/a | 94.8 [90.3, 98.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.4 [10.8, 13.8] | n/a | 15.9 [12.4, 18.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 277.9 [258.7, 283.7] | n/a | 266.2 [261.7, 274.2] | n/a | 160.5 (160.1) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 280.4 [277.9, 284.3] | n/a | 281.6 [278.3, 284.5] | n/a | 160.0 (160.1) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 275.8 [269.6, 278.1] | n/a | 279.2 [277.0, 282.2] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 279.6 [260.9, 286.2] | n/a | 271.1 [263.1, 274.1] | n/a | 161.0 (160.1) | 162.0 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 276.2 [267.2, 281.7] | n/a | 255.5 [251.0, 257.3] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 273.0 [254.9, 277.7] | n/a | 254.6 [250.8, 257.1] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 226.0 [219.6, 244.8] | n/a | 216.5 [202.0, 228.2] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 269.5 [266.0, 274.5] | n/a | 233.5 [227.0, 247.8] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 226.7 [216.1, 230.9] | n/a | 122.6 [121.5, 123.1] | n/a | 160.2 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 272.5 [270.0, 276.0] | n/a | 231.0 [225.3, 237.8] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 270.0 [264.0, 273.8] | n/a | 232.0 [228.0, 237.5] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 273.0 [271.0, 276.8] | n/a | 229.0 [216.5, 234.0] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 271.5 [268.0, 276.0] | n/a | 234.0 [224.3, 240.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 274.5 [269.0, 278.0] | n/a | 224.5 [216.0, 229.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 270.7 [265.4, 276.0] | n/a | 275.1 [270.4, 277.9] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 272.6 [267.3, 276.4] | n/a | 274.3 [270.3, 277.9] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.3 [80.7, 81.5] | n/a | 20.5 (20.1) | 20.5 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.4 [80.8, 81.5] | n/a | 21.0 (20.1) | 22.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.7 [80.7, 80.8] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.2 [80.7, 81.4] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.2 [75.0, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 70.5 [70.0, 71.2] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.8, 69.4] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [79.9, 80.3] | n/a | 70.0 [69.8, 70.6] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 72.5 [71.6, 72.7] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.3] | n/a | 70.2 [69.8, 70.9] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 72.4 [71.3, 72.7] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 69.9 [69.8, 70.4] | n/a | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 80.8 [80.5, 81.3] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.2 [80.1, 80.3] | n/a | 81.0 [80.8, 82.2] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.2 [950.1, 956.4] | -0.0 % | 943.4 [912.7, 955.6] | -1.4 % | 20.4 (20.1) | 21.4 (n/a) | 28.4 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 947.0 [935.8, 952.2] | -1.0 % | 955.3 [951.7, 956.3] | -0.1 % | 21.0 (20.1) | 37.8 (n/a) | 27.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 953.8 [944.2, 955.3] | -0.3 % | 948.6 [917.2, 956.3] | -0.8 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 948.6 [940.3, 954.1] | -0.8 % | 955.7 [953.6, 956.4] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.2 [955.6, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 953.0 [951.0, 955.0] | -0.4 % | 915.5 [889.0, 921.8] | -4.3 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 937.0 [898.8, 949.8] | -2.0 % | 882.5 [869.8, 899.0] | -7.7 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 950.7 [949.5, 952.7] | -0.6 % | 919.1 [908.6, 925.4] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.5 [944.4, 954.0] | -0.5 % | 920.3 [907.7, 924.9] | -3.8 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.4, 382.8] | +0.0 % | 20.4 (20.1) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.5 [382.5, 382.5] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.5 [382.5, 382.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.4 [382.3, 382.6] | -0.0 % | 21.0 (20.1) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.3, 383.0] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.4 [382.3, 382.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 13964.9 [11086.9, 25099.5] | 6011.7 [4785.7, 12663.7] | 0.10 | 19 | 1.64 |
| Graphite Meter Terminal | 30/30 | 62020.0 [48500.0, 92360.0] | 77705.0 [75600.0, 170725.0] | 0.10 | 19 | 0.15 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 15170.0 [13830.0, 15957.5] | 16860.0 [14840.0, 17970.0] | 0.48 | 7 | 0.42 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7835.0 [6945.0, 8525.0] | 7625.0 [7522.5, 8402.5] | 0.96 | 11 | 0.94 |
| Graphite Meter Terminal Terminal without loaded latency | 30/30 | 62105.0 [48467.5, 92380.0] | 77815.0 [74610.0, 170875.0] | 0.10 | 18 | 0.15 |
| Graphite Meter Browser, firefox | 30/30 | 4991.9 [4298.2, 7478.5] | 7599.2 [6479.5, 17278.2] | 0.17 | 16 | 2.54 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 13937.1 [11565.9, 25467.8] | 6229.1 [5157.5, 13200.3] | 0.10 | 20 | 1.53 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 5196.7 [4427.2, 8121.1] | 8040.2 [6922.1, 17927.9] | 0.16 | 16 | 2.21 |
| iperf3 (reference) | 30/30 | 40993.1 [30798.3, 62113.8] | 58675.5 [43647.8, 95466.1] | 0.15 | 18 | 0.21 |
| LibreSpeed, chrome | 30/30 | 10455.0 [9398.3, 15929.3] | 4836.5 [3954.5, 10865.0] | 0.29 | 79 | 2.04 |
| LibreSpeed CLI | 30/30 | 39257.6 [28447.0, 49686.5] | 22392.3 [18026.5, 26129.9] | 0.25 | 69 | 0.35 |
| LibreSpeed, firefox | 30/30 | 2380.0 [1943.5, 2987.0] | 4815.5 [4507.3, 7999.0] | 0.30 | 84 | 4.42 |
| LibreSpeed Go backend, chrome | 30/30 | 10348.5 [9862.5, 15723.8] | 4904.0 [4095.3, 10832.8] | 0.32 | 49 | 2.02 |
| LibreSpeed Go backend, firefox | 30/30 | 2345.0 [1955.0, 3145.0] | 4785.0 [4340.0, 7832.0] | 0.30 | 52 | 4.35 |
| LibreSpeed Rust backend, chrome | 30/30 | 10560.5 [9339.3, 15466.5] | 4871.0 [4030.0, 10831.3] | 0.24 | 23 | 2.05 |
| LibreSpeed Rust backend, firefox | 30/30 | 2232.5 [1914.8, 3076.0] | 4724.0 [4394.8, 7902.5] | 0.24 | 27 | 4.44 |
| OpenSpeedTest, chrome | 30/30 | 10005.2 [8368.5, 14793.3] | 4945.3 [4186.0, 11406.6] | 0.16 | 23 | 2.04 |
| OpenSpeedTest, firefox | 30/30 | 2938.8 [2472.8, 5575.6] | 5406.4 [4798.5, 8991.4] | 0.21 | 20 | 4.25 |
