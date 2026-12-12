# GitHub runner benchmark, 12.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 269a51284263d346222f4b75ec6ce6c1ab415a53](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/269a51284263d346222f4b75ec6ce6c1ab415a53) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/48934854321)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-09-ci-run-48368830090)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 48934854321 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 48934854321 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.11 |
| Graphite Meter without loaded latency | 0.14.11 |
| LibreSpeed | 6.3.2 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.11 |
| Graphite Meter Terminal without loaded latency | 0.14.11 |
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
| Graphite Meter Browser · Chrome | 956.4 / **956.0** | **9.56** / 6.01 | **19.9** / 20.1 |
| Graphite Meter without loaded latency · Chrome | 955.8 / 955.8 | **9.56** / **6.04** | 19.7 / 20.2 |
| LibreSpeed · Chrome | **956.5** / 946.0 | 9.54 / 4.52 | 16.5 / 9.6 |
| LibreSpeed Go backend · Chrome | 954.0 / 954.5 | 9.53 / 4.52 | 17.0 / 9.7 |
| LibreSpeed Rust backend · Chrome | 953.5 / 948.5 | 9.53 / 4.50 | 17.2 / 9.7 |
| OpenSpeedTest · Chrome | 953.2 / 949.2 | **9.56** / 4.53 | 19.5 / **20.7** |
| Graphite Meter Terminal | 956.7 / **956.4** | **9.56** / **9.56** | 19.1 / 19.8 |
| Graphite Meter Terminal without loaded latency | **956.8** / **956.4** | **9.56** / **9.56** | **19.3** / **20.0** |
| LibreSpeed CLI | 940.6 / 871.0 | 9.36 / 8.21 | 11.2 / 11.8 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 12.8 / 13.0 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+1.16 Gbit/s** (middle 50% +0.95 to +1.40). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.01 [4.34, 6.79] (n=15) | -37.2 [-54.6, -29.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | 6.04 [4.40, 6.89] (n=15) | -36.9 [-54.0, -27.9] (n=15) |
| LibreSpeed · Chrome | 4.52 [3.39, 5.23] (n=15) | -52.8 [-64.5, -45.3] (n=15) |
| LibreSpeed Go backend · Chrome | 4.52 [3.37, 5.25] (n=15) | -52.8 [-64.8, -45.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 4.50 [3.33, 5.25] (n=15) | -52.9 [-65.1, -45.1] (n=15) |
| OpenSpeedTest · Chrome | 4.53 [3.45, 5.45] (n=15) | -52.6 [-63.9, -43.0] (n=15) |
| Graphite Meter Browser · Firefox | 7.80 [5.29, 9.03] (n=15) | -18.4 [-44.7, -5.6] (n=15) |
| Graphite Meter without loaded latency · Firefox | 8.27 [5.67, 9.30] (n=15) | -13.6 [-40.7, -2.8] (n=15) |
| LibreSpeed · Firefox | 5.54 [4.29, 6.08] (n=15) | -42.0 [-55.2, -36.4] (n=15) |
| LibreSpeed Go backend · Firefox | 5.38 [4.21, 5.94] (n=15) | -43.7 [-56.0, -37.9] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.44 [4.20, 5.89] (n=15) | -43.1 [-56.0, -38.4] (n=15) |
| OpenSpeedTest · Firefox | 5.69 [4.78, 6.62] (n=15) | -40.6 [-50.0, -30.8] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.21 [7.99, 8.23] (n=15) | -14.2 [-16.5, -14.0] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 3.0 minutes apart (maximum 9.8).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **0.0** [0.0, 0.0] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, 0.0] (n=15) |
| LibreSpeed · Chrome | **0.0** [-0.2, +0.2] (n=15) | -1.1 [-1.6, -0.9] (n=15) |
| LibreSpeed Go backend · Chrome | -0.3 [-0.3, -0.1] (n=15) | -0.1 [-0.7, 0.0] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.3 [-0.4, -0.3] (n=15) | -0.8 [-1.7, -0.4] (n=15) |
| OpenSpeedTest · Chrome | -0.3 [-0.6, -0.2] (n=15) | -0.7 [-1.2, -0.5] (n=15) |
| Graphite Meter Browser · Firefox | -0.3 [-1.4, -0.2] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | -0.5 [-0.8, -0.3] (n=15) | **0.0** [-0.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -2.3 [-4.0, -0.9] (n=15) | -3.7 [-4.2, -2.8] (n=15) |
| LibreSpeed Go backend · Firefox | -1.0 [-3.3, -0.6] (n=15) | -3.1 [-3.5, -2.8] (n=15) |
| LibreSpeed Rust backend · Firefox | -1.7 [-2.9, 0.0] (n=15) | -3.2 [-3.8, -2.5] (n=15) |
| OpenSpeedTest · Firefox | **-0.1** [-0.7, -0.1] (n=15) | -0.6 [-1.4, -0.4] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, +0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, +0.1] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.7 [-2.1, -1.3] (n=15) | -8.9 [-9.1, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 19.6 / 9.1 | 27.4 / 14.3 | 1.14 |
| Graphite Meter without loaded latency · Chrome | **20.8** / **10.1** | 27.6 / 14.8 | 0.96 |
| LibreSpeed · Chrome | 13.2 / 6.1 | 17.0 / 11.2 | 1.46 |
| LibreSpeed Go backend · Chrome | 13.0 / 6.1 | 16.6 / 11.1 | 1.46 |
| LibreSpeed Rust backend · Chrome | 13.4 / 6.6 | 16.4 / 11.2 | 1.48 |
| OpenSpeedTest · Chrome | 12.4 / 6.7 | 16.2 / 11.6 | 1.47 |
| Graphite Meter Browser · Firefox | 6.0 / **10.9** | 7.7 / 18.4 | 1.73 |
| Graphite Meter without loaded latency · Firefox | **6.6** / 10.8 | 8.2 / 18.9 | 1.57 |
| LibreSpeed · Firefox | 2.6 / 7.0 | 3.4 / 8.6 | 3.09 |
| LibreSpeed Go backend · Firefox | 2.8 / 6.5 | 3.4 / 8.3 | 3.31 |
| LibreSpeed Rust backend · Firefox | 2.7 / 6.7 | 3.4 / 8.4 | 3.23 |
| OpenSpeedTest · Firefox | 4.5 / 6.9 | 5.9 / 9.4 | 2.87 |
| Graphite Meter Terminal | 76.6 / 106.6 | 89.7 / 175.0 | 0.11 |
| Graphite Meter Terminal without loaded latency | **76.8** / **108.1** | 90.2 / 175.4 | 0.11 |
| LibreSpeed CLI | 47.4 / 26.1 | 50.0 / 29.2 | 0.28 |
| iperf3 (reference) | 47.5 / 75.6 | 63.9 / 96.5 | 0.17 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 7/7 on AWS-kernel VMs, 8/8 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 7763 64-Core Processor (7.0.0-1020-azure) | 1 | 54.5 | 54.9 | 15.5 | 40.9 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 3 | 75.5 | 75.4 | 18.1 | 42.5 | 3/3 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 2 | 86.4 | 86.3 | 25.0 | 60.0 | 2/2 |
| Intel(R) Xeon(R) 6973P-C (7.0.0-1020-azure) | 1 | 106.6 | 108.1 | 28.2 | 75.6 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 7 | 171.5 | 171.6 | 26.5 | 93.7 | 7/7 |
| Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (7.0.0-1020-azure) | 1 | 78.0 | 78.0 | 22.9 | 59.2 | 1/1 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **5.3 / 4.8 s** (Chrome) and **6.5 / 6.1 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.6 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.4 / 956.0 | 0.241 | 0.262 | **20.8** |
| Graphite Meter without loaded latency · Chrome | 955.8 / 955.8 | 0.252 | **0.254** | 21.4 |
| LibreSpeed · Chrome | 956.5 / 946.0 | 0.466 | 6.289 | 78.0 |
| LibreSpeed Go backend · Chrome | 954.0 / 954.5 | 0.426 | 5.730 | 48.2 |
| LibreSpeed Rust backend · Chrome | 953.5 / 948.5 | 0.379 | 4.169 | 22.6 |
| OpenSpeedTest · Chrome | 953.2 / 949.2 | **0.167** | 3.769 | 29.4 |
| Graphite Meter Terminal | 956.7 / 956.4 | 0.117 | 0.151 | 22.7 |
| Graphite Meter Terminal without loaded latency | 956.8 / 956.4 | **0.113** | **0.145** | **22.6** |
| LibreSpeed CLI | 940.6 / 871.0 | 0.332 | 2.387 | 66.7 |
| iperf3 (reference) | 956.4 / 956.4 | 0.216 | 5.398 | 19.2 |
| Graphite Meter Browser · Firefox | 953.4 / 956.1 | 0.279 | 0.349 | **21.1** |
| Graphite Meter without loaded latency · Firefox | 951.8 / 955.9 | 0.263 | **0.319** | 21.3 |
| LibreSpeed · Firefox | 934.0 / 921.5 | 0.558 | 5.947 | 83.6 |
| LibreSpeed Go backend · Firefox | 946.5 / 925.5 | 0.528 | 5.374 | 51.9 |
| LibreSpeed Rust backend · Firefox | 940.0 / 925.5 | 0.471 | 3.975 | 26.2 |
| OpenSpeedTest · Firefox | 955.5 / 950.6 | **0.172** | 4.422 | 29.5 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 5.3 / 4.8 | 0.15 | 0.15 | 0.32 |
| Graphite Meter without loaded latency · Chrome | 5.3 / 4.8 | 0.17 | 0.15 | 0.33 |
| LibreSpeed · Chrome | 7.0 / 8.5 | 0.40 | 6.37 | 6.87 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.5 | 0.36 | 5.81 | 6.22 |
| LibreSpeed Rust backend · Chrome | 7.0 / 8.5 | 0.32 | 4.23 | 4.56 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.31 | 5.75 | 6.05 |
| Graphite Meter Terminal | 11.4 / 11.6 | 0.16 | 0.21 | 0.39 |
| Graphite Meter Terminal without loaded latency | 11.4 / 11.5 | 0.16 | 0.21 | 0.37 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.65 | 4.30 | 5.06 |
| iperf3 (reference) | 12.1 / 12.2 | 0.33 | 8.19 | 8.53 |
| Graphite Meter Browser · Firefox | 6.5 / 6.1 | 0.22 | 0.21 | 0.47 |
| Graphite Meter without loaded latency · Firefox | 5.7 / 4.8 | 0.19 | 0.18 | 0.38 |
| LibreSpeed · Firefox | 6.8 / 8.1 | 0.46 | 5.71 | 6.20 |
| LibreSpeed Go backend · Firefox | 6.8 / 8.2 | 0.43 | 5.20 | 5.68 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.1 | 0.39 | 3.82 | 4.30 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.31 | 6.67 | 7.01 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.6 [-1.1, -0.4] (n=15) | -0.3 [-0.9, +0.4] (n=15) | +0.002 [-0.034, +0.012] (n=15) | -0.004 [-0.015, +0.010] (n=15) | -0.01 [-0.04, +0.01] (n=15) |
| 1 Gbit/s | Firefox | +0.4 [-3.0, +2.0] (n=15) | +0.1 [-0.4, +0.8] (n=15) | -0.025 [-0.042, 0.000] (n=15) | -0.023 [-0.035, -0.004] (n=15) | -0.07 [-0.09, -0.05] (n=15) |
| 1 Gbit/s | Terminal | +0.1 [-0.5, +0.6] (n=15) | 0.0 [-0.5, +0.2] (n=15) | 0.000 [-0.012, +0.012] (n=15) | -0.009 [-0.015, -0.004] (n=15) | -0.03 [-0.05, -0.01] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.001 [-0.005, +0.001] (n=15) | -0.06 [-0.12, -0.03] (n=15) |
| Unshaped | Terminal | +240.0 [-165.0, +442.5] (n=15) | +10.0 [-225.0, +597.5] (n=15) | 0.000 [0.000, 0.000] (n=15) | 0.000 [0.000, 0.000] (n=15) | -0.08 [-0.09, -0.03] (n=15) |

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
| Graphite Meter Browser · Chrome | 956.0 | 1,026.8 | 933.4 [929.4, 939.0] (n=15) | 11/30 |
| Graphite Meter without loaded latency · Chrome | 955.8 | 1,027.9 | 933.6 [927.2, 938.4] (n=15) | 5/30 |
| LibreSpeed · Chrome | 946.0 | 1,006.2 | 955.7 [941.0, 958.3] (n=15) | 2/30 |
| LibreSpeed Go backend · Chrome | 954.5 | 1,023.8 | 955.8 [949.5, 960.8] (n=15) | 9/30 |
| LibreSpeed Rust backend · Chrome | 948.5 | 991.8 | 948.6 [942.7, 957.4] (n=15) | 3/30 |
| OpenSpeedTest · Chrome | 949.2 | 1,029.6 | 973.4 [967.4, 978.1] (n=15) | 4/30 |
| Graphite Meter Browser · Firefox | 956.1 | 1,028.1 | 935.1 [929.5, 939.7] (n=15) | 9/30 |
| Graphite Meter without loaded latency · Firefox | 955.9 | 1,027.1 | 934.4 [933.1, 937.3] (n=15) | 13/30 |
| LibreSpeed · Firefox | 921.5 | 975.7 | 924.3 [918.6, 929.9] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 925.5 | 969.5 | 926.5 [922.4, 934.3] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 925.5 | 966.9 | 930.8 [921.8, 936.6] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 950.6 | 1,029.3 | 957.0 [936.0, 965.7] (n=15) | 3/30 |
| Graphite Meter Terminal | 956.4 | 1,028.8 | 979.6 [978.4, 981.3] (n=15) | 13/30 |
| Graphite Meter Terminal without loaded latency | 956.4 | 1,029.4 | 984.8 [982.9, 986.1] (n=15) | 18/30 |
| LibreSpeed CLI | 871.0 | 988.0 | 939.4 [932.2, 940.7] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 1,028.9 | 980.6 [979.2, 982.9] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 12/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 15/30 |
| LibreSpeed · Chrome | 29.3 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 27/30 |
| LibreSpeed Go backend · Chrome | 28.4 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 12/30 |
| LibreSpeed Rust backend · Chrome | 28.2 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 11/30 |
| OpenSpeedTest · Chrome | 30.5 | 30.9 | 29.7 [29.7, 29.7] (n=15) | 28/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 12/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 14/30 |
| LibreSpeed · Firefox | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 25/30 |
| LibreSpeed Go backend · Firefox | 29.2 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 20/30 |
| LibreSpeed Rust backend · Firefox | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 23/30 |
| OpenSpeedTest · Firefox | 30.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.6 [29.4, 29.6] (n=15) | 17/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.6 [29.5, 29.6] (n=15) | 16/30 |
| LibreSpeed CLI | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| iperf3 (reference) | 28.7 | 30.9 | 29.8 [29.7, 29.8] (n=15) | — |

### Idle latency against ICMP

The idle baseline is the minimum of ten ICMP pings before each scenario pass. Browser and terminal
probes can include additional protocol and processing time. On the FIFO path, the loaded estimate adds the
same run’s median queue delay to that baseline. The app and queue sampler use distinct timing windows. Fair queuing can put
probe traffic in a separate queue, so fq_codel runs lack a loaded-latency reference.
Each cell shows the median paired difference in ms [25th, 75th percentile] and number of VMs.

| Tool or client | 20 ms path | 40 ms path | 160 ms path |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.2 [+0.1, +0.2] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — | — |
| LibreSpeed · Chrome | +0.2 [+0.1, +0.2] (n=15) | +0.2 [+0.2, +0.2] (n=15) | -0.1 [-0.1, +0.4] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [-0.1, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, +0.3] (n=15) | +0.3 [-0.1, +0.4] (n=15) | +0.8 [+0.4, +0.9] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.4] (n=15) | +1.3 [+1.1, +1.9] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.4] (n=15) | +1.3 [+0.9, +1.8] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.9, +0.9] (n=15) | +0.9 [+0.9, +1.3] (n=15) | +1.3 [+0.9, +1.4] (n=15) |
| OpenSpeedTest · Firefox | +0.3 [-0.1, +0.4] (n=15) | +0.4 [+0.4, +0.8] (n=15) | +0.8 [+0.4, +0.9] (n=15) |
| Graphite Meter Terminal | 0.0 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.1 [-0.1, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 163.4 / 155.8 | 194.0 / 189.1 |
| Graphite Meter without loaded latency · Chrome | — / 158.0 | — / 189.1 |
| Graphite Meter Browser · Firefox | 171.5 / 168.3 | 191.2 / 187.2 |
| Graphite Meter without loaded latency · Firefox | — / 159.9 | — / 187.4 |
| Graphite Meter Terminal | 174.0 / 167.3 | 200.0 / 193.9 |
| Graphite Meter Terminal without loaded latency | — / 165.6 | — / 194.3 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +7.1 [+6.1, +8.8] (n=15) | +3.5 [+2.1, +4.9] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +4.5 [+3.3, +5.1] (n=15) | +3.6 [+2.3, +4.6] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +5.5 [+4.8, +7.6] (n=15) | +6.6 [+4.3, +7.3] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6973P-C (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 7763 64-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.11, LibreSpeed 6.3.2, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.11, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.59, firefox 162.0.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.2 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.9 [95.8, 96.0] | +0.3 % | 95.6 [95.6, 95.8] | -0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 96.0] | +0.3 % | 95.6 [95.6, 95.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.0 (20.1) | 20.5 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.7] | +0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.7 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.6, 95.7] | -0.0 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.3] | -0.5 % | 96.3 [96.1, 97.0] | +0.7 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.8 [94.7, 94.8] | -0.9 % | 92.3 [91.4, 93.0] | -3.5 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.4 [95.3, 95.6] | -0.3 % | 96.1 [95.2, 96.7] | +0.5 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.5 [95.1, 96.0] | -0.1 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.3 [95.2, 95.4] | -0.4 % | 95.6 [95.0, 96.3] | -0.0 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.3 [95.2, 95.7] | -0.4 % | 95.4 [94.8, 96.0] | -0.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.3 [95.1, 95.5] | -0.4 % | 95.3 [95.1, 95.7] | -0.4 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 95.9 [95.2, 96.3] | +0.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.6, 95.7] | +0.1 % | 96.3 [95.7, 96.9] | +0.7 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.4 [956.0, 956.5] | -0.0 % | 955.9 [955.4, 956.6] | -0.0 % | 20.2 (20.1) | 21.1 (n/a) | 20.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.5 [956.4, 957.0] | +0.0 % | 956.3 [956.2, 956.6] | -0.0 % | 20.2 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.2, 953.2] | -0.3 % | 953.2 [953.2, 953.2] | -0.3 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 938.0 [937.8, 938.2] | n/a | 948.7 [948.7, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.7 [956.5, 957.0] | +0.0 % | 956.5 [956.3, 956.5] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 953.2 [944.0, 955.4] | -0.3 % | 956.0 [955.3, 956.5] | -0.0 % | 20.0 (20.1) | 21.0 (n/a) | 20.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.9 [950.7, 951.1] | -0.6 % | 945.2 [941.4, 947.4] | -1.2 % | 20.2 (20.1) | 20.6 (n/a) | 22.7 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 949.4 [947.5, 954.8] | n/a | 822.1 [745.5, 879.7] | n/a | 20.2 (20.1) | 20.5 (n/a) | 22.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.6 [954.7, 956.2] | -0.1 % | 955.7 [955.0, 956.1] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 950.6 [947.6, 955.1] | -0.6 % | 956.1 [955.3, 956.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 946.1 [943.8, 948.4] | n/a | 762.6 [736.1, 806.3] | n/a | 20.5 (20.1) | 20.5 (n/a) | 22.8 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.2, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.5 [954.0, 958.8] | -0.1 % | 944.0 [939.3, 948.8] | -1.3 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 942.6 [934.9, 944.2] | -1.4 % | 870.5 [869.5, 871.9] | -9.0 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 937.5 [914.3, 951.3] | -2.0 % | 922.5 [917.3, 928.8] | -3.5 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 954.0 [953.0, 956.0] | -0.3 % | 953.0 [948.5, 958.0] | -0.4 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 945.0 [920.8, 950.8] | -1.2 % | 927.0 [919.5, 930.0] | -3.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 946.0 [942.3, 948.0] | -1.1 % | 414.0 [412.0, 415.8] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 953.0 [952.0, 955.0] | -0.4 % | 948.5 [942.0, 954.0] | -0.8 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 944.5 [925.8, 956.8] | -1.2 % | 924.5 [920.0, 932.8] | -3.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 953.2 [950.7, 954.1] | -0.3 % | 950.3 [947.0, 953.3] | -0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 954.3 [949.9, 956.7] | -0.2 % | 950.3 [942.0, 954.0] | -0.6 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 948.5 [946.1, 950.0] | -0.8 % | 934.4 [929.7, 939.8] | -2.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.9 [9563.2, 9564.6] | -0.0 % | 6010.5 [4324.9, 6754.5] | -37.2 % | 2.1 (2.1) | 2.7 (n/a) | 3.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9530.0, 9530.0] | -0.4 % | 9530.0 [9530.0, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 6715.0 [6455.0, 6885.0] | n/a | 7065.0 [6302.5, 7427.5] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 4993.2 [4134.6, 6253.3] | -47.8 % | 8012.1 [5227.7, 9023.6] | -16.2 % | 2.0 (2.1) | 5.0 (n/a) | 23.3 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 6889.3 [5442.0, 7413.7] | -28.0 % | 4422.5 [2757.9, 4802.6] | -53.8 % | 2.1 (2.1) | 2.5 (n/a) | 2.9 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2430.3 [1898.0, 2584.1] | n/a | 1452.7 [822.2, 1579.6] | n/a | 2.1 (2.1) | 2.4 (n/a) | 5.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.7 [9561.2, 9564.5] | -0.0 % | 6094.2 [4389.2, 6897.8] | -36.3 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 5477.5 [4433.9, 6938.5] | -42.7 % | 8374.3 [5538.5, 9353.2] | -12.4 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2408.7 [1936.0, 2523.8] | n/a | 1212.6 [767.0, 1250.0] | n/a | 2.2 (2.1) | 2.5 (n/a) | 3.4 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.2 [9564.2, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.3] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9531.5 [9479.3, 9559.8] | -0.3 % | 4516.0 [3361.3, 5251.0] | -52.8 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.4 [9355.0, 9355.8] | -2.2 % | 8193.2 [8017.7, 8239.4] | -14.3 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 2696.0 [2104.3, 3134.3] | -71.8 % | 5570.0 [4280.5, 6055.3] | -41.8 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9532.5 [9407.0, 9545.0] | -0.3 % | 4516.0 [3327.5, 5259.0] | -52.8 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 2731.5 [2126.0, 3119.8] | -71.4 % | 5491.0 [4243.3, 5861.8] | -42.6 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4378.0 [4106.0, 4427.8] | -54.2 % | 3305.5 [2637.3, 3376.8] | -65.4 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9528.5 [9397.8, 9565.8] | -0.4 % | 4501.0 [3295.3, 5265.0] | -52.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 2772.0 [2202.3, 3260.3] | -71.0 % | 5444.5 [4182.0, 5919.0] | -43.1 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9554.3 [9364.9, 9564.1] | -0.1 % | 4531.3 [3400.5, 5445.3] | -52.6 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 4636.1 [2967.6, 5613.4] | -51.5 % | 5740.3 [4730.8, 6649.6] | -40.0 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5508.3 [4465.7, 5758.7] | -42.4 % | 3840.7 [2614.1, 4243.9] | -59.8 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 164.1 (157.3) | 194.3 (189.5) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 174.0 (168.4) | 200.5 (194.2) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (165.2) | n/a (194.5) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.9, 286.9] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 174.5 (169.2) | 190.3 (188.4) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 287.0 [286.9, 287.0] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (160.2) | n/a (188.0) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 286.9] | +0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (162.9) | n/a (187.4) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | +0.0 % | 28.7 [28.6, 28.7] | -0.1 % | n/a (20.1) | n/a (177.9) | n/a (187.4) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [283.3, 287.0] | -0.3 % | 29.4 [29.1, 29.9] | +2.5 % | 20.3 (20.1) | n/a (160.9) | n/a (186.4) |
| LibreSpeed CLI | 30/30 | payload | 283.2 [282.4, 283.5] | -1.3 % | 29.0 [29.0, 29.6] | +1.2 % | 20.2 (20.1) | n/a (170.2) | n/a (173.0) |
| LibreSpeed, firefox | 30/30 | payload | 285.0 [283.3, 286.0] | -0.7 % | 29.3 [29.0, 29.5] | +2.1 % | 21.0 (20.1) | n/a (161.3) | n/a (186.0) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 286.0 [283.0, 287.0] | -0.3 % | 28.3 [27.7, 29.6] | -1.5 % | 20.1 (20.1) | n/a (164.0) | n/a (167.6) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 285.0 [281.3, 287.0] | -0.7 % | 29.3 [28.6, 29.4] | +2.1 % | 21.0 (20.1) | n/a (161.4) | n/a (185.6) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 28.2 [27.8, 29.3] | -1.7 % | 20.1 (20.1) | n/a (159.3) | n/a (170.2) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.3, 287.0] | -0.3 % | 29.4 [28.7, 29.6] | +2.5 % | 21.0 (20.1) | n/a (154.0) | n/a (187.2) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.6 [286.1, 287.3] | -0.1 % | 30.5 [29.5, 31.5] | +6.1 % | 20.0 (20.1) | n/a (161.7) | n/a (195.3) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.1 [285.6, 286.8] | -0.3 % | 30.4 [29.6, 31.3] | +6.1 % | 20.0 (20.1) | n/a (169.0) | n/a (196.9) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 19.7 [19.2, 20.2] | n/a | 20.4 [19.5, 20.9] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 19.2 [18.8, 19.5] | n/a | 19.9 [19.3, 20.3] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 19.5 [18.8, 20.2] | n/a | 20.0 [19.4, 20.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 19.2 [18.9, 20.0] | n/a | 20.4 [19.5, 21.5] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 19.5 [19.1, 20.4] | n/a | 20.1 [19.8, 20.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 19.3 [19.0, 20.0] | n/a | 20.3 [19.2, 21.0] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.8 [12.2, 13.1] | n/a | 12.8 [12.5, 13.5] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.8 [16.0, 17.2] | n/a | 9.6 [9.3, 10.1] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.4 [11.0, 12.0] | n/a | 11.8 [11.3, 12.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 20.7 [19.7, 21.6] | n/a | 9.4 [9.1, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.7 [16.3, 17.8] | n/a | 9.8 [9.1, 10.2] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.5 [20.2, 22.2] | n/a | 9.4 [9.2, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 17.1 [16.5, 18.3] | n/a | 9.7 [9.2, 10.2] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 21.1 [20.4, 21.8] | n/a | 9.5 [9.0, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.4 [18.9, 20.0] | n/a | 20.9 [19.8, 22.4] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.1 [18.1, 19.6] | n/a | 21.6 [20.2, 22.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 89.5 [84.2, 96.0] | n/a | 97.1 [90.1, 105.8] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 83.6 [78.2, 86.9] | n/a | 87.1 [82.4, 92.7] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 15.3 [12.9, 16.7] | n/a | 13.1 [11.6, 14.7] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 80.2 [60.9, 101.0] | n/a | 142.3 [107.3, 163.7] | n/a | 40.3 (40.1) | 40.2 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 86.4 [79.7, 93.8] | n/a | 88.7 [84.6, 94.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 91.3 [85.9, 95.8] | n/a | 98.3 [93.0, 105.7] | n/a | 40.0 (40.1) | 40.0 (n/a) | 40.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.3 [12.8, 17.3] | n/a | 15.4 [14.1, 16.6] | n/a | 40.3 (40.1) | 40.4 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 104.5 [85.3, 123.5] | n/a | 25.8 [20.9, 28.6] | n/a | 40.3 (40.1) | 40.3 (n/a) | 40.3 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 87.0 [82.8, 94.9] | n/a | 99.2 [93.5, 104.8] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 87.0 [80.7, 94.7] | n/a | 100.3 [94.4, 110.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 95.2 [75.4, 119.5] | n/a | 518.4 [513.5, 521.1] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.5 (n/a) |
| iperf3 (reference) | 30/30 | payload | 48.8 [46.7, 52.6] | n/a | 50.3 [47.9, 54.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 100.0 [87.7, 111.0] | n/a | 39.1 [34.1, 41.9] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 55.3 [50.8, 62.2] | n/a | 48.9 [44.9, 51.6] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 135.0 [120.3, 156.8] | n/a | 37.9 [34.0, 42.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 106.0 [99.3, 112.8] | n/a | 58.3 [47.6, 73.0] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 143.0 [113.0, 159.3] | n/a | 36.6 [34.4, 42.6] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 12.4 [11.6, 13.5] | n/a | 13.3 [11.5, 14.5] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 93.8 [83.7, 107.0] | n/a | 58.7 [45.4, 76.7] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 138.0 [114.8, 157.3] | n/a | 37.7 [34.7, 42.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 76.0 [73.7, 82.0] | n/a | 91.6 [86.3, 97.4] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.0 [73.4, 79.4] | n/a | 93.9 [86.8, 99.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 13.3 [10.6, 14.3] | n/a | 15.2 [12.1, 18.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 275.9 [261.2, 280.1] | n/a | 269.9 [266.2, 273.9] | n/a | 160.3 (160.1) | 160.3 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 280.0 [277.3, 282.9] | n/a | 282.3 [279.5, 284.0] | n/a | 160.0 (160.1) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 271.1 [258.6, 277.8] | n/a | 281.5 [277.9, 283.4] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 279.1 [268.1, 285.4] | n/a | 268.5 [265.2, 270.8] | n/a | 160.0 (160.1) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 265.1 [257.9, 271.0] | n/a | 252.7 [248.7, 256.2] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 270.3 [260.5, 275.3] | n/a | 255.1 [249.2, 259.0] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 219.1 [202.4, 232.1] | n/a | 219.9 [201.4, 230.1] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 272.0 [266.3, 276.0] | n/a | 233.5 [225.5, 239.5] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 227.3 [214.4, 234.6] | n/a | 122.6 [121.5, 123.1] | n/a | 160.2 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 272.0 [267.5, 275.8] | n/a | 229.5 [225.3, 238.8] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 270.5 [264.3, 274.8] | n/a | 235.0 [226.5, 241.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 274.0 [270.3, 276.0] | n/a | 227.5 [224.5, 233.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 270.0 [263.3, 274.0] | n/a | 233.0 [225.0, 242.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 274.5 [271.0, 277.8] | n/a | 227.0 [223.0, 234.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 271.1 [267.1, 275.8] | n/a | 275.3 [269.3, 277.9] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 269.6 [265.4, 274.1] | n/a | 271.8 [269.3, 274.5] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 81.5 [81.4, 81.6] | n/a | 20.3 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.7, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.8 [80.8, 80.8] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 81.5 [81.4, 81.5] | n/a | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 81.4 [81.4, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 81.5 [81.4, 81.5] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 74.9 [74.8, 74.9] | n/a | 75.1 [75.0, 75.2] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 70.9 [70.0, 71.3] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.3 [69.3, 69.4] | n/a | 68.8 [68.3, 69.3] | n/a | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 69.9 [69.8, 70.4] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.0 [71.4, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 70.5 [69.8, 71.0] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 72.0 [71.4, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.2 [69.9, 70.9] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 81.0 [80.5, 81.4] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.2, 80.4] | n/a | 80.8 [80.3, 81.9] | n/a | 20.5 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 955.9 [952.9, 956.3] | -0.1 % | 956.2 [953.0, 956.5] | -0.0 % | 20.4 (20.1) | 21.3 (n/a) | 23.5 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 952.0 [946.2, 955.0] | -0.5 % | 956.3 [955.5, 956.9] | -0.0 % | 20.0 (20.1) | 23.0 (n/a) | 29.8 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.8 [949.6, 956.0] | -0.2 % | 955.8 [952.4, 956.3] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 949.3 [942.7, 953.5] | -0.7 % | 956.0 [955.3, 956.3] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.4] | +0.0 % | 956.4 [956.3, 956.5] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 954.0 [943.0, 955.0] | -0.3 % | 913.0 [902.8, 922.8] | -4.5 % | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 940.5 [922.0, 952.8] | -1.7 % | 890.5 [880.3, 902.0] | -6.9 % | 22.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 952.4 [950.8, 953.5] | -0.4 % | 925.3 [920.0, 930.9] | -3.3 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 951.7 [948.3, 953.8] | -0.5 % | 922.4 [912.6, 925.2] | -3.6 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.5, 383.0] | +0.0 % | 20.2 (20.1) | 20.5 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.8 [382.6, 383.0] | +0.1 % | 20.2 (20.1) | 20.3 (n/a) | 20.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.6 [382.5, 382.6] | +0.0 % | 382.8 [382.7, 383.1] | +0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.6 [382.4, 383.1] | -0.0 % | 20.0 (20.1) | 21.0 (n/a) | 20.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.4, 383.0] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.4 [382.2, 382.6] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 19663.6 [13456.2, 25374.6] | 9324.3 [5988.0, 13447.8] | 0.06 | 11 | 1.13 |
| Graphite Meter Terminal | 30/30 | 76795.0 [49685.0, 88967.5] | 106550.0 [76212.5, 171500.0] | 0.07 | 11 | 0.11 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 17330.0 [15177.5, 19702.5] | 17590.0 [16355.0, 18580.0] | 0.42 | 7 | 0.37 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 7820.0 [7652.5, 8160.0] | 7860.0 [7282.5, 8407.5] | 0.93 | 7 | 0.92 |
| Graphite Meter Terminal without loaded latency | 30/30 | 76825.0 [48512.5, 89330.0] | 108100.0 [76522.5, 171775.0] | 0.07 | 11 | 0.11 |
| Graphite Meter Browser, firefox | 30/30 | 5968.2 [4725.5, 7201.7] | 10942.6 [6749.5, 16920.5] | 0.14 | 9 | 1.73 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 20802.5 [13683.0, 25087.6] | 10081.2 [6332.4, 14159.8] | 0.06 | 12 | 0.96 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 6633.2 [4964.9, 8136.6] | 10991.0 [7273.3, 17789.0] | 0.14 | 8 | 1.57 |
| iperf3 (reference) | 30/30 | 47496.2 [33196.5, 62500.1] | 75558.8 [46613.8, 94141.8] | 0.13 | 15 | 0.17 |
| LibreSpeed, chrome | 30/30 | 13212.0 [10765.5, 15733.0] | 6227.0 [4253.8, 10904.5] | 0.28 | 80 | 1.46 |
| LibreSpeed CLI | 30/30 | 47093.9 [31511.0, 48925.5] | 25974.6 [19452.8, 26521.8] | 0.21 | 69 | 0.28 |
| LibreSpeed, firefox | 30/30 | 2688.5 [2120.3, 3106.8] | 6995.0 [4658.8, 7703.8] | 0.27 | 84 | 3.09 |
| LibreSpeed Go backend, chrome | 30/30 | 13084.5 [10616.8, 15355.3] | 6194.0 [4283.8, 10727.8] | 0.30 | 49 | 1.46 |
| LibreSpeed Go backend, firefox | 30/30 | 2748.0 [2081.5, 3121.8] | 6838.0 [4746.0, 7697.0] | 0.27 | 52 | 3.19 |
| LibreSpeed Rust backend, chrome | 30/30 | 13433.5 [10191.3, 15348.0] | 6566.5 [4186.5, 10953.8] | 0.23 | 23 | 1.48 |
| LibreSpeed Rust backend, firefox | 30/30 | 2681.5 [2103.5, 3099.5] | 6684.0 [4648.8, 7648.0] | 0.21 | 26 | 3.23 |
| OpenSpeedTest, chrome | 30/30 | 12414.0 [9697.3, 15181.2] | 6713.4 [4398.9, 11466.3] | 0.16 | 23 | 1.47 |
| OpenSpeedTest, firefox | 30/30 | 4506.5 [2904.9, 5717.9] | 6899.1 [5522.6, 8934.0] | 0.18 | 21 | 2.87 |
