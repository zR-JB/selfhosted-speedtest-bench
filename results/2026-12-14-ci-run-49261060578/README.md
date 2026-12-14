# GitHub runner benchmark, 14.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at af1bb650840b04ec0402d6aff42c4739bcd7d4c8](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/af1bb650840b04ec0402d6aff42c4739bcd7d4c8) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/49261060578)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-12-ci-run-48934854321)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 49261060578 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 49261060578 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.12 |
| Graphite Meter without loaded latency | 0.14.12 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.12 |
| Graphite Meter Terminal without loaded latency | 0.14.12 |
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
| Graphite Meter Browser · Chrome | **955.5** / 955.8 | **9.56** / 6.39 | **19.5** / 20.8 |
| Graphite Meter without loaded latency · Chrome | 954.9 / **956.1** | **9.56** / **6.65** | 18.5 / 20.6 |
| LibreSpeed · Chrome | 955.0 / 944.0 | 9.53 / 5.13 | 17.1 / 9.9 |
| LibreSpeed Go backend · Chrome | 954.0 / 944.0 | 9.54 / 5.13 | 17.2 / 9.7 |
| LibreSpeed Rust backend · Chrome | 953.0 / 949.5 | 9.51 / 5.15 | 16.8 / 9.6 |
| OpenSpeedTest · Chrome | 953.1 / 949.0 | 9.55 / 5.39 | 19.4 / **21.1** |
| Graphite Meter Terminal | **956.6** / **956.6** | **9.56** / **9.56** | **19.2** / **19.7** |
| Graphite Meter Terminal without loaded latency | 956.5 / 956.4 | **9.56** / **9.56** | 19.1 / 19.0 |
| LibreSpeed CLI | 939.7 / 871.1 | 9.36 / 8.17 | 10.7 / 12.3 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 13.1 / 12.9 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+0.87 Gbit/s** (middle 50% +0.42 to +1.16). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.39 [3.87, 6.59] (n=15) | -33.2 [-59.6, -31.1] (n=15) |
| Graphite Meter without loaded latency · Chrome | 6.65 [4.24, 6.80] (n=15) | -30.5 [-55.6, -28.9] (n=15) |
| LibreSpeed · Chrome | 5.13 [3.39, 5.22] (n=15) | -46.4 [-64.5, -45.4] (n=15) |
| LibreSpeed Go backend · Chrome | 5.13 [3.41, 5.25] (n=15) | -46.4 [-64.3, -45.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 5.15 [3.37, 5.23] (n=15) | -46.2 [-64.8, -45.4] (n=15) |
| OpenSpeedTest · Chrome | 5.39 [3.50, 5.48] (n=15) | -43.6 [-63.4, -42.8] (n=15) |
| Graphite Meter Browser · Firefox | 8.48 [4.60, 8.70] (n=15) | -11.3 [-51.9, -9.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | 8.60 [4.76, 8.92] (n=15) | -10.1 [-50.2, -6.7] (n=15) |
| LibreSpeed · Firefox | 5.75 [3.92, 6.06] (n=15) | -39.9 [-59.0, -36.6] (n=15) |
| LibreSpeed Go backend · Firefox | 5.74 [3.92, 6.08] (n=15) | -40.0 [-59.0, -36.5] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.68 [3.93, 5.98] (n=15) | -40.6 [-58.9, -37.4] (n=15) |
| OpenSpeedTest · Firefox | 6.34 [4.43, 6.62] (n=15) | -33.8 [-53.7, -30.8] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.17 [7.93, 8.20] (n=15) | -14.6 [-17.1, -14.3] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.2 minutes apart (maximum 9.4).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **-0.1** [-0.6, 0.0] (n=15) | -0.1 [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.2 [-0.3, -0.1] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed · Chrome | **-0.1** [-0.3, +0.2] (n=15) | -1.3 [-1.9, -1.1] (n=15) |
| LibreSpeed Go backend · Chrome | -0.3 [-0.3, -0.1] (n=15) | -1.3 [-1.8, -0.2] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.4 [-0.5, -0.1] (n=15) | -0.7 [-1.3, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.3 [-0.7, -0.2] (n=15) | -0.7 [-2.1, -0.4] (n=15) |
| Graphite Meter Browser · Firefox | -0.3 [-3.9, -0.2] (n=15) | **0.0** [-0.7, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | **-0.2** [-2.9, -0.1] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -1.1 [-4.3, -0.3] (n=15) | -3.0 [-4.4, -2.7] (n=15) |
| LibreSpeed Go backend · Firefox | -1.8 [-5.1, -0.9] (n=15) | -3.6 [-4.0, -3.1] (n=15) |
| LibreSpeed Rust backend · Firefox | -2.1 [-5.4, -0.7] (n=15) | -4.1 [-4.7, -3.0] (n=15) |
| OpenSpeedTest · Firefox | -0.5 [-0.9, -0.1] (n=15) | -0.9 [-1.6, -0.5] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.7 [-2.0, -1.4] (n=15) | -8.9 [-9.1, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 29.0 / 11.4 | 31.8 / 13.2 | 0.79 |
| Graphite Meter without loaded latency · Chrome | **29.8** / **13.0** | 33.0 / 14.2 | 0.70 |
| LibreSpeed · Chrome | 15.2 / 10.5 | 15.9 / 11.1 | 1.16 |
| LibreSpeed Go backend · Chrome | 15.4 / 10.7 | 16.8 / 11.2 | 1.14 |
| LibreSpeed Rust backend · Chrome | 15.2 / 10.6 | 16.1 / 11.1 | 1.17 |
| OpenSpeedTest · Chrome | 14.7 / 11.1 | 16.4 / 11.6 | 1.11 |
| Graphite Meter Browser · Firefox | **6.6** / 15.0 | 7.2 / 17.1 | 1.41 |
| Graphite Meter without loaded latency · Firefox | **6.6** / **15.7** | 7.2 / 17.2 | 1.25 |
| LibreSpeed · Firefox | 3.0 / 7.4 | 3.5 / 8.3 | 2.75 |
| LibreSpeed Go backend · Firefox | 3.0 / 7.4 | 3.4 / 8.0 | 2.72 |
| LibreSpeed Rust backend · Firefox | 3.0 / 7.3 | 3.4 / 8.3 | 2.75 |
| OpenSpeedTest · Firefox | 5.6 / 8.6 | 6.1 / 9.4 | 2.21 |
| Graphite Meter Terminal | 84.0 / 227.3 | 86.7 / 252.6 | 0.06 |
| Graphite Meter Terminal without loaded latency | **84.3** / **231.5** | 86.4 / 247.3 | 0.06 |
| LibreSpeed CLI | 48.0 / 25.6 | 50.4 / 27.1 | 0.25 |
| iperf3 (reference) | 61.4 / 88.9 | 63.7 / 96.5 | 0.13 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 8/8 on AWS-kernel VMs, 7/7 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 2 | 63.0 | 63.8 | 15.7 | 41.7 | 2/2 |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 94.9 | 98.4 | 24.3 | 73.8 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 2 | 85.3 | 87.9 | 17.3 | 42.8 | 2/2 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 2 | 93.4 | 90.9 | 22.8 | 56.0 | 2/2 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 8 | 235.3 | 234.2 | 26.3 | 93.9 | 8/8 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **6.5 / 6.5 s** (Chrome) and **8.9 / 6.6 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.4 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 955.5 / 955.8 | 0.256 | 0.303 | 15.6 |
| Graphite Meter without loaded latency · Chrome | 954.9 / 956.1 | 0.242 | **0.286** | **15.3** |
| LibreSpeed · Chrome | 955.0 / 944.0 | 0.510 | 6.308 | 77.9 |
| LibreSpeed Go backend · Chrome | 954.0 / 944.0 | 0.475 | 5.538 | 48.2 |
| LibreSpeed Rust backend · Chrome | 953.0 / 949.5 | 0.383 | 4.112 | 22.6 |
| OpenSpeedTest · Chrome | 953.1 / 949.0 | **0.181** | 3.714 | 29.5 |
| Graphite Meter Terminal | 956.6 / 956.6 | 0.099 | 0.217 | 15.8 |
| Graphite Meter Terminal without loaded latency | 956.5 / 956.4 | **0.090** | **0.204** | **15.6** |
| LibreSpeed CLI | 939.7 / 871.1 | 0.376 | 2.452 | 66.5 |
| iperf3 (reference) | 956.4 / 956.4 | 0.210 | 5.518 | 19.2 |
| Graphite Meter Browser · Firefox | 954.0 / 956.1 | 0.241 | 0.356 | 15.7 |
| Graphite Meter without loaded latency · Firefox | 954.7 / 955.7 | 0.275 | **0.345** | **15.5** |
| LibreSpeed · Firefox | 945.5 / 927.5 | 0.608 | 5.943 | 83.5 |
| LibreSpeed Go backend · Firefox | 939.5 / 921.5 | 0.547 | 5.543 | 51.8 |
| LibreSpeed Rust backend · Firefox | 936.0 / 917.5 | 0.542 | 4.046 | 26.3 |
| OpenSpeedTest · Firefox | 952.0 / 947.8 | **0.189** | 4.480 | 29.5 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.5 / 6.5 | 0.20 | 0.26 | 0.48 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.6 | 0.20 | 0.23 | 0.43 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.43 | 6.41 | 6.87 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.5 | 0.40 | 5.55 | 6.02 |
| LibreSpeed Rust backend · Chrome | 6.9 / 8.6 | 0.32 | 4.22 | 4.55 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.33 | 5.61 | 5.91 |
| Graphite Meter Terminal | 11.4 / 11.4 | 0.14 | 0.30 | 0.45 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.4 | 0.13 | 0.29 | 0.41 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.73 | 4.42 | 5.11 |
| iperf3 (reference) | 12.1 / 12.2 | 0.32 | 8.36 | 8.67 |
| Graphite Meter Browser · Firefox | 8.9 / 6.6 | 0.24 | 0.29 | 0.53 |
| Graphite Meter without loaded latency · Firefox | 7.7 / 6.6 | 0.24 | 0.28 | 0.54 |
| LibreSpeed · Firefox | 6.8 / 8.1 | 0.49 | 5.63 | 6.17 |
| LibreSpeed Go backend · Firefox | 6.8 / 8.1 | 0.45 | 5.32 | 5.78 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.2 | 0.44 | 3.84 | 4.21 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.34 | 6.67 | 6.97 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | +0.2 [-1.0, +3.4] (n=15) | +0.6 [-0.1, +1.2] (n=15) | -0.003 [-0.043, +0.013] (n=15) | -0.011 [-0.024, +0.021] (n=15) | -0.03 [-0.05, 0.00] (n=15) |
| 1 Gbit/s | Firefox | +1.8 [+0.5, +9.5] (n=15) | +0.1 [-0.5, +3.7] (n=15) | +0.013 [-0.010, +0.036] (n=15) | -0.003 [-0.023, +0.008] (n=15) | -0.01 [-0.06, +0.03] (n=15) |
| 1 Gbit/s | Terminal | 0.0 [-0.2, +0.1] (n=15) | -0.1 [-0.6, +0.3] (n=15) | -0.003 [-0.008, +0.006] (n=15) | -0.007 [-0.022, +0.005] (n=15) | -0.03 [-0.06, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.001 [-0.005, 0.000] (n=15) | -0.001 [-0.002, 0.000] (n=15) | -0.07 [-0.10, -0.06] (n=15) |
| Unshaped | Terminal | -190.0 [-530.0, +195.0] (n=15) | +1,350.0 [-2,782.5, +3,497.5] (n=15) | 0.000 [0.000, +0.002] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.07 [-0.08, -0.06] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.8 | 1,028.7 | 950.4 [948.4, 955.0] (n=15) | 9/30 |
| Graphite Meter without loaded latency · Chrome | 956.1 | 1,027.3 | 949.7 [946.6, 958.2] (n=15) | 10/30 |
| LibreSpeed · Chrome | 944.0 | 1,010.1 | 951.0 [932.2, 955.4] (n=15) | 1/30 |
| LibreSpeed Go backend · Chrome | 944.0 | 1,008.0 | 948.2 [935.3, 958.5] (n=15) | 6/30 |
| LibreSpeed Rust backend · Chrome | 949.5 | 973.5 | 947.7 [934.5, 953.0] (n=15) | 6/30 |
| OpenSpeedTest · Chrome | 949.0 | 1,025.7 | 963.5 [955.0, 975.0] (n=15) | 5/30 |
| Graphite Meter Browser · Firefox | 956.1 | 1,027.9 | 950.1 [948.6, 953.4] (n=15) | 8/30 |
| Graphite Meter without loaded latency · Firefox | 955.7 | 1,027.4 | 952.0 [948.7, 959.4] (n=15) | 11/30 |
| LibreSpeed · Firefox | 927.5 | 970.1 | 923.2 [914.8, 930.6] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 921.5 | 963.7 | 927.7 [918.5, 930.7] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 917.5 | 964.9 | 920.8 [908.0, 931.4] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 947.8 | 1,027.6 | 951.3 [942.6, 962.0] (n=15) | 2/30 |
| Graphite Meter Terminal | 956.6 | 1,025.8 | 978.5 [975.3, 979.5] (n=15) | 19/30 |
| Graphite Meter Terminal without loaded latency | 956.4 | 1,025.3 | 981.8 [980.7, 982.7] (n=15) | 17/30 |
| LibreSpeed CLI | 871.1 | 1,013.7 | 934.5 [927.0, 939.0] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 1,023.9 | 980.4 [979.9, 981.1] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 21/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 16/30 |
| LibreSpeed · Chrome | 29.4 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 29/30 |
| LibreSpeed Go backend · Chrome | 28.4 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 14/30 |
| LibreSpeed Rust backend · Chrome | 28.1 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 8/30 |
| OpenSpeedTest · Chrome | 30.8 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 20/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 20/30 |
| LibreSpeed · Firefox | 29.2 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 24/30 |
| LibreSpeed Go backend · Firefox | 28.9 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 19/30 |
| LibreSpeed Rust backend · Firefox | 28.8 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 21/30 |
| OpenSpeedTest · Firefox | 30.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 29/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.3 [29.3, 29.5] (n=15) | 21/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.5 [29.5, 29.6] (n=15) | 20/30 |
| LibreSpeed CLI | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 26/30 |
| iperf3 (reference) | 28.6 | 30.9 | 29.8 [29.8, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.1 [+0.1, +0.1] (n=15) | +0.2 [+0.1, +0.2] (n=15) | +0.1 [+0.1, +0.2] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.2, +0.3] (n=15) | +0.3 [-0.1, +0.4] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, +0.6] (n=15) | +0.4 [-0.1, +0.8] (n=15) | +0.8 [+0.4, +0.8] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | +0.4 [+0.3, +0.9] (n=15) | +0.1 [-0.2, +0.4] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.4 [+0.9, +1.4] (n=15) | +1.4 [+0.9, +1.8] (n=15) | +1.8 [+1.4, +1.8] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.8, +1.4] (n=15) | +0.9 [+0.8, +1.3] (n=15) | +1.4 [+1.3, +1.8] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.6, +1.4] (n=15) | +0.9 [+0.9, +1.3] (n=15) | +1.4 [+0.9, +1.8] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.1, -0.1] (n=15) | +0.4 [+0.4, +0.8] (n=15) | +0.8 [+0.8, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.2 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 146.2 / 136.8 | 192.4 / 187.1 |
| Graphite Meter without loaded latency · Chrome | — / 141.1 | — / 185.6 |
| Graphite Meter Browser · Firefox | 149.0 / 132.7 | 194.0 / 186.5 |
| Graphite Meter without loaded latency · Firefox | — / 131.9 | — / 186.7 |
| Graphite Meter Terminal | 179.5 / 174.1 | 200.5 / 195.9 |
| Graphite Meter Terminal without loaded latency | — / 172.8 | — / 196.4 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +9.4 [+7.8, +10.6] (n=15) | +4.2 [+3.4, +6.4] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +17.3 [+15.4, +25.5] (n=15) | +6.8 [+3.3, +8.3] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +6.1 [+4.9, +8.3] (n=15) | +3.9 [+3.2, +4.7] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.12, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.12, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.59, firefox 162.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.2 (20.1) | 20.8 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.8, 95.9] | +0.2 % | 95.8 [95.8, 95.9] | +0.2 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 96.0] | +0.3 % | 95.8 [95.8, 95.9] | +0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.0 (20.1) | 22.5 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.0 [95.9, 97.1] | +0.4 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 91.9 [91.4, 93.0] | -3.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.1, 95.5] | -0.4 % | 95.9 [95.1, 96.5] | +0.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.3, 95.7] | -0.4 % | 95.3 [94.8, 95.7] | -0.4 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.2 [95.0, 95.3] | -0.5 % | 95.8 [95.0, 96.4] | +0.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.4] | -0.4 % | 95.3 [94.8, 95.9] | -0.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.1, 95.4] | -0.4 % | 95.5 [95.1, 96.2] | -0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 96.0 [95.3, 96.6] | +0.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.5, 95.7] | +0.1 % | 96.2 [95.8, 96.8] | +0.5 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 955.1 [951.2, 956.3] | -0.1 % | 955.7 [955.1, 956.2] | -0.1 % | 20.2 (20.1) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.5 [956.4, 956.8] | +0.0 % | 956.4 [956.3, 956.9] | -0.0 % | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.2, 953.2] | -0.3 % | 953.2 [953.1, 953.2] | -0.3 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.3, 949.4] | n/a | 948.8 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.5 [956.4, 956.8] | +0.0 % | 956.4 [956.2, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 953.4 [919.2, 955.2] | -0.3 % | 955.9 [950.0, 956.4] | -0.0 % | 20.0 (20.1) | 38.0 (n/a) | 23.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.5 [948.5, 950.8] | -0.6 % | 922.2 [891.6, 940.2] | -3.6 % | 20.2 (20.1) | 20.9 (n/a) | 23.9 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 950.3 [871.4, 952.2] | n/a | 818.1 [643.0, 845.5] | n/a | 20.2 (20.1) | 20.8 (n/a) | 22.9 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.9 [954.0, 955.6] | -0.2 % | 956.1 [954.7, 956.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 954.1 [928.5, 955.8] | -0.2 % | 955.7 [954.8, 956.4] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 946.7 [942.2, 954.4] | n/a | 729.4 [625.6, 740.1] | n/a | 20.5 (20.1) | 20.7 (n/a) | 23.6 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.3, 956.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.5 [954.0, 957.8] | -0.1 % | 942.0 [935.0, 949.5] | -1.5 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 942.0 [936.3, 943.9] | -1.5 % | 870.6 [869.1, 872.1] | -9.0 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 945.5 [917.8, 953.5] | -1.1 % | 925.5 [910.8, 931.0] | -3.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 955.0] | -0.3 % | 947.5 [938.3, 955.8] | -0.9 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 935.5 [923.3, 949.8] | -2.2 % | 921.0 [917.3, 927.5] | -3.7 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 944.0 [941.0, 946.8] | -1.3 % | 414.0 [412.0, 416.0] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 953.0 [951.3, 955.0] | -0.4 % | 949.5 [944.8, 954.0] | -0.7 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 931.0 [906.8, 948.5] | -2.7 % | 919.5 [905.8, 929.3] | -3.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 952.8 [950.3, 954.9] | -0.4 % | 946.8 [939.7, 952.3] | -1.0 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.8 [947.5, 955.2] | -0.5 % | 947.5 [938.2, 952.5] | -0.9 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 948.4 [946.9, 951.4] | -0.8 % | 934.0 [927.4, 937.3] | -2.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9562.2 [9560.9, 9563.8] | -0.0 % | 6134.7 [3856.7, 6553.7] | -35.9 % | 2.1 (2.1) | 3.1 (n/a) | 3.8 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9520.0, 9530.0] | -0.4 % | 9530.0 [9505.0, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6795.0 [6365.0, 6960.0] | n/a | 6425.0 [6305.0, 7602.5] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 6004.1 [4074.5, 6254.8] | -37.2 % | 8194.7 [4636.7, 8809.8] | -14.3 % | 2.0 (2.1) | 22.3 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6677.9 [4770.5, 7048.2] | -30.2 % | 4192.8 [2430.3, 4382.6] | -56.2 % | 2.1 (2.1) | 2.9 (n/a) | 3.2 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2361.8 [1714.7, 2442.1] | n/a | 1511.0 [676.6, 1537.0] | n/a | 2.1 (2.1) | 2.6 (n/a) | 5.5 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9561.0 [9559.2, 9562.4] | -0.0 % | 6547.3 [4232.1, 6864.1] | -31.5 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5963.0 [4054.4, 6281.2] | -37.7 % | 8313.2 [4746.7, 8903.2] | -13.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2321.5 [1744.2, 2346.6] | n/a | 1090.8 [627.0, 1121.2] | n/a | 2.2 (2.1) | 2.8 (n/a) | 3.6 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.3 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.4] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9520.0 [9132.3, 9556.0] | -0.5 % | 5082.0 [3346.0, 5259.0] | -46.9 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.1 [9354.7, 9355.4] | -2.2 % | 8161.6 [7919.4, 8200.6] | -14.7 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2993.5 [2158.8, 3278.3] | -68.7 % | 5733.5 [3941.3, 6119.3] | -40.1 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9537.0 [9219.3, 9565.5] | -0.3 % | 5114.0 [3320.0, 5259.0] | -46.5 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 3002.5 [1924.5, 3295.0] | -68.6 % | 5504.0 [3939.8, 5992.0] | -42.5 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4366.0 [4071.0, 4410.8] | -54.3 % | 3296.5 [2673.0, 3345.0] | -65.5 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9500.0 [9227.0, 9561.3] | -0.7 % | 5081.5 [3314.3, 5258.8] | -46.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 3052.5 [1992.0, 3295.8] | -68.1 % | 5616.5 [3902.3, 5956.3] | -41.3 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9553.9 [8611.4, 9563.5] | -0.1 % | 5361.6 [3442.1, 5482.2] | -43.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 5383.5 [2899.3, 5607.3] | -43.7 % | 6226.4 [4463.2, 6582.3] | -34.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5599.7 [4371.1, 5840.6] | -41.5 % | 4106.4 [2574.8, 4171.3] | -57.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 145.3 (137.1) | 191.5 (187.1) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 178.5 (173.4) | 200.0 (195.9) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (174.1) | n/a (196.3) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 151.5 (133.2) | 193.8 (186.9) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (140.6) | n/a (185.5) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (135.4) | n/a (186.8) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.6 [28.6, 28.7] | -0.3 % | n/a (20.1) | n/a (176.5) | n/a (187.2) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [284.3, 286.0] | -0.3 % | 29.3 [28.9, 29.9] | +2.1 % | 20.3 (20.1) | n/a (158.8) | n/a (186.1) |
| LibreSpeed CLI | 30/30 | payload | 283.1 [281.8, 283.8] | -1.3 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (175.4) | n/a (172.2) |
| LibreSpeed, firefox | 30/30 | payload | 286.0 [285.0, 286.0] | -0.3 % | 29.3 [28.8, 29.4] | +2.1 % | 22.0 (20.1) | n/a (159.3) | n/a (185.7) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 28.1 [27.8, 29.4] | -1.9 % | 20.1 (20.1) | n/a (164.7) | n/a (167.3) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 285.5 [284.0, 286.8] | -0.5 % | 29.0 [28.5, 29.3] | +1.1 % | 21.0 (20.1) | n/a (164.5) | n/a (186.1) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 28.1 [27.8, 28.6] | -2.1 % | 20.1 (20.1) | n/a (158.8) | n/a (167.8) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.5 [285.0, 287.8] | -0.1 % | 28.8 [28.5, 29.1] | +0.4 % | 21.0 (20.1) | n/a (153.5) | n/a (187.4) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.5 [285.7, 287.0] | -0.1 % | 30.3 [29.2, 31.5] | +5.6 % | 20.0 (20.1) | n/a (163.0) | n/a (195.9) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.6 [285.7, 287.1] | -0.1 % | 30.4 [29.7, 31.4] | +6.1 % | 20.0 (20.1) | n/a (161.0) | n/a (197.6) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.4 [18.8, 20.1] | n/a | 20.8 [19.9, 21.6] | n/a | 40.3 (40.1) | 40.4 (n/a) | 40.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.1 [18.7, 20.0] | n/a | 19.4 [18.6, 20.0] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.0 [18.3, 19.9] | n/a | 19.1 [18.9, 19.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.1 [18.6, 19.7] | n/a | 20.9 [20.2, 21.8] | n/a | 41.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.0 [18.3, 19.5] | n/a | 20.3 [19.9, 21.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.2 [18.7, 19.7] | n/a | 20.3 [19.6, 20.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 13.0 [12.6, 13.5] | n/a | 12.8 [12.5, 13.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 17.1 [16.5, 17.6] | n/a | 9.8 [9.5, 10.2] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 10.7 [10.3, 11.2] | n/a | 12.4 [11.4, 12.8] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 20.9 [19.7, 21.6] | n/a | 9.5 [9.0, 10.2] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.9 [16.5, 17.8] | n/a | 9.8 [9.3, 10.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 20.9 [20.2, 22.4] | n/a | 9.6 [9.1, 10.0] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 17.1 [16.1, 18.1] | n/a | 9.6 [9.1, 10.0] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.6 [20.2, 21.3] | n/a | 10.1 [9.2, 10.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.4 [18.9, 19.9] | n/a | 21.2 [20.2, 22.5] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.1 [18.5, 20.1] | n/a | 21.6 [20.6, 23.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 85.1 [80.9, 90.6] | n/a | 100.1 [91.5, 105.7] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 85.3 [79.0, 90.3] | n/a | 87.3 [82.4, 92.2] | n/a | 40.3 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 15.1 [12.2, 18.3] | n/a | 13.3 [12.3, 16.4] | n/a | 40.3 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 124.0 [86.7, 146.6] | n/a | 133.8 [97.1, 183.8] | n/a | 40.3 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 85.5 [77.7, 90.2] | n/a | 87.0 [83.9, 90.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 89.6 [82.9, 95.6] | n/a | 104.1 [98.4, 109.2] | n/a | 40.0 (40.1) | 42.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.8 [12.6, 18.7] | n/a | 16.0 [14.6, 17.4] | n/a | 40.3 (40.1) | 40.5 (n/a) | 40.5 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 88.6 [63.3, 115.7] | n/a | 28.3 [24.0, 30.2] | n/a | 40.3 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 88.2 [83.3, 92.2] | n/a | 100.2 [94.7, 109.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 84.9 [79.6, 88.1] | n/a | 102.0 [92.6, 112.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 95.4 [63.9, 119.3] | n/a | 513.3 [486.6, 515.5] | n/a | 40.5 (40.1) | 40.4 (n/a) | 40.9 (n/a) |
| iperf3 (reference) | 30/30 | payload | 49.2 [47.0, 51.7] | n/a | 50.0 [46.9, 51.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.6 [82.3, 115.3] | n/a | 37.4 [35.6, 41.1] | n/a | 40.4 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 54.1 [47.6, 65.5] | n/a | 46.8 [44.1, 50.5] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 136.5 [126.3, 155.8] | n/a | 37.8 [34.3, 39.9] | n/a | 42.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 98.3 [83.6, 118.3] | n/a | 55.5 [45.5, 80.8] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 131.5 [121.3, 150.8] | n/a | 37.0 [33.6, 39.7] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.2 [10.5, 13.9] | n/a | 12.4 [10.9, 13.9] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 108.5 [91.8, 124.0] | n/a | 51.0 [43.3, 73.8] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 139.5 [125.3, 153.0] | n/a | 40.0 [35.4, 43.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 78.3 [71.1, 81.8] | n/a | 93.3 [88.8, 99.4] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.6 [72.5, 80.3] | n/a | 89.4 [86.3, 96.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 12.1 [10.0, 13.8] | n/a | 13.8 [10.9, 15.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 265.4 [255.9, 281.3] | n/a | 268.0 [263.6, 271.3] | n/a | 160.3 (160.2) | 160.5 (n/a) | 160.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 277.6 [273.4, 280.8] | n/a | 274.8 [271.3, 279.4] | n/a | 160.0 (160.2) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 273.1 [267.6, 275.8] | n/a | 275.8 [267.4, 277.8] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 277.4 [267.7, 280.8] | n/a | 268.3 [265.1, 270.9] | n/a | 160.0 (160.2) | 162.5 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 250.3 [237.6, 272.0] | n/a | 257.1 [253.5, 258.1] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 256.3 [240.1, 276.2] | n/a | 255.0 [251.9, 257.5] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 216.7 [201.0, 224.9] | n/a | 220.4 [201.5, 239.9] | n/a | n/a (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 268.5 [263.3, 274.0] | n/a | 238.0 [227.3, 244.5] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 220.6 [213.4, 226.0] | n/a | 121.8 [117.9, 123.1] | n/a | 160.3 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 272.0 [268.0, 276.0] | n/a | 231.0 [223.3, 236.8] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 269.0 [264.8, 275.0] | n/a | 233.0 [227.0, 239.5] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 274.5 [271.0, 277.0] | n/a | 228.5 [220.3, 236.0] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 270.5 [266.3, 275.0] | n/a | 226.0 [221.0, 234.8] | n/a | 160.0 (160.2) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 272.5 [267.3, 276.8] | n/a | 226.5 [219.0, 233.5] | n/a | 162.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 270.5 [267.2, 273.8] | n/a | 273.7 [270.1, 276.9] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 273.6 [268.1, 279.1] | n/a | 273.9 [271.2, 277.2] | n/a | 161.0 (160.2) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.7 [80.7, 81.2] | n/a | 20.4 (20.1) | 20.9 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.7 [80.7, 81.1] | n/a | 20.0 (20.1) | 23.8 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.7 [80.6, 81.1] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.9 [80.7, 81.2] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 75.0 [74.9, 75.0] | n/a | 75.1 [75.0, 75.2] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.9] | n/a | 71.1 [70.2, 71.4] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.4 [69.3, 69.4] | n/a | 68.8 [68.8, 69.1] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.2 [80.0, 80.3] | n/a | 70.2 [69.8, 70.7] | n/a | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.4 [71.8, 72.7] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.1 [79.9, 80.2] | n/a | 70.1 [69.8, 70.8] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.8 [71.3, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.3] | n/a | 70.2 [69.9, 70.8] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.2 [80.1, 80.2] | n/a | 80.8 [80.6, 81.1] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 80.8 [80.4, 81.6] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 953.4 [936.6, 955.9] | -0.3 % | 955.4 [891.5, 956.3] | -0.1 % | 20.4 (20.1) | 26.5 (n/a) | 29.7 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 941.0 [936.6, 945.7] | -1.6 % | 955.9 [943.2, 956.9] | -0.0 % | 21.0 (20.1) | 42.0 (n/a) | 31.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 951.7 [939.7, 955.1] | -0.5 % | 955.7 [929.1, 956.2] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 944.3 [939.4, 950.0] | -1.3 % | 956.2 [954.0, 957.4] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.4 [956.3, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 953.5 [950.3, 957.0] | -0.3 % | 918.5 [903.8, 921.8] | -4.0 % | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 944.0 [914.5, 956.8] | -1.3 % | 894.5 [876.3, 903.0] | -6.5 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 951.5 [948.6, 954.2] | -0.5 % | 922.2 [912.7, 926.9] | -3.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.4 [947.8, 955.0] | -0.5 % | 921.0 [913.4, 926.1] | -3.7 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.4 [382.4, 382.6] | -0.0 % | 20.2 (20.1) | 20.9 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 383.2 [383.0, 383.3] | +0.2 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 383.1 [382.9, 383.3] | +0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.4, 382.6] | -0.0 % | 20.0 (20.1) | 23.0 (n/a) | 22.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.4, 382.6] | -0.0 % | 382.5 [382.4, 382.9] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.5 [382.4, 382.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 27177.3 [12350.9, 29955.1] | 11151.2 [5273.4, 12167.5] | 0.08 | 13 | 0.83 |
| Graphite Meter Terminal | 30/30 | 83845.0 [43077.5, 85252.5] | 220900.0 [87897.5, 234375.0] | 0.05 | 16 | 0.06 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 16005.0 [14837.5, 19412.5] | 16985.0 [15082.5, 17957.5] | 0.43 | 8 | 0.39 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 8175.0 [7407.5, 9112.5] | 7785.0 [7470.0, 9870.0] | 0.92 | 10 | 0.91 |
| Graphite Meter Terminal without loaded latency | 30/30 | 84275.0 [42542.5, 85002.5] | 222350.0 [89840.0, 234100.0] | 0.05 | 15 | 0.06 |
| Graphite Meter Browser, firefox | 30/30 | 6471.8 [4443.1, 6864.0] | 14663.1 [5831.5, 16059.7] | 0.15 | 11 | 1.45 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 29604.2 [12924.3, 31363.0] | 12684.0 [5868.2, 13248.7] | 0.08 | 13 | 0.72 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6600.7 [4307.3, 6798.2] | 15151.0 [6139.3, 16317.6] | 0.14 | 11 | 1.28 |
| iperf3 (reference) | 30/30 | 61101.3 [33410.6, 62792.0] | 88889.0 [47333.7, 94057.0] | 0.11 | 52 | 0.13 |
| LibreSpeed, chrome | 30/30 | 15072.0 [9453.0, 15631.3] | 10373.0 [4334.3, 10777.5] | 0.29 | 80 | 1.18 |
| LibreSpeed CLI | 30/30 | 47797.8 [31079.0, 49063.3] | 25554.0 [19094.8, 26426.4] | 0.21 | 70 | 0.25 |
| LibreSpeed, firefox | 30/30 | 2941.5 [1947.8, 3230.3] | 7119.0 [4678.3, 7706.0] | 0.27 | 84 | 2.82 |
| LibreSpeed Go backend, chrome | 30/30 | 15398.5 [9673.3, 15771.3] | 10593.0 [4395.5, 10929.5] | 0.30 | 49 | 1.15 |
| LibreSpeed Go backend, firefox | 30/30 | 2956.0 [1999.0, 3159.8] | 7358.5 [4645.3, 7701.8] | 0.27 | 52 | 2.74 |
| LibreSpeed Rust backend, chrome | 30/30 | 14959.0 [9364.8, 15704.8] | 10535.5 [4283.3, 10919.5] | 0.23 | 23 | 1.18 |
| LibreSpeed Rust backend, firefox | 30/30 | 2951.0 [2056.8, 3216.5] | 7118.0 [4569.8, 7727.0] | 0.20 | 26 | 2.83 |
| OpenSpeedTest, chrome | 30/30 | 14190.0 [8547.3, 15363.5] | 10869.6 [4468.4, 11498.4] | 0.16 | 24 | 1.14 |
| OpenSpeedTest, firefox | 30/30 | 5467.1 [2861.7, 5730.0] | 8258.4 [5252.5, 9003.6] | 0.18 | 21 | 2.31 |
