# GitHub runner benchmark, 09.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 3f81a85065cef43c89dca8fe30d55d995b91ddad](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/3f81a85065cef43c89dca8fe30d55d995b91ddad) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/48195806173)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-08-ci-run-48056537155)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 48195806173 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 48195806173 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.9 |
| Graphite Meter without loaded latency | 0.14.9 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.9 |
| Graphite Meter Terminal without loaded latency | 0.14.9 |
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
| Graphite Meter Browser · Chrome | 956.0 / **956.2** | **9.56** / 5.09 | **19.7** / 20.4 |
| Graphite Meter without loaded latency · Chrome | 955.5 / 956.1 | **9.56** / **5.45** | 19.5 / 20.2 |
| LibreSpeed · Chrome | **956.5** / 942.0 | 9.43 / 4.16 | 17.1 / 9.4 |
| LibreSpeed Go backend · Chrome | 954.5 / 947.0 | 9.42 / 4.14 | 16.6 / 9.6 |
| LibreSpeed Rust backend · Chrome | 955.5 / 945.0 | 9.50 / 4.10 | 16.4 / 9.9 |
| OpenSpeedTest · Chrome | 952.7 / 949.6 | **9.56** / 4.25 | 19.5 / **21.6** |
| Graphite Meter Terminal | **957.7** / 956.4 | **9.56** / **9.56** | 19.3 / **19.7** |
| Graphite Meter Terminal without loaded latency | **957.7** / **956.5** | **9.56** / **9.56** | **19.5** / 19.6 |
| LibreSpeed CLI | 941.6 / 870.0 | 9.36 / 8.16 | 11.2 / 11.6 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 13.0 / 12.6 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.97 Gbit/s** (middle 50% +0.77 to +1.52). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.09 [4.16, 7.01] (n=15) | -46.7 [-56.5, -26.7] (n=15) |
| Graphite Meter without loaded latency · Chrome | 5.45 [4.26, 6.88] (n=15) | -43.0 [-55.5, -28.1] (n=15) |
| LibreSpeed · Chrome | 4.16 [3.23, 5.23] (n=15) | -56.5 [-66.3, -45.3] (n=15) |
| LibreSpeed Go backend · Chrome | 4.14 [3.22, 5.23] (n=15) | -56.7 [-66.3, -45.4] (n=15) |
| LibreSpeed Rust backend · Chrome | 4.10 [3.17, 5.20] (n=15) | -57.2 [-66.9, -45.6] (n=15) |
| OpenSpeedTest · Chrome | 4.25 [3.31, 5.47] (n=15) | -55.5 [-65.4, -42.9] (n=15) |
| Graphite Meter Browser · Firefox | 6.45 [5.13, 9.33] (n=15) | -32.6 [-46.4, -2.5] (n=15) |
| Graphite Meter without loaded latency · Firefox | 6.77 [5.46, 9.29] (n=15) | -29.3 [-43.0, -2.9] (n=15) |
| LibreSpeed · Firefox | 5.41 [4.08, 6.01] (n=15) | -43.4 [-57.3, -37.2] (n=15) |
| LibreSpeed Go backend · Firefox | 5.34 [4.01, 6.07] (n=15) | -44.2 [-58.1, -36.6] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.46 [3.99, 5.91] (n=15) | -42.9 [-58.2, -38.2] (n=15) |
| OpenSpeedTest · Firefox | 6.01 [4.45, 6.60] (n=15) | -37.2 [-53.5, -31.0] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.16 [8.00, 8.19] (n=15) | -14.7 [-16.4, -14.3] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 2.9 minutes apart (maximum 9.7).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **-0.1** [-0.1, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | **-0.1** [-0.2, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed · Chrome | **+0.1** [0.0, +0.1] (n=15) | -1.5 [-2.0, -1.1] (n=15) |
| LibreSpeed Go backend · Chrome | -0.2 [-0.4, -0.1] (n=15) | -1.0 [-1.2, -0.7] (n=15) |
| LibreSpeed Rust backend · Chrome | **-0.1** [-0.3, 0.0] (n=15) | -1.2 [-2.1, -0.5] (n=15) |
| OpenSpeedTest · Chrome | -0.4 [-0.6, -0.1] (n=15) | -0.7 [-2.5, +0.5] (n=15) |
| Graphite Meter Browser · Firefox | -1.2 [-1.5, -0.3] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | **-0.4** [-1.0, -0.1] (n=15) | -0.1 [-0.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -2.0 [-4.4, -1.0] (n=15) | -3.7 [-4.0, -3.5] (n=15) |
| LibreSpeed Go backend · Firefox | -1.5 [-4.6, -1.2] (n=15) | -3.8 [-5.3, -2.9] (n=15) |
| LibreSpeed Rust backend · Firefox | -2.2 [-3.6, -0.2] (n=15) | -3.3 [-3.9, -3.0] (n=15) |
| OpenSpeedTest · Firefox | **-0.4** [-1.4, -0.1] (n=15) | -0.4 [-1.0, -0.2] (n=15) |
| Graphite Meter Terminal | **+0.1** [0.0, +0.3] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | **+0.1** [+0.1, +0.2] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.6 [-1.8, -1.4] (n=15) | -9.0 [-9.1, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 17.1 / 7.1 | 28.1 / 14.7 | 1.34 |
| Graphite Meter without loaded latency · Chrome | **17.3** / **7.7** | 28.6 / 14.7 | 1.18 |
| LibreSpeed · Chrome | 12.6 / 5.5 | 17.1 / 11.2 | 1.65 |
| LibreSpeed Go backend · Chrome | 13.4 / 5.7 | 16.7 / 11.2 | 1.55 |
| LibreSpeed Rust backend · Chrome | 14.1 / 5.6 | 16.5 / 11.3 | 1.50 |
| OpenSpeedTest · Chrome | 11.8 / 5.7 | 16.9 / 11.9 | 1.64 |
| Graphite Meter Browser · Firefox | 5.9 / 8.1 | 7.7 / 18.6 | 2.11 |
| Graphite Meter without loaded latency · Firefox | **6.4** / **8.5** | 8.6 / 19.0 | 1.89 |
| LibreSpeed · Firefox | 2.5 / 5.8 | 3.4 / 8.3 | 3.57 |
| LibreSpeed Go backend · Firefox | 2.6 / 5.9 | 3.4 / 8.5 | 3.60 |
| LibreSpeed Rust backend · Firefox | 2.4 / 5.7 | 3.5 / 8.5 | 3.56 |
| OpenSpeedTest · Firefox | 3.9 / 7.2 | 6.0 / 9.3 | 2.93 |
| Graphite Meter Terminal | **61.8** / **97.3** | 89.4 / 174.9 | 0.15 |
| Graphite Meter Terminal without loaded latency | 61.5 / 91.0 | 89.9 / 177.0 | 0.15 |
| LibreSpeed CLI | 47.9 / 25.5 | 50.7 / 26.9 | 0.30 |
| iperf3 (reference) | 41.4 / 74.9 | 63.5 / 102.8 | 0.19 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 7/7 on AWS-kernel VMs, 8/8 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 2 | 55.2 | 55.2 | 15.5 | 43.1 | 2/2 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 97.3 | 91.0 | 25.6 | 74.9 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 3 | 72.5 | 75.0 | 17.8 | 35.5 | 3/3 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 79.7 | 80.1 | 22.9 | 56.7 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 7 | 171.8 | 172.1 | 26.4 | 95.0 | 7/7 |
| Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (7.0.0-1020-azure) | 1 | 77.7 | 77.1 | 22.0 | 58.5 | 1/1 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **5.3 / 4.8 s** (Chrome) and **7.3 / 6.2 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.6 s**, LibreSpeed CLI **15.6 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.0 / 956.2 | 0.260 | 0.329 | 25.4 |
| Graphite Meter without loaded latency · Chrome | 955.5 / 956.1 | 0.279 | **0.322** | 25.6 |
| LibreSpeed · Chrome | 956.5 / 942.0 | 0.509 | 6.314 | 78.1 |
| LibreSpeed Go backend · Chrome | 954.5 / 947.0 | 0.451 | 5.568 | 48.2 |
| LibreSpeed Rust backend · Chrome | 955.5 / 945.0 | 0.392 | 3.828 | **22.5** |
| OpenSpeedTest · Chrome | 952.7 / 949.6 | **0.173** | 3.546 | 29.3 |
| Graphite Meter Terminal | 957.7 / 956.4 | 0.174 | **0.198** | 27.5 |
| Graphite Meter Terminal without loaded latency | 957.7 / 956.5 | **0.157** | 0.204 | **27.2** |
| LibreSpeed CLI | 941.6 / 870.0 | 0.359 | 2.440 | 66.7 |
| iperf3 (reference) | 956.4 / 956.4 | 0.210 | 5.483 | 19.2 |
| Graphite Meter Browser · Firefox | 945.3 / 955.8 | 0.284 | 0.476 | **25.8** |
| Graphite Meter without loaded latency · Firefox | 952.3 / 955.6 | 0.255 | **0.442** | 26.5 |
| LibreSpeed · Firefox | 937.0 / 921.5 | 0.562 | 6.014 | 83.8 |
| LibreSpeed Go backend · Firefox | 941.5 / 920.0 | 0.546 | 5.301 | 51.7 |
| LibreSpeed Rust backend · Firefox | 935.5 / 924.5 | 0.492 | 3.919 | 26.3 |
| OpenSpeedTest · Firefox | 952.8 / 952.5 | **0.203** | 4.405 | 29.5 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.3 / 4.8 | 0.17 | 0.19 | 0.38 |
| Graphite Meter without loaded latency · Chrome | 5.3 / 5.0 | 0.18 | 0.21 | 0.41 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.43 | 6.53 | 6.90 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.5 | 0.38 | 5.61 | 6.16 |
| LibreSpeed Rust backend · Chrome | 6.9 / 8.6 | 0.33 | 3.93 | 4.32 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.31 | 5.41 | 5.70 |
| Graphite Meter Terminal | 11.4 / 11.6 | 0.24 | 0.28 | 0.54 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.5 | 0.22 | 0.29 | 0.54 |
| LibreSpeed CLI | 15.6 / 15.1 | 0.70 | 4.40 | 5.12 |
| iperf3 (reference) | 12.1 / 12.2 | 0.32 | 8.31 | 8.58 |
| Graphite Meter Browser · Firefox | 7.3 / 6.2 | 0.20 | 0.34 | 0.56 |
| Graphite Meter without loaded latency · Firefox | 6.9 / 5.4 | 0.20 | 0.25 | 0.46 |
| LibreSpeed · Firefox | 6.8 / 8.1 | 0.46 | 5.72 | 6.24 |
| LibreSpeed Go backend · Firefox | 6.9 / 8.1 | 0.45 | 5.06 | 5.56 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.1 | 0.40 | 3.74 | 4.13 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.37 | 6.74 | 7.02 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.3 [-1.0, +0.2] (n=15) | -0.1 [-0.6, +1.4] (n=15) | +0.001 [-0.026, +0.046] (n=15) | +0.008 [-0.008, +0.022] (n=15) | 0.00 [-0.02, +0.03] (n=15) |
| 1 Gbit/s | Firefox | +3.9 [+1.7, +6.9] (n=15) | +0.1 [-0.6, +1.5] (n=15) | -0.007 [-0.017, +0.059] (n=15) | -0.018 [-0.035, +0.009] (n=15) | -0.07 [-0.12, -0.03] (n=15) |
| 1 Gbit/s | Terminal | +0.2 [-0.2, +0.8] (n=15) | -0.2 [-0.4, +0.1] (n=15) | -0.006 [-0.020, +0.009] (n=15) | -0.003 [-0.012, +0.007] (n=15) | -0.03 [-0.06, +0.02] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [0.000, +0.001] (n=15) | -0.001 [-0.002, +0.001] (n=15) | -0.05 [-0.10, -0.02] (n=15) |
| Unshaped | Terminal | +225.0 [-515.0, +337.5] (n=15) | +45.0 [-145.0, +470.0] (n=15) | 0.000 [-0.001, +0.001] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.09 [-0.09, -0.07] (n=15) |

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
| Graphite Meter Browser · Chrome | 956.2 | 991.4 | 935.0 [930.4, 939.4] (n=15) | 11/30 |
| Graphite Meter without loaded latency · Chrome | 956.1 | 969.0 | 935.7 [925.2, 942.9] (n=15) | 11/30 |
| LibreSpeed · Chrome | 942.0 | 968.7 | 948.1 [936.7, 955.9] (n=15) | 3/30 |
| LibreSpeed Go backend · Chrome | 947.0 | 977.1 | 947.4 [935.6, 954.4] (n=15) | 1/30 |
| LibreSpeed Rust backend · Chrome | 945.0 | 968.3 | 939.1 [935.0, 952.4] (n=15) | 5/30 |
| OpenSpeedTest · Chrome | 949.6 | 963.6 | 969.4 [957.7, 970.7] (n=15) | 11/30 |
| Graphite Meter Browser · Firefox | 955.8 | 969.2 | 942.4 [932.5, 948.8] (n=15) | 11/30 |
| Graphite Meter without loaded latency · Firefox | 955.6 | 971.4 | 934.2 [930.2, 940.0] (n=15) | 8/30 |
| LibreSpeed · Firefox | 921.5 | 965.4 | 918.8 [898.5, 925.7] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 920.0 | 963.8 | 921.6 [895.8, 931.6] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 924.5 | 965.9 | 925.5 [919.1, 929.6] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 952.5 | 967.4 | 963.2 [949.5, 973.6] (n=15) | 5/30 |
| Graphite Meter Terminal | 956.4 | 1,020.1 | 978.3 [977.8, 982.0] (n=15) | 19/30 |
| Graphite Meter Terminal without loaded latency | 956.5 | 1,000.4 | 985.4 [983.6, 986.0] (n=15) | 16/30 |
| LibreSpeed CLI | 870.0 | 971.1 | 933.8 [925.0, 939.4] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 1,002.9 | 980.1 [979.1, 982.4] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.8 | 29.4 [29.4, 29.5] (n=15) | 14/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 12/30 |
| LibreSpeed · Chrome | 29.8 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 28/30 |
| LibreSpeed Go backend · Chrome | 28.8 | 30.8 | 29.8 [29.8, 29.8] (n=15) | 18/30 |
| LibreSpeed Rust backend · Chrome | 28.9 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 16/30 |
| OpenSpeedTest · Chrome | 30.4 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 28/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.4] (n=15) | 9/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.3, 29.4] (n=15) | 14/30 |
| LibreSpeed · Firefox | 28.9 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 20/30 |
| LibreSpeed Go backend · Firefox | 29.1 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 24/30 |
| LibreSpeed Rust backend · Firefox | 28.8 | 30.9 | 29.8 [29.7, 29.9] (n=15) | 17/30 |
| OpenSpeedTest · Firefox | 31.0 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.6 [29.5, 29.7] (n=15) | 14/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 13/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 29/30 |
| iperf3 (reference) | 28.6 | 30.9 | 29.8 [29.8, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.2, +0.3] (n=15) | -0.1 [-0.1, +0.3] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [-0.1, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, +0.9] (n=15) | +0.3 [-0.1, +0.9] (n=15) | +0.8 [+0.3, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, -0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+1.1, +1.6] (n=15) | +1.4 [+1.4, +1.8] (n=15) | +1.4 [+1.3, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.8, +1.4] (n=15) | +1.3 [+1.1, +1.8] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.9, +1.2] (n=15) | +0.9 [+0.9, +1.3] (n=15) | +1.3 [+0.9, +1.4] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.1, +0.4] (n=15) | +0.8 [+0.4, +0.9] (n=15) | +0.8 [+0.8, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 182.2 / 178.0 | 192.2 / 187.0 |
| Graphite Meter without loaded latency · Chrome | — / 173.3 | — / 187.7 |
| Graphite Meter Browser · Firefox | 181.5 / 179.3 | 192.0 / 188.0 |
| Graphite Meter without loaded latency · Firefox | — / 169.1 | — / 188.0 |
| Graphite Meter Terminal | 182.0 / 177.4 | 198.0 / 193.4 |
| Graphite Meter Terminal without loaded latency | — / 177.1 | — / 193.0 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +4.6 [+3.6, +5.5] (n=15) | +4.7 [+2.6, +4.9] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +3.5 [+2.4, +4.7] (n=15) | +4.0 [+3.0, +5.7] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +5.3 [+4.9, +6.1] (n=15) | +4.7 [+3.6, +5.8] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.9, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.9, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.59, firefox 162.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.2 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.8, 95.9] | +0.3 % | 95.6 [95.6, 95.6] | -0.0 % | 20.1 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 96.0] | +0.3 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.0 (20.1) | 20.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.6 [95.5, 95.6] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.3 [96.0, 97.4] | +0.6 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.9 [91.4, 93.4] | -3.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.1, 95.5] | -0.4 % | 96.0 [95.1, 96.5] | +0.4 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.2 [94.6, 95.8] | -0.5 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.1, 95.5] | -0.4 % | 95.7 [94.9, 96.3] | +0.0 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.6] | -0.4 % | 95.7 [95.0, 96.2] | +0.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.2 [95.0, 95.5] | -0.5 % | 95.8 [95.3, 96.3] | +0.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 95.9 [95.3, 96.4] | +0.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.6 [95.5, 95.7] | -0.0 % | 96.4 [95.9, 96.9] | +0.8 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.0 [955.2, 956.4] | -0.0 % | 956.0 [955.5, 956.7] | -0.0 % | 20.2 (20.1) | 21.2 (n/a) | 20.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 957.8 [956.5, 959.1] | +0.1 % | 956.4 [956.2, 956.7] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.2, 953.2] | -0.3 % | 953.2 [953.1, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 938.1 [937.8, 938.2] | n/a | 948.8 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 958.0 [956.7, 958.7] | +0.2 % | 956.4 [956.2, 956.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 946.0 [939.8, 953.8] | -1.1 % | 956.0 [954.2, 956.5] | -0.0 % | 20.0 (20.1) | 21.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.9 [950.5, 951.1] | -0.6 % | 940.7 [931.3, 947.1] | -1.6 % | 20.2 (20.1) | 20.7 (n/a) | 23.1 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 948.0 [945.9, 953.6] | n/a | 814.8 [741.9, 844.2] | n/a | 20.2 (20.1) | 20.5 (n/a) | 22.9 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.2 [954.7, 956.2] | -0.1 % | 956.0 [955.2, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 952.3 [946.3, 955.8] | -0.4 % | 955.6 [954.2, 956.4] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 946.2 [944.4, 954.0] | n/a | 761.6 [687.8, 797.9] | n/a | 20.5 (20.1) | 20.5 (n/a) | 22.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.2, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 956.0 [955.0, 958.0] | -0.0 % | 942.0 [933.5, 946.0] | -1.5 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 942.1 [937.2, 943.7] | -1.5 % | 870.9 [867.2, 871.5] | -8.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 936.5 [912.0, 953.0] | -2.1 % | 917.5 [910.3, 927.8] | -4.1 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 955.0 [952.3, 956.0] | -0.1 % | 947.0 [941.0, 952.8] | -1.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 940.5 [909.3, 946.8] | -1.7 % | 919.5 [898.8, 928.0] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 940.5 [920.0, 944.8] | -1.7 % | 414.0 [414.0, 416.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 955.0 [953.0, 956.8] | -0.1 % | 944.0 [929.3, 954.0] | -1.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 938.5 [914.5, 952.8] | -1.9 % | 923.5 [920.0, 928.5] | -3.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 953.0 [950.4, 955.0] | -0.4 % | 949.5 [925.4, 959.9] | -0.7 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 952.8 [944.1, 954.9] | -0.4 % | 953.3 [941.0, 955.1] | -0.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 949.7 [944.8, 951.4] | -0.7 % | 934.1 [926.2, 937.6] | -2.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.4 [9560.7, 9565.2] | -0.0 % | 5094.8 [4142.2, 7050.3] | -46.7 % | 2.1 (2.1) | 2.7 (n/a) | 4.0 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9512.5, 9530.0] | -0.4 % | 9530.0 [9520.0, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6550.0 [6000.0, 6800.0] | n/a | 6420.0 [6242.5, 7290.0] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 5225.1 [3880.0, 6242.2] | -45.4 % | 6450.7 [5117.2, 9348.2] | -32.6 % | 2.0 (2.1) | 5.5 (n/a) | 26.3 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 7182.7 [4831.8, 7449.9] | -24.9 % | 4217.9 [2575.9, 4838.8] | -55.9 % | 2.1 (2.1) | 2.5 (n/a) | 3.0 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2401.4 [1855.2, 2564.7] | n/a | 1053.1 [764.6, 1581.7] | n/a | 2.1 (2.1) | 2.4 (n/a) | 5.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.6 [9559.0, 9564.6] | -0.0 % | 5447.6 [4222.5, 6800.3] | -43.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5756.9 [4014.2, 6982.2] | -39.8 % | 6765.2 [5411.5, 9169.4] | -29.3 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2373.3 [1859.3, 2534.7] | n/a | 968.5 [711.9, 1232.3] | n/a | 2.2 (2.1) | 2.5 (n/a) | 4.0 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9483.5 [9139.5, 9565.5] | -0.8 % | 4162.5 [3224.0, 5227.0] | -56.5 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.3 [9354.7, 9355.5] | -2.2 % | 8123.5 [7980.0, 8201.5] | -15.1 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2644.0 [1852.8, 3167.3] | -72.4 % | 5388.0 [4074.0, 6081.3] | -43.7 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9469.5 [9229.0, 9550.5] | -1.0 % | 4139.5 [3239.0, 5259.0] | -56.7 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2531.0 [2021.3, 3319.8] | -73.5 % | 5339.5 [4017.8, 6005.0] | -44.2 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4296.5 [3873.5, 4406.8] | -55.1 % | 3228.0 [2491.5, 3360.3] | -66.2 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9519.5 [9152.0, 9550.0] | -0.5 % | 4096.0 [3177.0, 5259.0] | -57.2 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2564.5 [1992.8, 3327.5] | -73.2 % | 5390.0 [3986.0, 5866.8] | -43.6 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9554.5 [8967.4, 9563.5] | -0.1 % | 4251.9 [3303.2, 5498.1] | -55.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 3994.8 [2706.8, 5720.1] | -58.2 % | 5915.2 [4409.8, 6701.4] | -38.2 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5664.2 [4121.1, 5895.3] | -40.8 % | 3796.4 [2423.1, 4214.1] | -60.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 181.8 (178.6) | 191.2 (187.2) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 182.5 (178.6) | 198.0 (192.9) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (176.4) | n/a (193.6) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 182.3 (179.9) | 191.5 (187.4) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (179.3) | n/a (188.1) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (174.6) | n/a (187.5) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.1) | n/a (177.1) | n/a (187.1) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [282.3, 287.0] | -0.3 % | 29.6 [29.3, 30.0] | +3.3 % | 20.3 (20.1) | n/a (163.1) | n/a (185.7) |
| LibreSpeed CLI | 30/30 | payload | 282.9 [281.5, 283.4] | -1.4 % | 29.0 [29.0, 29.0] | +1.2 % | 20.2 (20.1) | n/a (171.5) | n/a (171.8) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [284.3, 287.0] | -0.3 % | 29.0 [28.5, 29.3] | +1.1 % | 21.0 (20.1) | n/a (163.4) | n/a (185.5) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [284.0, 287.0] | -0.3 % | 28.8 [28.0, 29.7] | +0.2 % | 20.1 (20.1) | n/a (165.5) | n/a (166.9) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 286.0 [283.0, 287.0] | -0.3 % | 29.3 [28.8, 29.5] | +2.1 % | 21.0 (20.1) | n/a (160.7) | n/a (186.0) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 28.6 [28.2, 29.7] | -0.1 % | 20.1 (20.1) | n/a (159.6) | n/a (169.4) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.3, 287.0] | -0.3 % | 28.8 [28.5, 29.0] | +0.2 % | 21.0 (20.1) | n/a (153.9) | n/a (187.9) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.6 [286.1, 287.1] | -0.1 % | 30.4 [30.1, 31.4] | +6.0 % | 20.0 (20.1) | n/a (158.3) | n/a (195.6) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.6 [285.8, 287.1] | -0.1 % | 31.2 [30.1, 31.6] | +8.7 % | 20.0 (20.1) | n/a (171.2) | n/a (196.7) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.8 [18.7, 20.8] | n/a | 20.2 [19.6, 20.7] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.2 [18.5, 20.0] | n/a | 19.7 [19.1, 20.3] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.6 [19.1, 19.9] | n/a | 19.4 [19.1, 20.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.7 [19.0, 20.2] | n/a | 20.3 [19.8, 21.0] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.3 [18.9, 20.1] | n/a | 20.1 [19.6, 20.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.6 [18.7, 20.1] | n/a | 20.1 [19.4, 20.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 13.1 [12.4, 13.4] | n/a | 12.7 [12.2, 13.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 17.1 [16.1, 17.6] | n/a | 9.4 [9.0, 9.9] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.3 [10.7, 11.6] | n/a | 11.8 [10.8, 12.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.0 [20.1, 22.0] | n/a | 9.6 [9.2, 9.9] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.6 [15.7, 17.1] | n/a | 9.6 [9.3, 9.9] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.5 [20.2, 22.4] | n/a | 9.6 [9.0, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.4 [16.1, 17.2] | n/a | 9.4 [9.1, 10.6] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.4 [20.0, 21.3] | n/a | 9.7 [9.1, 10.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.5 [18.7, 20.0] | n/a | 21.9 [20.7, 23.1] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.4 [18.8, 20.2] | n/a | 21.8 [21.0, 22.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 89.6 [86.4, 93.4] | n/a | 97.8 [92.4, 104.1] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 85.5 [82.0, 94.0] | n/a | 85.8 [79.9, 91.5] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.6 [13.1, 17.7] | n/a | 13.3 [11.5, 14.4] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 114.0 [89.5, 138.0] | n/a | 145.1 [96.1, 209.9] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 85.9 [80.5, 94.8] | n/a | 91.4 [84.3, 96.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 88.6 [83.4, 94.2] | n/a | 98.8 [91.6, 105.2] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 16.8 [12.6, 20.4] | n/a | 13.6 [11.8, 16.7] | n/a | 40.3 (40.1) | 40.5 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 89.4 [71.5, 130.5] | n/a | 30.0 [25.8, 31.7] | n/a | 40.3 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 91.2 [85.6, 97.7] | n/a | 98.0 [93.2, 108.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 88.2 [83.8, 96.0] | n/a | 102.3 [94.5, 106.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 106.4 [79.5, 154.9] | n/a | 518.0 [510.8, 520.9] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 51.7 [46.3, 54.4] | n/a | 48.9 [47.5, 54.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 112.0 [98.8, 123.5] | n/a | 37.8 [36.4, 40.4] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 57.0 [49.0, 63.9] | n/a | 47.0 [43.4, 53.1] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 122.5 [112.3, 144.0] | n/a | 39.0 [34.9, 42.8] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 94.1 [84.4, 109.0] | n/a | 61.7 [48.8, 71.9] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 130.5 [115.8, 139.8] | n/a | 36.4 [34.6, 41.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 13.1 [11.4, 14.6] | n/a | 11.8 [10.6, 12.9] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 101.0 [92.2, 112.8] | n/a | 56.9 [47.9, 77.1] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 140.0 [126.3, 170.0] | n/a | 38.8 [35.3, 43.0] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 75.7 [74.3, 81.7] | n/a | 92.7 [85.8, 99.0] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 78.3 [73.2, 81.0] | n/a | 91.3 [83.2, 99.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 12.3 [10.8, 14.0] | n/a | 13.6 [11.9, 16.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 275.5 [263.4, 283.4] | n/a | 269.7 [265.2, 271.2] | n/a | 160.3 (160.2) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 280.1 [275.8, 285.0] | n/a | 284.3 [280.9, 285.8] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 274.9 [265.5, 278.4] | n/a | 279.8 [277.0, 282.9] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 274.5 [261.2, 283.2] | n/a | 268.8 [262.4, 271.9] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 265.8 [252.2, 274.3] | n/a | 254.3 [250.3, 256.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 267.8 [255.9, 274.7] | n/a | 257.3 [254.6, 259.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 215.3 [202.1, 233.2] | n/a | 219.5 [202.4, 244.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 268.5 [265.0, 274.8] | n/a | 230.5 [225.3, 238.3] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 221.7 [214.2, 229.7] | n/a | 122.6 [122.0, 123.1] | n/a | 160.2 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 274.0 [267.3, 277.0] | n/a | 230.0 [227.0, 234.5] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 269.0 [264.0, 273.0] | n/a | 230.0 [219.8, 236.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 272.0 [269.3, 275.8] | n/a | 229.0 [222.5, 236.0] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 269.5 [267.0, 275.0] | n/a | 231.5 [225.8, 240.0] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 274.0 [271.3, 276.0] | n/a | 225.5 [218.3, 230.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 271.9 [265.8, 276.3] | n/a | 275.6 [273.1, 278.8] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 273.6 [266.7, 275.8] | n/a | 275.6 [271.6, 279.7] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 81.5 [81.4, 81.5] | n/a | 20.3 (20.1) | 20.5 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.8 [80.7, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.9] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 81.5 [81.4, 81.6] | n/a | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.4 [81.3, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 81.5 [81.4, 81.6] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.2 [75.1, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.8, 77.9] | n/a | 70.1 [69.8, 71.0] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.4 [69.3, 69.4] | n/a | 69.3 [68.8, 69.3] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [80.0, 80.3] | n/a | 69.9 [69.8, 70.9] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.5 [72.4, 72.7] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.1 [79.9, 80.2] | n/a | 70.1 [69.8, 71.0] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 72.4 [71.2, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.1 [69.9, 70.9] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 80.8 [80.5, 81.4] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.9 [80.6, 82.2] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 953.9 [942.6, 956.6] | -0.3 % | 954.2 [945.2, 956.2] | -0.2 % | 20.4 (20.1) | 21.9 (n/a) | 24.0 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 943.8 [933.9, 952.3] | -1.3 % | 956.0 [954.7, 957.1] | -0.0 % | 20.0 (20.1) | 35.0 (n/a) | 30.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.1 [940.6, 955.8] | -0.2 % | 955.9 [946.3, 956.4] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 945.2 [933.8, 951.3] | -1.2 % | 956.0 [955.5, 957.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.2, 956.5] | -0.0 % | 956.4 [956.3, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.5 [949.5, 956.8] | -0.2 % | 914.5 [901.5, 922.5] | -4.4 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 933.5 [911.0, 950.5] | -2.4 % | 888.5 [878.5, 902.8] | -7.1 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.5 [949.2, 954.4] | -0.5 % | 922.2 [916.8, 928.6] | -3.6 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.7 [945.5, 953.0] | -0.5 % | 920.1 [915.6, 925.5] | -3.8 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.4, 383.1] | +0.0 % | 20.2 (20.1) | 20.6 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.8 [382.6, 383.0] | +0.1 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.6 [382.5, 383.0] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.5 [382.3, 382.8] | -0.0 % | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.5 [382.4, 382.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.6 [382.5, 382.6] | -0.0 % | 382.5 [382.4, 382.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 17100.8 [12126.0, 26128.7] | 7175.0 [5610.7, 13833.8] | 0.07 | 11 | 1.34 |
| Graphite Meter Terminal | 30/30 | 61840.0 [43182.5, 87737.5] | 97330.0 [73560.0, 172150.0] | 0.09 | 12 | 0.15 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16150.0 [14570.0, 18507.5] | 17745.0 [15452.5, 18470.0] | 0.43 | 8 | 0.39 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7850.0 [6835.0, 8462.5] | 7605.0 [7325.0, 8595.0] | 0.93 | 10 | 0.92 |
| Graphite Meter Terminal without loaded latency | 30/30 | 61535.0 [41347.5, 87887.5] | 91045.0 [75310.0, 172950.0] | 0.09 | 12 | 0.15 |
| Graphite Meter Browser, firefox | 30/30 | 5925.5 [4494.2, 7296.9] | 8210.3 [6465.1, 17529.5] | 0.14 | 10 | 2.11 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 17272.8 [12137.3, 26115.6] | 7734.6 [5841.5, 14002.6] | 0.07 | 11 | 1.18 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6422.5 [4602.8, 8051.4] | 8642.0 [6979.0, 18040.8] | 0.14 | 9 | 1.89 |
| iperf3 (reference) | 30/30 | 41660.8 [29739.1, 62640.2] | 74881.5 [43718.2, 94374.4] | 0.14 | 28 | 0.19 |
| LibreSpeed, chrome | 30/30 | 12572.0 [9834.0, 16127.0] | 5484.5 [4110.3, 10840.8] | 0.29 | 80 | 1.65 |
| LibreSpeed CLI | 30/30 | 47088.8 [27704.2, 49237.8] | 25247.8 [17901.2, 26368.9] | 0.21 | 70 | 0.30 |
| LibreSpeed, firefox | 30/30 | 2467.0 [1980.5, 3024.0] | 5844.5 [4516.8, 7580.8] | 0.27 | 84 | 3.57 |
| LibreSpeed Go backend, chrome | 30/30 | 13384.0 [9918.5, 15737.8] | 5679.5 [4068.0, 10823.3] | 0.31 | 49 | 1.55 |
| LibreSpeed Go backend, firefox | 30/30 | 2636.5 [1903.0, 3232.0] | 5870.5 [4480.5, 7626.5] | 0.28 | 52 | 3.60 |
| LibreSpeed Rust backend, chrome | 30/30 | 14006.0 [9817.0, 15240.0] | 5646.5 [4045.3, 10889.0] | 0.24 | 23 | 1.50 |
| LibreSpeed Rust backend, firefox | 30/30 | 2379.0 [1968.3, 3160.8] | 5749.5 [4499.5, 7710.0] | 0.21 | 26 | 3.56 |
| OpenSpeedTest, chrome | 30/30 | 11837.7 [8885.8, 15065.2] | 5734.3 [4211.3, 11397.2] | 0.16 | 23 | 1.64 |
| OpenSpeedTest, firefox | 30/30 | 3906.8 [2719.4, 5690.8] | 7238.1 [5334.7, 8865.8] | 0.19 | 21 | 2.93 |
