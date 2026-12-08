# GitHub runner benchmark, 08.12.2026

**5,488/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at b7788f3e4487c0a6a49075eb185a0533f8400245](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/b7788f3e4487c0a6a49075eb185a0533f8400245) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/48056537155)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-07-ci-run-47782372448)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 48056537155 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 48056537155 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.8 |
| Graphite Meter without loaded latency | 0.14.8 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.8 |
| Graphite Meter Terminal without loaded latency | 0.14.8 |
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
| Graphite Meter Browser · Chrome | **955.5** / 955.2 | **9.56** / 4.14 | **19.6** / 20.1 |
| Graphite Meter without loaded latency · Chrome | 954.6 / **955.6** | **9.56** / **4.23** | 19.3 / 20.2 |
| LibreSpeed · Chrome | 954.5 / 943.5 | 9.35 / 3.24 | 17.0 / 9.4 |
| LibreSpeed Go backend · Chrome | 953.5 / 951.0 | 9.23 / 3.23 | 16.9 / 9.7 |
| LibreSpeed Rust backend · Chrome | 954.5 / 947.0 | 9.18 / 3.19 | 17.1 / 9.4 |
| OpenSpeedTest · Chrome | 949.6 / 948.7 | 9.32 / 3.31 | **19.6** / **21.5** |
| Graphite Meter Terminal | **956.9** / 956.2 | **9.56** / **9.56** | 19.2 / 19.3 |
| Graphite Meter Terminal without loaded latency | 956.8 / **956.5** | **9.56** / **9.56** | **19.4** / **19.4** |
| LibreSpeed CLI | 943.3 / 869.6 | 9.36 / 8.08 | 11.3 / 11.8 |
| iperf3 (reference) | 956.4 / 956.3 | 9.56 / 9.56 | 12.9 / 12.8 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.82 Gbit/s** (middle 50% +0.62 to +0.89). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 4.14 [3.61, 4.60] (n=15) | -56.7 [-62.2, -52.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 4.23 [3.73, 4.78] (n=15) | -55.8 [-61.0, -50.0] (n=15) |
| LibreSpeed · Chrome | 3.24 [2.82, 3.76] (n=15) | -66.2 [-70.5, -60.7] (n=15) |
| LibreSpeed Go backend · Chrome | 3.23 [2.80, 3.77] (n=15) | -66.2 [-70.8, -60.6] (n=15) |
| LibreSpeed Rust backend · Chrome | 3.19 [2.79, 3.75] (n=15) | -66.6 [-70.8, -60.8] (n=15) |
| OpenSpeedTest · Chrome | 3.31 [2.90, 3.88] (n=15) | -65.4 [-69.7, -59.4] (n=15) |
| Graphite Meter Browser · Firefox | 5.04 [4.35, 5.93] (n=15) | -47.3 [-54.5, -38.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | 5.45 [4.75, 6.22] (n=15) | -43.0 [-50.3, -34.9] (n=15) |
| LibreSpeed · Firefox | 4.17 [3.65, 4.87] (n=15) | -56.4 [-61.8, -49.1] (n=15) |
| LibreSpeed Go backend · Firefox | 4.25 [3.66, 4.62] (n=15) | -55.6 [-61.7, -51.7] (n=15) |
| LibreSpeed Rust backend · Firefox | 4.13 [3.64, 4.75] (n=15) | -56.8 [-62.0, -50.3] (n=15) |
| OpenSpeedTest · Firefox | 4.61 [3.83, 5.36] (n=15) | -51.8 [-60.0, -44.0] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.08 [7.78, 8.15] (n=15) | -15.5 [-18.6, -14.8] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.0 minutes apart (maximum 9.6).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **-0.1** [-0.2, -0.1] (n=15) | -0.1 [-1.9, +0.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.2 [-0.3, -0.1] (n=15) | **0.0** [-1.6, +0.1] (n=15) |
| LibreSpeed · Chrome | -0.2 [-0.4, 0.0] (n=15) | -1.3 [-4.9, -0.8] (n=15) |
| LibreSpeed Go backend · Chrome | -0.3 [-0.4, 0.0] (n=15) | -0.4 [-2.6, -0.2] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.2 [-0.3, -0.1] (n=15) | -1.0 [-4.0, -0.3] (n=15) |
| OpenSpeedTest · Chrome | -0.7 [-0.8, -0.6] (n=15) | -0.8 [-6.3, -0.3] (n=15) |
| Graphite Meter Browser · Firefox | -1.3 [-2.5, -0.6] (n=15) | **-0.1** [-2.8, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | **-0.8** [-1.7, -0.5] (n=15) | **-0.1** [-1.4, 0.0] (n=15) |
| LibreSpeed · Firefox | -3.1 [-6.4, -1.8] (n=15) | -3.4 [-5.8, -2.9] (n=15) |
| LibreSpeed Go backend · Firefox | -4.0 [-5.3, -2.8] (n=15) | -3.2 [-5.9, -2.6] (n=15) |
| LibreSpeed Rust backend · Firefox | -3.7 [-6.0, -2.9] (n=15) | -3.5 [-5.8, -3.2] (n=15) |
| OpenSpeedTest · Firefox | -1.0 [-2.9, -0.3] (n=15) | -1.0 [-6.6, +0.2] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| LibreSpeed CLI | -1.4 [-1.5, -1.3] (n=15) | -9.1 [-9.4, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 13.1 / 5.6 | 28.6 / 14.3 | 1.77 |
| Graphite Meter without loaded latency · Chrome | **13.6** / **5.9** | 28.7 / 14.7 | 1.60 |
| LibreSpeed · Chrome | 10.0 / 4.1 | 16.9 / 11.2 | 2.12 |
| LibreSpeed Go backend · Chrome | 10.0 / 4.1 | 16.5 / 11.1 | 2.11 |
| LibreSpeed Rust backend · Chrome | 9.7 / 4.0 | 16.8 / 11.2 | 2.13 |
| OpenSpeedTest · Chrome | 9.3 / 4.2 | 17.2 / 11.7 | 2.17 |
| Graphite Meter Browser · Firefox | 4.7 / 6.5 | 8.0 / 18.8 | 2.70 |
| Graphite Meter without loaded latency · Firefox | **5.1** / **6.9** | 8.4 / 19.4 | 2.35 |
| LibreSpeed · Firefox | 2.1 / 4.6 | 3.2 / 8.8 | 4.73 |
| LibreSpeed Go backend · Firefox | 2.0 / 4.5 | 3.5 / 8.8 | 4.79 |
| LibreSpeed Rust backend · Firefox | 2.0 / 4.6 | 3.4 / 8.6 | 4.80 |
| OpenSpeedTest · Firefox | 2.5 / 5.0 | 5.9 / 9.4 | 4.43 |
| Graphite Meter Terminal | 45.6 / **75.3** | 88.8 / 175.2 | 0.19 |
| Graphite Meter Terminal without loaded latency | **45.9** / 75.1 | 89.5 / 175.9 | 0.19 |
| LibreSpeed CLI | 28.0 / 18.2 | 50.9 / 26.8 | 0.35 |
| iperf3 (reference) | 30.0 / 43.4 | 63.4 / 96.9 | 0.29 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 3/3 on AWS-kernel VMs, 12/12 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 3 | 54.9 | 55.2 | 15.4 | 41.3 | 3/3 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 95.6 | 95.6 | 23.8 | 74.5 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 6 | 75.1 | 74.8 | 17.9 | 42.7 | 6/6 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 77.1 | 77.1 | 22.4 | 56.4 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 3 | 171.5 | 171.6 | 26.1 | 94.2 | 3/3 |
| Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (7.0.0-1020-azure) | 1 | 77.6 | 76.9 | 21.9 | 57.6 | 1/1 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **5.8 / 6.0 s** (Chrome) and **11.3 / 7.2 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.6 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.1 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 955.5 / 955.2 | 0.241 | 0.416 | 24.8 |
| Graphite Meter without loaded latency · Chrome | 954.6 / 955.6 | 0.211 | **0.407** | 25.1 |
| LibreSpeed · Chrome | 954.5 / 943.5 | 0.483 | 6.207 | 78.4 |
| LibreSpeed Go backend · Chrome | 953.5 / 951.0 | 0.435 | 5.917 | 48.1 |
| LibreSpeed Rust backend · Chrome | 954.5 / 947.0 | 0.371 | 4.136 | **22.6** |
| OpenSpeedTest · Chrome | 949.6 / 948.7 | **0.207** | 3.651 | 29.5 |
| Graphite Meter Terminal | 956.9 / 956.2 | **0.223** | 0.355 | 25.8 |
| Graphite Meter Terminal without loaded latency | 956.8 / 956.5 | **0.223** | **0.343** | **25.6** |
| LibreSpeed CLI | 943.3 / 869.6 | 0.338 | 2.702 | 66.8 |
| iperf3 (reference) | 956.4 / 956.3 | 0.233 | 6.778 | 19.3 |
| Graphite Meter Browser · Firefox | 944.1 / 955.7 | 0.216 | 0.595 | 25.1 |
| Graphite Meter without loaded latency · Firefox | 949.0 / 955.4 | **0.202** | **0.567** | **24.8** |
| LibreSpeed · Firefox | 927.0 / 923.0 | 0.573 | 6.020 | 83.5 |
| LibreSpeed Go backend · Firefox | 918.5 / 925.5 | 0.543 | 5.566 | 51.7 |
| LibreSpeed Rust backend · Firefox | 921.5 / 922.5 | 0.495 | 3.946 | 26.4 |
| OpenSpeedTest · Firefox | 947.1 / 947.2 | 0.281 | 4.346 | 29.3 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.8 / 6.0 | 0.16 | 0.37 | 0.57 |
| Graphite Meter without loaded latency · Chrome | 6.8 / 5.9 | 0.15 | 0.31 | 0.50 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.41 | 6.45 | 6.88 |
| LibreSpeed Go backend · Chrome | 7.0 / 8.5 | 0.37 | 6.12 | 6.40 |
| LibreSpeed Rust backend · Chrome | 7.0 / 8.5 | 0.31 | 4.28 | 4.60 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.37 | 5.61 | 5.91 |
| Graphite Meter Terminal | 11.4 / 11.6 | 0.31 | 0.50 | 0.82 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.5 | 0.31 | 0.49 | 0.83 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.66 | 4.82 | 5.64 |
| iperf3 (reference) | 12.1 / 12.1 | 0.35 | 10.16 | 10.59 |
| Graphite Meter Browser · Firefox | 11.3 / 7.2 | 0.26 | 0.48 | 0.76 |
| Graphite Meter without loaded latency · Firefox | 11.3 / 7.7 | 0.26 | 0.51 | 0.77 |
| LibreSpeed · Firefox | 6.9 / 8.2 | 0.46 | 5.68 | 6.25 |
| LibreSpeed Go backend · Firefox | 6.9 / 8.2 | 0.45 | 5.34 | 5.80 |
| LibreSpeed Rust backend · Firefox | 6.9 / 8.2 | 0.41 | 3.80 | 4.21 |
| OpenSpeedTest · Firefox | 14.8 / 12.5 | 0.51 | 6.66 | 7.09 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.5 [-1.2, +0.4] (n=15) | +0.8 [-0.5, +3.4] (n=15) | -0.020 [-0.061, +0.007] (n=15) | -0.009 [-0.032, -0.002] (n=15) | -0.04 [-0.07, 0.00] (n=15) |
| 1 Gbit/s | Firefox | +3.6 [+1.1, +7.6] (n=15) | +0.7 [-0.9, +13.0] (n=15) | -0.009 [-0.021, +0.019] (n=15) | -0.024 [-0.048, -0.005] (n=15) | -0.06 [-0.28, -0.01] (n=15) |
| 1 Gbit/s | Terminal | -0.5 [-1.0, +0.1] (n=15) | +0.3 [+0.1, +0.4] (n=15) | -0.001 [-0.030, +0.011] (n=15) | -0.009 [-0.028, +0.016] (n=15) | -0.06 [-0.07, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.001 [-0.003, 0.000] (n=15) | -0.06 [-0.11, -0.04] (n=15) |
| Unshaped | Terminal | +115.0 [-945.0, +305.0] (n=15) | +45.0 [-107.5, +380.0] (n=15) | 0.000 [-0.001, +0.004] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.09 [-0.13, -0.07] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.2 | 967.4 | 931.8 [923.7, 939.8] (n=15) | 8/30 |
| Graphite Meter without loaded latency · Chrome | 955.6 | 967.8 | 935.6 [931.5, 941.1] (n=15) | 9/30 |
| LibreSpeed · Chrome | 943.5 | 964.3 | 955.9 [919.5, 958.6] (n=15) | 2/30 |
| LibreSpeed Go backend · Chrome | 951.0 | 965.1 | 954.5 [936.1, 962.5] (n=15) | 4/30 |
| LibreSpeed Rust backend · Chrome | 947.0 | 964.4 | 943.7 [919.6, 954.7] (n=15) | 7/30 |
| OpenSpeedTest · Chrome | 948.7 | 963.2 | 967.3 [921.4, 974.7] (n=15) | 6/30 |
| Graphite Meter Browser · Firefox | 955.7 | 968.3 | 933.2 [921.5, 946.5] (n=15) | 11/30 |
| Graphite Meter without loaded latency · Firefox | 955.4 | 967.6 | 943.5 [930.2, 952.8] (n=15) | 10/30 |
| LibreSpeed · Firefox | 923.0 | 963.7 | 917.4 [897.0, 931.1] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 925.5 | 964.5 | 924.7 [904.4, 932.0] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 922.5 | 963.6 | 924.6 [901.9, 930.6] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 947.2 | 964.0 | 953.8 [912.6, 963.5] (n=15) | 10/30 |
| Graphite Meter Terminal | 956.2 | 971.9 | 978.1 [977.4, 981.6] (n=15) | 13/30 |
| Graphite Meter Terminal without loaded latency | 956.5 | 971.7 | 985.0 [982.9, 986.0] (n=15) | 20/30 |
| LibreSpeed CLI | 869.6 | 961.2 | 934.6 [925.2, 938.9] (n=15) | 0/30 |
| iperf3 (reference) | 956.3 | 968.8 | 984.0 [981.6, 986.7] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 31.1 | 29.4 [29.4, 29.5] (n=15) | 15/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 31.1 | 29.4 [29.4, 29.4] (n=15) | 16/30 |
| LibreSpeed · Chrome | 29.6 | 31.1 | 29.8 [29.7, 29.8] (n=15) | 27/30 |
| LibreSpeed Go backend · Chrome | 28.9 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 20/30 |
| LibreSpeed Rust backend · Chrome | 28.5 | 31.1 | 29.8 [29.8, 29.8] (n=15) | 12/30 |
| OpenSpeedTest · Chrome | 30.7 | 31.1 | 29.7 [29.6, 29.7] (n=15) | 30/30 |
| Graphite Meter Browser · Firefox | 28.7 | 31.1 | 29.4 [29.3, 29.4] (n=15) | 21/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 31.1 | 29.3 [29.3, 29.4] (n=15) | 17/30 |
| LibreSpeed · Firefox | 28.9 | 31.1 | 29.8 [29.7, 29.8] (n=15) | 19/30 |
| LibreSpeed Go backend · Firefox | 29.1 | 31.2 | 29.8 [29.7, 29.8] (n=15) | 22/30 |
| LibreSpeed Rust backend · Firefox | 28.8 | 31.1 | 29.8 [29.8, 29.8] (n=15) | 25/30 |
| OpenSpeedTest · Firefox | 30.9 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 31.2 | 29.6 [29.4, 29.7] (n=15) | 19/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 31.2 | 29.6 [29.6, 29.7] (n=15) | 20/30 |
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
| Graphite Meter Browser · Chrome | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.2 [+0.1, +0.2] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.2, +0.2] (n=15) | +0.2 [+0.2, +0.2] (n=15) | -0.1 [-0.1, +0.1] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | +0.8 [+0.4, +0.9] (n=15) | +0.9 [+0.6, +0.9] (n=15) | +0.8 [+0.4, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+1.4, +1.9] (n=15) | +1.4 [+0.9, +1.9] (n=15) | +1.4 [+1.3, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +1.4 [+0.9, +1.4] (n=15) | +1.4 [+0.9, +1.8] (n=15) | +1.3 [+0.9, +1.8] (n=15) |
| LibreSpeed Rust backend · Firefox | +1.4 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+1.1, +1.8] (n=15) |
| OpenSpeedTest · Firefox | +0.4 [+0.3, +0.4] (n=15) | +0.9 [+0.6, +0.9] (n=15) | +0.8 [+0.8, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 178.0 / 170.1 | 191.9 / 188.9 |
| Graphite Meter without loaded latency · Chrome | — / 170.2 | — / 186.4 |
| Graphite Meter Browser · Firefox | 187.5 / 174.7 | 193.2 / 186.7 |
| Graphite Meter without loaded latency · Firefox | — / 163.0 | — / 188.9 |
| Graphite Meter Terminal | 180.0 / 173.3 | 198.5 / 193.1 |
| Graphite Meter Terminal without loaded latency | — / 175.3 | — / 194.6 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +5.1 [+3.7, +5.7] (n=15) | +4.6 [+2.6, +5.9] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +10.9 [+9.3, +12.3] (n=15) | +6.3 [+5.0, +6.8] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +5.9 [+5.2, +7.0] (n=15) | +5.7 [+3.6, +6.5] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.8, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.8, LibreSpeed CLI 1.0.15. Browsers: chrome 158.0.8127.107, firefox 161.0.1.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.2 (20.1) | 20.5 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.7, 96.0] | +0.2 % | 95.6 [95.6, 95.8] | -0.0 % | 20.1 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 95.9] | +0.3 % | 95.7 [95.6, 95.8] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.7 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.0 (20.1) | 23.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.5, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.7 [95.6, 95.8] | +0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.3 [95.2, 95.4] | -0.4 % | 96.1 [95.4, 96.9] | +0.5 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.9 [91.4, 93.0] | -3.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.8 [95.2, 96.7] | +0.2 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.3] | -0.4 % | 95.1 [94.6, 95.6] | -0.6 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.4 [95.1, 95.7] | -0.3 % | 95.7 [94.8, 96.3] | +0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 95.0 [94.7, 95.8] | -0.7 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.4 [95.2, 95.5] | -0.3 % | 95.5 [94.9, 96.0] | -0.2 % | 21.5 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 96.0 [95.2, 96.2] | +0.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 96.2 [95.7, 96.5] | +0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 955.7 [954.7, 956.3] | -0.1 % | 955.3 [933.1, 955.9] | -0.1 % | 20.2 (20.1) | 21.7 (n/a) | 20.8 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.7 [956.4, 957.5] | +0.0 % | 956.3 [956.0, 956.5] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [951.9, 953.2] | -0.3 % | 953.2 [953.0, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 938.1 [938.0, 938.3] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.5 [956.4, 957.1] | +0.0 % | 956.4 [956.2, 956.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 946.4 [930.4, 950.5] | -1.1 % | 955.5 [919.3, 956.4] | -0.1 % | 20.0 (20.1) | 39.0 (n/a) | 22.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.8 [947.6, 951.1] | -0.6 % | 936.6 [883.7, 943.6] | -2.1 % | 20.2 (20.1) | 20.7 (n/a) | 23.2 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 948.9 [947.5, 953.6] | n/a | 736.5 [632.6, 819.9] | n/a | 20.2 (20.1) | 20.5 (n/a) | 23.8 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.2 [953.8, 955.4] | -0.2 % | 955.6 [935.2, 956.1] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 948.7 [938.4, 951.1] | -0.8 % | 955.4 [937.9, 956.6] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 947.0 [942.3, 952.4] | n/a | 678.1 [544.5, 788.6] | n/a | 20.4 (20.1) | 20.6 (n/a) | 22.2 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.2, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [951.3, 956.8] | -0.3 % | 941.0 [895.0, 950.8] | -1.6 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 943.8 [942.8, 944.3] | -1.3 % | 869.4 [866.7, 871.3] | -9.1 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 928.0 [883.5, 941.8] | -3.0 % | 921.0 [900.0, 930.5] | -3.7 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 956.8] | -0.3 % | 952.5 [931.8, 954.0] | -0.4 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 915.0 [893.8, 940.5] | -4.3 % | 925.5 [894.8, 930.8] | -3.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 943.0 [933.0, 946.8] | -1.4 % | 414.5 [412.0, 416.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 947.0 [914.5, 955.5] | -1.0 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 917.5 [895.5, 939.5] | -4.1 % | 920.0 [895.0, 928.8] | -3.8 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 950.0 [948.7, 951.6] | -0.7 % | 946.4 [884.0, 954.0] | -1.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 945.6 [924.5, 953.4] | -1.1 % | 950.9 [871.9, 960.8] | -0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 947.8 [945.3, 950.2] | -0.9 % | 929.3 [871.4, 935.7] | -2.8 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.0 [9556.8, 9563.7] | -0.0 % | 4137.2 [3465.9, 4695.5] | -56.7 % | 2.1 (2.1) | 3.1 (n/a) | 4.2 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9520.0 [8070.0, 9530.0] | -0.5 % | 9525.0 [8257.5, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6780.0 [5325.0, 6890.0] | n/a | 6905.0 [5600.0, 7177.5] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 4313.4 [3611.4, 4935.2] | -54.9 % | 5051.6 [4092.6, 6076.3] | -47.2 % | 2.0 (2.1) | 29.3 (n/a) | 82.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 5230.2 [3975.3, 6409.9] | -45.3 % | 2610.3 [2098.4, 3656.6] | -72.7 % | 2.1 (2.1) | 2.6 (n/a) | 3.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 1859.4 [1486.7, 2229.2] | n/a | 764.3 [646.7, 961.9] | n/a | 2.1 (2.1) | 2.5 (n/a) | 5.6 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.3 [9549.5, 9565.1] | -0.0 % | 4242.0 [3532.2, 4796.6] | -55.6 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 4499.0 [3697.6, 5261.7] | -53.0 % | 5443.0 [4433.1, 6252.1] | -43.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 1919.4 [1547.3, 2292.5] | n/a | 698.3 [587.0, 874.4] | n/a | 2.2 (2.1) | 2.6 (n/a) | 4.4 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9314.5 [8340.5, 9480.0] | -2.6 % | 3226.5 [2641.8, 3771.3] | -66.3 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.4 [9354.8, 9356.2] | -2.2 % | 8078.1 [7705.9, 8125.5] | -15.5 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2077.5 [1757.5, 2411.8] | -78.3 % | 4173.0 [3522.0, 5130.8] | -56.4 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9234.5 [8412.3, 9471.3] | -3.4 % | 3205.0 [2614.5, 3809.5] | -66.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2034.0 [1916.8, 2536.3] | -78.7 % | 4183.5 [3526.5, 4724.8] | -56.3 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4094.0 [3676.5, 4368.8] | -57.2 % | 2469.0 [1979.5, 3137.0] | -74.2 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9282.0 [8376.0, 9420.0] | -2.9 % | 3179.0 [2642.8, 3782.8] | -66.8 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2125.0 [1787.5, 2425.3] | -77.8 % | 4138.0 [3484.0, 4865.3] | -56.7 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9332.7 [8637.0, 9529.7] | -2.4 % | 3306.1 [2724.1, 3922.3] | -65.4 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 29/30 | payload | 2622.3 [2163.1, 2984.6] | -72.6 % | 4586.7 [3724.9, 4806.3] | -52.0 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 4332.0 [3403.3, 5238.9] | -54.7 % | 2458.2 [1973.5, 3402.9] | -74.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

- OpenSpeedTest, firefox, rep 1: timeout: ToolTimeoutError: timed out waiting for: document.getElementById("oDoLiveStatus")?.textContent.trim() === "All done"

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 181.1 (177.7) | 194.2 (188.7) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.1 (20.1) | 178.5 (173.1) | 198.0 (193.9) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (175.4) | n/a (193.8) |
| Graphite Meter Browser, firefox | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 186.5 (178.2) | 194.5 (188.2) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (177.0) | n/a (188.6) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (170.2) | n/a (188.7) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.2 % | n/a (20.1) | n/a (177.6) | n/a (187.4) |
| LibreSpeed, chrome | 30/30 | payload | 286.5 [286.0, 287.0] | -0.1 % | 30.0 [29.1, 30.0] | +4.6 % | 20.3 (20.1) | n/a (162.1) | n/a (186.1) |
| LibreSpeed CLI | 30/30 | payload | 283.9 [283.0, 284.2] | -1.1 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (171.4) | n/a (172.6) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [284.3, 287.0] | -0.3 % | 29.1 [28.5, 29.3] | +1.6 % | 22.0 (20.1) | n/a (159.6) | n/a (186.4) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 287.0 [285.3, 287.0] | +0.0 % | 29.1 [28.4, 29.7] | +1.2 % | 20.1 (20.1) | n/a (161.3) | n/a (167.7) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 286.0 [284.0, 286.8] | -0.3 % | 29.3 [28.5, 29.4] | +2.1 % | 21.0 (20.1) | n/a (159.7) | n/a (186.1) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 287.0 [286.0, 287.0] | +0.0 % | 28.3 [28.0, 28.9] | -1.4 % | 20.1 (20.1) | n/a (154.5) | n/a (169.4) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.0 [28.8, 29.3] | +1.1 % | 21.0 (20.1) | n/a (151.8) | n/a (187.7) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.6 [286.1, 287.4] | -0.1 % | 31.4 [30.0, 31.6] | +9.4 % | 21.0 (20.1) | n/a (160.1) | n/a (195.9) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.3 [285.6, 287.6] | -0.2 % | 31.3 [29.7, 31.6] | +8.9 % | 20.0 (20.1) | n/a (159.1) | n/a (196.2) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.2 [18.6, 20.1] | n/a | 20.2 [19.1, 21.1] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.4 [18.8, 19.8] | n/a | 19.4 [18.9, 20.1] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.3 [18.9, 20.1] | n/a | 19.5 [19.2, 20.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.7 [18.8, 20.2] | n/a | 20.1 [19.6, 21.0] | n/a | 40.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.5 [18.9, 20.0] | n/a | 20.4 [19.6, 21.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.1 [18.4, 19.6] | n/a | 19.7 [19.3, 20.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.9 [12.5, 13.4] | n/a | 12.8 [12.3, 13.4] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.7 [16.2, 17.4] | n/a | 9.5 [9.0, 10.1] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.0 [10.7, 11.9] | n/a | 11.8 [11.3, 12.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.9 [20.4, 22.6] | n/a | 9.7 [9.2, 10.2] | n/a | 41.5 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.7 [15.8, 17.7] | n/a | 9.5 [8.9, 10.2] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.1 [20.2, 22.0] | n/a | 9.6 [8.8, 9.8] | n/a | 41.5 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 17.0 [16.3, 17.8] | n/a | 9.4 [9.3, 9.6] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 21.1 [20.0, 21.9] | n/a | 9.3 [9.1, 9.6] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.4 [18.9, 20.3] | n/a | 21.8 [20.1, 23.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 18.7 [18.2, 19.7] | n/a | 21.3 [20.8, 22.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 84.0 [79.6, 91.9] | n/a | 99.0 [92.8, 108.4] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 88.3 [84.1, 99.1] | n/a | 89.8 [84.9, 95.1] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 14.7 [13.5, 18.0] | n/a | 14.1 [12.6, 16.2] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 95.7 [73.7, 126.0] | n/a | 139.5 [107.8, 162.7] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 87.3 [79.1, 93.9] | n/a | 88.1 [85.1, 90.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 89.8 [86.3, 95.9] | n/a | 102.7 [93.7, 109.6] | n/a | 40.0 (40.1) | 41.5 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.0 [12.7, 18.0] | n/a | 14.8 [11.7, 16.9] | n/a | 40.3 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 87.4 [69.7, 112.4] | n/a | 27.2 [23.2, 30.9] | n/a | 40.3 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 87.8 [81.0, 96.0] | n/a | 103.0 [95.6, 109.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 89.0 [81.9, 97.2] | n/a | 99.9 [93.7, 107.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 94.9 [87.7, 114.9] | n/a | 28.1 [23.9, 32.6] | n/a | 40.4 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| iperf3 (reference) | 30/30 | payload | 49.8 [48.2, 51.3] | n/a | 49.1 [48.0, 52.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 104.5 [87.4, 115.0] | n/a | 38.5 [34.9, 42.1] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 54.2 [49.0, 63.6] | n/a | 47.9 [43.5, 54.2] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 129.5 [115.3, 148.8] | n/a | 39.9 [36.2, 43.9] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 102.5 [87.1, 118.5] | n/a | 59.7 [49.9, 79.5] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 146.0 [121.3, 156.0] | n/a | 36.4 [33.7, 41.0] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.5 [11.1, 14.0] | n/a | 11.8 [11.1, 12.8] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 115.0 [95.3, 127.8] | n/a | 64.5 [54.6, 82.8] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 138.0 [117.0, 160.5] | n/a | 39.7 [34.7, 43.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 79.0 [74.8, 85.2] | n/a | 94.7 [85.7, 98.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.8 [72.7, 83.2] | n/a | 99.0 [93.5, 102.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 12.3 [10.6, 13.9] | n/a | 15.9 [12.9, 17.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 270.7 [264.2, 281.8] | n/a | 262.6 [256.4, 267.3] | n/a | 160.3 (160.1) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 282.8 [280.1, 284.5] | n/a | 282.8 [279.6, 284.8] | n/a | 160.0 (160.1) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 274.3 [270.3, 276.7] | n/a | 282.6 [279.2, 284.4] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 276.9 [261.7, 284.9] | n/a | 263.5 [258.8, 267.3] | n/a | 160.0 (160.1) | 163.3 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 277.4 [269.4, 279.5] | n/a | 253.2 [249.7, 256.0] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 273.9 [265.0, 278.9] | n/a | 255.0 [251.7, 257.8] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 221.1 [202.0, 232.7] | n/a | 217.9 [202.9, 234.0] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 270.5 [266.3, 273.5] | n/a | 234.0 [226.0, 239.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 224.7 [220.7, 231.8] | n/a | 122.6 [122.2, 123.1] | n/a | 160.2 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 273.0 [270.0, 276.8] | n/a | 231.0 [227.0, 236.8] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 271.0 [268.0, 273.0] | n/a | 231.0 [222.3, 234.8] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 273.0 [270.3, 277.0] | n/a | 230.5 [220.5, 239.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 273.0 [269.5, 276.0] | n/a | 232.0 [225.5, 237.8] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 275.0 [271.0, 277.0] | n/a | 225.5 [220.3, 233.8] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 268.3 [264.9, 271.4] | n/a | 274.1 [269.2, 279.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 270.9 [263.4, 274.2] | n/a | 276.3 [273.5, 279.8] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.8 [80.7, 81.3] | n/a | 20.4 (20.1) | 20.5 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.9] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 81.3 [80.8, 81.5] | n/a | 20.0 (20.1) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.8 [80.7, 81.1] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.9 [80.8, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 74.9 [74.7, 75.0] | n/a | 75.2 [75.1, 75.3] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 78.0] | n/a | 71.3 [70.1, 71.4] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.8, 69.2] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.2 [80.0, 80.4] | n/a | 69.9 [69.8, 70.4] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.6 [72.3, 72.7] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.1 [79.9, 80.2] | n/a | 69.9 [69.8, 70.4] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.8 [71.2, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.0 [69.9, 70.9] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 80.8 [80.3, 81.2] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.9 [80.6, 82.3] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 954.3 [939.4, 956.3] | -0.2 % | 926.5 [863.9, 948.4] | -3.1 % | 20.4 (20.1) | 23.1 (n/a) | 32.3 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 949.2 [937.9, 953.4] | -0.8 % | 954.1 [913.9, 955.8] | -0.2 % | 21.0 (20.1) | 39.5 (n/a) | 26.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 953.6 [936.2, 955.2] | -0.3 % | 933.9 [869.5, 944.0] | -2.4 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 953.1 [935.0, 954.8] | -0.3 % | 955.2 [925.7, 956.3] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.4 [955.9, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 951.5 [947.3, 953.8] | -0.5 % | 902.0 [862.5, 923.5] | -5.7 % | 20.6 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 916.0 [882.3, 931.0] | -4.2 % | 878.5 [865.0, 890.0] | -8.1 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 950.5 [948.8, 951.8] | -0.6 % | 919.3 [849.9, 925.3] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 944.7 [938.4, 950.7] | -1.2 % | 918.8 [874.5, 928.6] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.8 [382.4, 383.2] | +0.1 % | 20.2 (20.1) | 20.7 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.8 [382.5, 383.1] | +0.1 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.6, 382.6] | +0.0 % | 382.9 [382.5, 383.1] | +0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.2, 382.6] | -0.0 % | 382.6 [382.5, 383.2] | -0.0 % | 20.0 (20.1) | 25.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.5, 383.2] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.7 [382.5, 383.2] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 13569.3 [10551.8, 17098.6] | 5620.8 [4507.6, 6753.0] | 0.08 | 12 | 1.73 |
| Graphite Meter Terminal | 30/30 | 45455.0 [36970.0, 58232.5] | 75345.0 [62100.0, 90740.0] | 0.12 | 16 | 0.19 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 14430.0 [11720.0, 16067.5] | 16630.0 [11982.5, 17750.0] | 0.49 | 8 | 0.42 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7700.0 [6165.0, 7777.5] | 7600.0 [6582.5, 8197.5] | 0.94 | 11 | 0.94 |
| Graphite Meter Terminal without loaded latency | 30/30 | 45595.0 [37152.5, 57470.0] | 75260.0 [63187.5, 90517.5] | 0.12 | 15 | 0.19 |
| Graphite Meter Browser, firefox | 30/30 | 4737.2 [4013.8, 5621.6] | 6568.7 [5254.8, 7945.0] | 0.17 | 12 | 2.67 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 13707.2 [10546.6, 17493.2] | 5866.2 [4743.4, 7082.1] | 0.08 | 12 | 1.58 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 5071.0 [4252.7, 5938.9] | 6921.2 [5730.8, 8237.1] | 0.17 | 12 | 2.35 |
| iperf3 (reference) | 30/30 | 29902.7 [27196.9, 40392.2] | 43455.6 [42065.8, 70207.3] | 0.20 | 12 | 0.29 |
| LibreSpeed, chrome | 30/30 | 10040.5 [8863.8, 11336.0] | 4144.5 [3437.3, 5138.0] | 0.30 | 80 | 2.11 |
| LibreSpeed CLI | 30/30 | 28141.3 [27134.4, 44976.7] | 18133.7 [16111.2, 22947.2] | 0.33 | 69 | 0.35 |
| LibreSpeed, firefox | 30/30 | 2102.5 [1792.5, 2523.5] | 4611.5 [3856.3, 5405.5] | 0.34 | 84 | 4.73 |
| LibreSpeed Go backend, chrome | 30/30 | 10074.5 [8713.0, 11596.0] | 4157.0 [3396.3, 5049.5] | 0.33 | 48 | 2.08 |
| LibreSpeed Go backend, firefox | 30/30 | 2049.5 [1748.8, 2292.3] | 4500.0 [3811.3, 5403.0] | 0.35 | 52 | 4.77 |
| LibreSpeed Rust backend, chrome | 30/30 | 9833.5 [8913.8, 11590.8] | 4036.0 [3290.5, 5050.3] | 0.23 | 22 | 2.16 |
| LibreSpeed Rust backend, firefox | 30/30 | 2013.0 [1670.3, 2331.5] | 4541.5 [3822.3, 5318.8] | 0.25 | 26 | 4.78 |
| OpenSpeedTest, chrome | 30/30 | 9326.0 [7928.4, 10884.2] | 4269.4 [3514.8, 5282.4] | 0.19 | 21 | 2.15 |
| OpenSpeedTest, firefox | 29/30 | 2572.9 [2126.1, 2929.9] | 5001.1 [4275.2, 5307.2] | 0.28 | 21 | 4.46 |
