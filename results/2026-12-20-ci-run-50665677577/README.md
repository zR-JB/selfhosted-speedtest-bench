# GitHub runner benchmark, 20.12.2026

**5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule).
The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs.

[Benchmark source at 46b48a77f8648c4c1198398aeb9567f7426e9c43](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/46b48a77f8648c4c1198398aeb9567f7426e9c43) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/50665677577)
[Provenance and exact pins](provenance.json) · [Retained scalar measurements](measurements.json.gz) · [Server CPU by phase](server-cpu.md) · [Bench overview](../../README.md) · [Previous report](../2026-12-14-ci-run-49352083662)

The workflow stores the detailed artifacts and screenshots for its retention window. The scalar archive
keeps the inputs used by the overview charts and tables. Read it with `gzip -dc measurements.json.gz`.
Provenance records the job order, CPU allocation, pinned releases and workload definitions.

To regenerate the overview tables and charts from the committed archive, run
`python3 bench/report.py 50665677577 --from-archive --rerender` from the repository root.
The renderer uses Python 3 with Matplotlib. When this is the latest run, the command also updates
the root README. Regenerating the detailed pass tables requires all 15 job artifacts, Node.js 22 or later,
and the benchmark source revision in local Git history. Use
`python3 bench/report.py 50665677577 /path/to/artifacts --rerender` while they remain available.

## Tested versions

| Tested release | Version |
| --- | ---: |
| Graphite Meter Browser | 0.14.14 |
| Graphite Meter without loaded latency | 0.14.14 |
| LibreSpeed | 6.3.3 |
| LibreSpeed Go backend | 1.1.6 |
| LibreSpeed Rust backend | 1.4.0 |
| OpenSpeedTest | 2.5.4 |
| Graphite Meter Terminal | 0.14.14 |
| Graphite Meter Terminal without loaded latency | 0.14.14 |
| LibreSpeed CLI | 1.0.15 |
| Chrome | 159.0.8154.112 |
| Firefox | 162.0.1 |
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
| Graphite Meter Browser · Chrome | **956.2** / **955.5** | **9.56** / 6.68 | 18.4 / 20.5 |
| Graphite Meter without loaded latency · Chrome | 955.3 / **955.5** | **9.56** / **7.13** | 18.5 / 19.9 |
| LibreSpeed · Chrome | 956.0 / 945.5 | **9.56** / 5.18 | 16.8 / 9.5 |
| LibreSpeed Go backend · Chrome | 955.0 / 952.5 | 9.54 / 5.23 | 16.6 / 9.4 |
| LibreSpeed Rust backend · Chrome | 953.5 / 952.5 | 9.54 / 5.26 | 16.5 / 9.6 |
| OpenSpeedTest · Chrome | 954.4 / 952.5 | **9.56** / 5.43 | **19.2** / **21.1** |
| Graphite Meter Terminal | **956.5** / **956.3** | **9.56** / **9.56** | 18.2 / 19.7 |
| Graphite Meter Terminal without loaded latency | 956.4 / **956.3** | **9.56** / **9.56** | **18.3** / **19.8** |
| LibreSpeed CLI | 939.5 / 870.5 | 9.36 / 8.22 | 11.2 / 11.4 |
| iperf3 (reference) | 956.4 / 956.4 | 9.56 / 9.56 | 12.8 / 12.9 |

### 10 Gbit/s upload spread

Each cell shows the median [25th, 75th percentile] and number of VMs. The last column uses matched same-VM, same-pass iperf3 rates. A lower achieved rate can come from any part of the test setup.

Graphite Meter Browser’s same-pass upload difference from OpenSpeedTest in Chrome was **+1.23 Gbit/s** (middle 50% +0.95 to +1.35). Graphite Meter Browser reported more on **15/15 matched VMs**.

| Tool or client | Upload (Gbit/s) | Paired difference from iperf3 (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.68 [4.85, 6.80] (n=15) | -30.2 [-49.3, -28.9] (n=15) |
| Graphite Meter without loaded latency · Chrome | 7.13 [5.24, 7.35] (n=15) | -25.5 [-45.2, -23.1] (n=15) |
| LibreSpeed · Chrome | 5.18 [3.89, 5.27] (n=15) | -45.9 [-59.3, -44.9] (n=15) |
| LibreSpeed Go backend · Chrome | 5.23 [3.89, 5.34] (n=15) | -45.4 [-59.3, -44.2] (n=15) |
| LibreSpeed Rust backend · Chrome | 5.26 [3.83, 5.29] (n=15) | -45.0 [-59.9, -44.7] (n=15) |
| OpenSpeedTest · Chrome | 5.43 [3.92, 5.52] (n=15) | -43.2 [-59.0, -42.3] (n=15) |
| Graphite Meter Browser · Firefox | 7.98 [5.35, 8.46] (n=15) | -16.5 [-44.1, -11.6] (n=15) |
| Graphite Meter without loaded latency · Firefox | 8.27 [5.52, 8.81] (n=15) | -13.5 [-42.3, -7.8] (n=15) |
| LibreSpeed · Firefox | 6.03 [4.75, 6.19] (n=15) | -36.9 [-50.4, -35.3] (n=15) |
| LibreSpeed Go backend · Firefox | 5.92 [4.86, 6.25] (n=15) | -38.1 [-49.2, -34.7] (n=15) |
| LibreSpeed Rust backend · Firefox | 5.88 [4.74, 6.20] (n=15) | -38.5 [-50.4, -35.2] (n=15) |
| OpenSpeedTest · Firefox | 6.53 [5.25, 6.90] (n=15) | -31.7 [-45.1, -27.8] (n=15) |
| Graphite Meter Terminal | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | 9.56 [9.56, 9.56] (n=15) | 0.0 [0.0, 0.0] (n=15) |
| LibreSpeed CLI | 8.22 [8.16, 8.25] (n=15) | -14.1 [-14.6, -13.8] (n=15) |
| iperf3 (reference) | 9.56 [9.56, 9.56] (n=15) | — |

### Matched 1 Gbit/s agreement

Signed percentage differences from iperf3 on the same VM and pass. Each cell shows the median [25th, 75th percentile] and number of VMs after reducing the matched pass differences within each VM. Tests ran sequentially. App and iperf3 start times were a median of 2.9 minutes apart (maximum 9.7).

| Tool or client | Download difference (%) | Upload difference (%) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | **0.0** [-0.2, 0.0] (n=15) | **-0.1** [-3.6, 0.0] (n=15) |
| Graphite Meter without loaded latency · Chrome | -0.1 [-0.2, 0.0] (n=15) | **-0.1** [-1.5, 0.0] (n=15) |
| LibreSpeed · Chrome | **0.0** [-0.1, +0.1] (n=15) | -1.1 [-1.6, -1.0] (n=15) |
| LibreSpeed Go backend · Chrome | -0.1 [-0.3, -0.1] (n=15) | -0.4 [-0.8, -0.4] (n=15) |
| LibreSpeed Rust backend · Chrome | -0.3 [-0.3, -0.2] (n=15) | -0.4 [-0.8, -0.2] (n=15) |
| OpenSpeedTest · Chrome | -0.2 [-0.6, -0.1] (n=15) | -0.4 [-0.7, +0.2] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-1.7, -0.1] (n=15) | **-0.1** [-6.0, 0.0] (n=15) |
| Graphite Meter without loaded latency · Firefox | **0.0** [-0.9, 0.0] (n=15) | **-0.1** [-4.1, 0.0] (n=15) |
| LibreSpeed · Firefox | -1.0 [-2.0, -0.4] (n=15) | -2.9 [-3.5, -2.7] (n=15) |
| LibreSpeed Go backend · Firefox | -2.4 [-3.4, -0.6] (n=15) | -3.0 [-3.5, -2.7] (n=15) |
| LibreSpeed Rust backend · Firefox | -1.2 [-2.8, -0.8] (n=15) | -3.1 [-3.9, -2.5] (n=15) |
| OpenSpeedTest · Firefox | -0.2 [-0.3, 0.0] (n=15) | -0.3 [-0.5, -0.1] (n=15) |
| Graphite Meter Terminal | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| Graphite Meter Terminal without loaded latency | **0.0** [0.0, 0.0] (n=15) | **0.0** [0.0, 0.0] (n=15) |
| LibreSpeed CLI | -1.8 [-2.1, -1.4] (n=15) | -9.0 [-9.0, -8.9] (n=15) |

### Unshaped throughput and client CPU

Unshaped runs remove the rate limit and artificial delay, with offloads enabled. The runner gives the
server one vCPU and the client two. The tool, client, server and VM can all affect the observed rate.
These are single-test results on a virtual link. Production capacity also depends on the network and
simultaneous demand.
Each maximum is the fastest retained pass in that direction. The two maxima can come from different passes. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows, where recorded) by total shaper GB.

| Tool or client | Median down / up (Gbit/s) | Max down / up (Gbit/s) | Client CPU (s/GB) |
| --- | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.3 / 12.4 | 32.5 / 14.2 | 0.78 |
| Graphite Meter without loaded latency · Chrome | **29.2** / **13.8** | 34.2 / 15.1 | 0.69 |
| LibreSpeed · Chrome | 15.5 / 10.7 | 17.0 / 11.3 | 1.15 |
| LibreSpeed Go backend · Chrome | 15.4 / 10.7 | 17.1 / 11.3 | 1.14 |
| LibreSpeed Rust backend · Chrome | 15.1 / 10.8 | 17.1 / 11.3 | 1.16 |
| OpenSpeedTest · Chrome | 14.8 / 11.3 | 17.3 / 11.9 | 1.09 |
| Graphite Meter Browser · Firefox | 7.7 / **16.1** | 8.2 / 18.7 | 1.41 |
| Graphite Meter without loaded latency · Firefox | **8.1** / **16.1** | 8.7 / 20.0 | 1.27 |
| LibreSpeed · Firefox | 2.9 / 7.6 | 3.4 / 8.8 | 2.66 |
| LibreSpeed Go backend · Firefox | 3.1 / 7.5 | 3.5 / 9.1 | 2.65 |
| LibreSpeed Rust backend · Firefox | 3.1 / 7.6 | 3.5 / 8.8 | 2.66 |
| OpenSpeedTest · Firefox | 5.6 / 8.6 | 6.2 / 9.5 | 2.20 |
| Graphite Meter Terminal | **84.8** / 232.9 | 86.7 / 251.1 | 0.06 |
| Graphite Meter Terminal without loaded latency | **84.8** / **233.7** | 87.3 / 252.9 | 0.06 |
| LibreSpeed CLI | 49.3 / 26.3 | 51.2 / 29.8 | 0.25 |
| iperf3 (reference) | 62.0 / 93.7 | 64.6 / 106.4 | 0.13 |

#### Unshaped native upload by runner hardware

Upload medians in Gbit/s. “GM above iperf3” counts VMs after matching same-pass comparisons. CPU, kernel and runner conditions vary together. Groups with one VM show that VM’s median.

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 9/9 on AWS-kernel VMs, 6/6 on Azure-kernel VMs.

| CPU and kernel | VMs | Graphite Meter Terminal | Graphite Meter Terminal without loaded latency | LibreSpeed CLI | iperf3 | GM above iperf3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AMD EPYC 9V45 96-Core Processor (7.0.0-1020-azure) | 1 | 102.0 | 95.9 | 25.3 | 75.1 | 1/1 |
| AMD EPYC 9V74 80-Core Processor (7.0.0-1020-azure) | 3 | 85.0 | 84.8 | 18.3 | 42.9 | 3/3 |
| INTEL(R) XEON(R) PLATINUM 8573C (7.0.0-1020-azure) | 1 | 94.9 | 108.5 | 23.1 | 57.8 | 1/1 |
| Intel(R) Xeon(R) 6973P-C (7.0.0-1020-azure) | 1 | 163.9 | 131.2 | 29.7 | 76.4 | 1/1 |
| Intel(R) Xeon(R) 6975P-C (7.0.0-1018-aws) | 9 | 239.3 | 234.9 | 26.6 | 96.0 | 9/9 |

### Server resources at 1 Gbit/s

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **6.5 / 6.6 s** (Chrome) and **7.0 / 6.6 s** (Firefox), LibreSpeed (Chrome) **6.9 / 8.5 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.3 / 11.5 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.2 s**.

| Tool or client | Down / up (Mbit/s) | Down CPU (s/GB) | Up CPU (s/GB) | Peak RAM (MB) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 956.2 / 955.5 | 0.253 | 0.123 | 15.7 |
| Graphite Meter without loaded latency · Chrome | 955.3 / 955.5 | 0.255 | **0.110** | **15.5** |
| LibreSpeed · Chrome | 956.0 / 945.5 | 0.490 | 6.219 | 78.0 |
| LibreSpeed Go backend · Chrome | 955.0 / 952.5 | 0.433 | 5.592 | 48.1 |
| LibreSpeed Rust backend · Chrome | 953.5 / 952.5 | 0.368 | 4.358 | 22.5 |
| OpenSpeedTest · Chrome | 954.4 / 952.5 | **0.163** | 3.803 | 29.4 |
| Graphite Meter Terminal | 956.5 / 956.3 | 0.178 | 0.143 | **14.7** |
| Graphite Meter Terminal without loaded latency | 956.4 / 956.3 | **0.149** | **0.140** | 15.0 |
| LibreSpeed CLI | 939.5 / 870.5 | 0.320 | 2.402 | 66.8 |
| iperf3 (reference) | 956.4 / 956.4 | 0.201 | 5.275 | 19.3 |
| Graphite Meter Browser · Firefox | 955.0 / 955.3 | 0.285 | 0.157 | **15.3** |
| Graphite Meter without loaded latency · Firefox | 955.6 / 955.6 | 0.291 | **0.130** | 15.4 |
| LibreSpeed · Firefox | 946.5 / 929.0 | 0.549 | 6.010 | 83.7 |
| LibreSpeed Go backend · Firefox | 934.0 / 928.0 | 0.508 | 5.580 | 51.9 |
| LibreSpeed Rust backend · Firefox | 945.0 / 927.0 | 0.463 | 3.993 | 26.5 |
| OpenSpeedTest · Firefox | 954.8 / 953.5 | **0.171** | 4.351 | 29.5 |

Absolute server CPU time for the complete 1 Gbit/s test and each transfer phase.

| Tool or client | Down / up time (s) | Download (CPU s) | Upload (CPU s) | Test total (CPU s) |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 6.5 / 6.6 | 0.20 | 0.11 | 0.34 |
| Graphite Meter without loaded latency · Chrome | 6.5 / 6.6 | 0.20 | 0.09 | 0.31 |
| LibreSpeed · Chrome | 6.9 / 8.5 | 0.42 | 6.29 | 6.82 |
| LibreSpeed Go backend · Chrome | 6.9 / 8.6 | 0.37 | 5.73 | 6.15 |
| LibreSpeed Rust backend · Chrome | 6.9 / 8.5 | 0.31 | 4.47 | 4.80 |
| OpenSpeedTest · Chrome | 14.8 / 12.4 | 0.30 | 5.85 | 6.15 |
| Graphite Meter Terminal | 11.3 / 11.5 | 0.25 | 0.20 | 0.47 |
| Graphite Meter Terminal without loaded latency | 11.3 / 11.4 | 0.21 | 0.20 | 0.42 |
| LibreSpeed CLI | 15.7 / 15.1 | 0.62 | 4.33 | 5.02 |
| iperf3 (reference) | 12.1 / 12.2 | 0.31 | 8.00 | 8.32 |
| Graphite Meter Browser · Firefox | 7.0 / 6.6 | 0.24 | 0.14 | 0.39 |
| Graphite Meter without loaded latency · Firefox | 6.6 / 6.6 | 0.24 | 0.12 | 0.36 |
| LibreSpeed · Firefox | 6.8 / 8.2 | 0.44 | 5.83 | 6.30 |
| LibreSpeed Go backend · Firefox | 6.8 / 8.2 | 0.42 | 5.35 | 5.78 |
| LibreSpeed Rust backend · Firefox | 6.8 / 8.2 | 0.38 | 3.84 | 4.26 |
| OpenSpeedTest · Firefox | 14.8 / 12.4 | 0.31 | 6.67 | 6.99 |

### Graphite Meter without loaded latency

Within each client, both profiles use the same server build, automatic connection settings, and transfer durations. The variant skips the app’s idle-latency stage and loaded probes. Each cell is **without loaded latency minus default** on the same VM and pass, summarized across VMs as median [middle 50%]. Total server CPU includes the skipped idle stage.

| Path | Client | Download (Mbit/s) | Upload (Mbit/s) | Download server CPU (s/GB) | Upload server CPU (s/GB) | Total server CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Gbit/s | Chrome | -0.4 [-0.7, -0.1] (n=15) | +0.6 [0.0, +14.7] (n=15) | -0.015 [-0.028, +0.023] (n=15) | -0.002 [-0.022, +0.001] (n=15) | -0.02 [-0.04, 0.00] (n=15) |
| 1 Gbit/s | Firefox | +1.0 [+0.4, +2.5] (n=15) | +0.8 [+0.1, +10.1] (n=15) | +0.006 [-0.004, +0.020] (n=15) | -0.011 [-0.037, -0.003] (n=15) | -0.03 [-0.08, 0.00] (n=15) |
| 1 Gbit/s | Terminal | -0.2 [-0.3, 0.0] (n=15) | 0.0 [-0.1, +0.1] (n=15) | -0.022 [-0.032, -0.012] (n=15) | -0.005 [-0.016, +0.012] (n=15) | -0.05 [-0.08, -0.02] (n=15) |
| 10 Gbit/s | Terminal | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | +0.001 [0.000, +0.001] (n=15) | 0.000 [-0.001, 0.000] (n=15) | -0.02 [-0.04, -0.01] (n=15) |
| Unshaped | Terminal | +75.0 [-307.5, +635.0] (n=15) | -225.0 [-5,100.0, +592.5] (n=15) | 0.000 [-0.001, +0.001] (n=15) | +0.001 [0.000, +0.001] (n=15) | -0.07 [-0.08, -0.06] (n=15) |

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
| Graphite Meter Browser · Chrome | 955.5 | 1,030.5 | 951.7 [933.6, 956.1] (n=15) | 5/30 |
| Graphite Meter without loaded latency · Chrome | 955.5 | 1,031.1 | 948.5 [946.8, 952.2] (n=15) | 5/30 |
| LibreSpeed · Chrome | 945.5 | 1,009.4 | 947.1 [941.5, 954.6] (n=15) | 0/30 |
| LibreSpeed Go backend · Chrome | 952.5 | 1,018.2 | 952.5 [949.0, 959.9] (n=15) | 10/30 |
| LibreSpeed Rust backend · Chrome | 952.5 | 1,015.4 | 952.8 [947.8, 956.6] (n=15) | 6/30 |
| OpenSpeedTest · Chrome | 952.5 | 1,029.2 | 972.1 [969.9, 975.9] (n=15) | 9/30 |
| Graphite Meter Browser · Firefox | 955.3 | 1,031.3 | 948.7 [913.6, 954.6] (n=15) | 7/30 |
| Graphite Meter without loaded latency · Firefox | 955.6 | 1,031.8 | 950.1 [929.5, 952.3] (n=15) | 7/30 |
| LibreSpeed · Firefox | 929.0 | 971.8 | 925.0 [923.3, 933.2] (n=15) | 0/30 |
| LibreSpeed Go backend · Firefox | 928.0 | 976.5 | 927.0 [920.8, 930.1] (n=15) | 0/30 |
| LibreSpeed Rust backend · Firefox | 927.0 | 973.3 | 924.0 [919.2, 931.0] (n=15) | 0/30 |
| OpenSpeedTest · Firefox | 953.5 | 1,029.0 | 970.6 [962.8, 973.1] (n=15) | 4/30 |
| Graphite Meter Terminal | 956.3 | 1,028.2 | 972.7 [971.8, 975.1] (n=15) | 10/30 |
| Graphite Meter Terminal without loaded latency | 956.3 | 1,029.0 | 979.4 [977.2, 980.8] (n=15) | 14/30 |
| LibreSpeed CLI | 870.5 | 1,016.1 | 939.7 [939.4, 940.5] (n=15) | 0/30 |
| iperf3 (reference) | 956.4 | 1,027.3 | 980.9 [978.9, 981.4] (n=15) | — |

**30 Mbit/s upload, deep FIFO**

| Tool or client | App rate | Shaper | Server RX | Above iperf3 |
| --- | ---: | ---: | ---: | ---: |
| Graphite Meter Browser · Chrome | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 12/30 |
| Graphite Meter without loaded latency · Chrome | 28.7 | 30.9 | 29.5 [29.4, 29.5] (n=15) | 12/30 |
| LibreSpeed · Chrome | 29.6 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 28/30 |
| LibreSpeed Go backend · Chrome | 28.0 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 10/30 |
| LibreSpeed Rust backend · Chrome | 28.2 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 12/30 |
| OpenSpeedTest · Chrome | 29.6 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 26/30 |
| Graphite Meter Browser · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 10/30 |
| Graphite Meter without loaded latency · Firefox | 28.7 | 30.9 | 29.4 [29.4, 29.5] (n=15) | 10/30 |
| LibreSpeed · Firefox | 29.0 | 30.9 | 29.8 [29.8, 29.8] (n=15) | 22/30 |
| LibreSpeed Go backend · Firefox | 29.3 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 26/30 |
| LibreSpeed Rust backend · Firefox | 29.3 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 25/30 |
| OpenSpeedTest · Firefox | 30.1 | 30.9 | 29.8 [29.7, 29.8] (n=15) | 30/30 |
| Graphite Meter Terminal | 28.7 | 30.9 | 29.4 [29.3, 29.5] (n=15) | 14/30 |
| Graphite Meter Terminal without loaded latency | 28.7 | 30.9 | 29.5 [29.5, 29.6] (n=15) | 12/30 |
| LibreSpeed CLI | 29.0 | 30.9 | 29.7 [29.7, 29.8] (n=15) | 29/30 |
| iperf3 (reference) | 28.7 | 30.9 | 29.8 [29.8, 29.8] (n=15) | — |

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
| LibreSpeed · Chrome | +0.1 [+0.1, +0.2] (n=15) | +0.2 [+0.1, +0.2] (n=15) | -0.1 [-0.1, +0.3] (n=15) |
| LibreSpeed Go backend · Chrome | 0.0 [0.0, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| LibreSpeed Rust backend · Chrome | 0.0 [-0.1, 0.0] (n=15) | 0.0 [0.0, 0.0] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| OpenSpeedTest · Chrome | -0.1 [-0.1, -0.1] (n=15) | -0.1 [-0.1, +0.1] (n=15) | +0.4 [-0.1, +0.6] (n=15) |
| Graphite Meter Browser · Firefox | -0.1 [-0.1, -0.1] (n=15) | +0.4 [+0.2, +0.6] (n=15) | -0.1 [-0.2, +0.1] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — | — |
| LibreSpeed · Firefox | +0.9 [+0.9, +1.4] (n=15) | +0.9 [+0.9, +1.3] (n=15) | +1.8 [+1.4, +1.9] (n=15) |
| LibreSpeed Go backend · Firefox | +0.9 [+0.9, +0.9] (n=15) | +0.9 [+0.8, +0.9] (n=15) | +1.3 [+0.9, +1.4] (n=15) |
| LibreSpeed Rust backend · Firefox | +0.9 [+0.9, +0.9] (n=15) | +0.9 [+0.8, +1.1] (n=15) | +0.9 [+0.9, +1.3] (n=15) |
| OpenSpeedTest · Firefox | -0.1 [-0.1, +0.4] (n=15) | +0.8 [+0.4, +0.9] (n=15) | +0.8 [+0.4, +0.9] (n=15) |
| Graphite Meter Terminal | +0.1 [0.0, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | -0.1 [-0.2, -0.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — | — |
| LibreSpeed CLI | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) | +0.1 [+0.1, +0.1] (n=15) |

### Latency under load on a FIFO

Each cell shows the app’s reported latency followed by the queue-based estimate, in ms.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | 147.8 / 139.2 | 193.3 / 190.1 |
| Graphite Meter without loaded latency · Chrome | — / 139.6 | — / 186.4 |
| Graphite Meter Browser · Firefox | 152.5 / 138.6 | 195.5 / 189.7 |
| Graphite Meter without loaded latency · Firefox | — / 142.2 | — / 189.7 |
| Graphite Meter Terminal | 178.0 / 170.1 | 198.5 / 195.0 |
| Graphite Meter Terminal without loaded latency | — / 169.2 | — / 194.7 |

Paired app minus queue estimate in ms, summarized within VMs, then across VMs.

| Tool or client | During download (ms) | During upload (ms) |
| --- | ---: | ---: |
| Graphite Meter Browser · Chrome | +9.2 [+7.5, +10.3] (n=15) | +4.8 [+3.0, +5.4] (n=15) |
| Graphite Meter without loaded latency · Chrome | — | — |
| Graphite Meter Browser · Firefox | +15.4 [+11.1, +18.7] (n=15) | +5.8 [+4.4, +6.8] (n=15) |
| Graphite Meter without loaded latency · Firefox | — | — |
| Graphite Meter Terminal | +8.3 [+6.1, +9.6] (n=15) | +3.5 [+2.8, +4.1] (n=15) |
| Graphite Meter Terminal without loaded latency | — | — |

## Pooled pass tables

The tables below pool all retained completed passes for each configuration, including alternate
transports. Their comparison columns show the difference from the modeled TCP payload ceiling
when iperf3 reaches at least 98% of the model in both directions. QUIC rows show measured rates separately.
The matched comparison above uses the measured same-pass receiver rate.
Below-ceiling rates can reflect any constraint on the end-to-end transfer.

[100 Mbit/s](#100100-mbits-20-ms-rtt-fq_codel) · [1 Gbit/s](#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s](#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Deep FIFO](#30030-mbits-20-ms-rtt-200-ms-fifo) · [1% loss](#100100-mbits-40-ms-rtt-1--loss-each-way-fq_codel) · [0.1% loss](#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [160 ms RTT](#300300-mbits-160-ms-rtt-fq_codel) · [Competing traffic](#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Reverse proxy](#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Two servers](#two-servers-200200-mbits-path-each-20-ms-rtt-fq_codel) · [Unshaped](#unshaped-offloads-on-as-fast-as-the-host-allows)

<!-- pooled-pass-tables -->
Jobs: 15. Runs: 5490, of which 0 left out from blocks on a busy host. Hosts: AMD EPYC 9V74 80-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful); Intel(R) Xeon(R) 6975P-C (4 CPUs, kernel 7.0.0-1018-aws, rootful); Intel(R) Xeon(R) 6973P-C (4 CPUs, kernel 7.0.0-1020-azure, rootful); INTEL(R) XEON(R) PLATINUM 8573C (4 CPUs, kernel 7.0.0-1020-azure, rootful); AMD EPYC 9V45 96-Core Processor (4 CPUs, kernel 7.0.0-1020-azure, rootful).
Tools: Graphite Meter 0.14.14, LibreSpeed 6.3.3, LibreSpeed Go backend 1.1.6, LibreSpeed Rust backend 1.4.0, OpenSpeedTest 2.5.4, Graphite Meter terminal client 0.14.14, LibreSpeed CLI 1.0.15. Browsers: chrome 159.0.8154.112, firefox 162.0.1.

## 100/100 Mbit/s, 20 ms RTT, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | 20.2 (20.1) | 20.4 (n/a) | 20.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 95.8 [95.8, 95.9] | +0.2 % | 95.8 [95.7, 95.9] | +0.2 % | 20.1 (20.1) | 20.2 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 95.9 [95.8, 95.9] | +0.2 % | 95.8 [95.8, 95.9] | +0.2 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | 20.0 (20.1) | 22.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 95.6 [95.6, 95.6] | -0.0 % | 95.6 [95.6, 95.7] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 95.6 [95.5, 95.6] | -0.0 % | 95.6 [95.6, 95.7] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 95.2 [95.2, 95.2] | -0.5 % | 96.3 [95.8, 96.8] | +0.6 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 94.7 [94.7, 94.8] | -0.9 % | 92.1 [91.4, 93.0] | -3.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 95.3 [95.2, 95.5] | -0.4 % | 95.5 [95.1, 96.2] | -0.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 95.7 [95.2, 95.7] | +0.1 % | 95.3 [94.9, 95.6] | -0.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 95.1 [95.1, 95.3] | -0.6 % | 95.8 [95.3, 96.4] | +0.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 95.2 [95.2, 95.7] | -0.5 % | 95.3 [94.6, 95.8] | -0.3 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 95.2 [95.1, 95.4] | -0.5 % | 95.7 [95.2, 96.0] | +0.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 95.5 [95.4, 95.6] | -0.1 % | 96.0 [95.5, 96.4] | +0.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 95.7 [95.6, 95.8] | +0.1 % | 96.1 [95.6, 96.4] | +0.5 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.2 [955.4, 956.4] | -0.0 % | 955.5 [911.8, 956.1] | -0.1 % | 20.2 (20.1) | 21.6 (n/a) | 22.9 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 956.5 [956.3, 956.6] | +0.0 % | 956.4 [956.2, 956.4] | -0.0 % | 20.1 (20.1) | 20.4 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 953.2 [953.2, 953.2] | -0.3 % | 953.2 [953.2, 953.2] | -0.3 % | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 949.3 [949.3, 949.4] | n/a | 948.8 [948.8, 948.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.3 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 956.4 [956.2, 956.5] | -0.0 % | 956.3 [956.1, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 954.2 [942.2, 956.2] | -0.2 % | 955.4 [900.0, 956.2] | -0.1 % | 20.0 (20.1) | 32.0 (n/a) | 28.5 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 950.9 [950.8, 951.1] | -0.6 % | 938.7 [927.7, 945.0] | -1.8 % | 20.2 (20.1) | 20.7 (n/a) | 23.4 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 949.7 [948.2, 952.1] | n/a | 821.7 [754.4, 846.3] | n/a | 20.2 (20.1) | 20.5 (n/a) | 23.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 955.6 [954.8, 955.9] | -0.1 % | 955.6 [941.0, 956.2] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 955.4 [947.5, 956.1] | -0.1 % | 955.4 [904.5, 956.1] | -0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 946.2 [945.3, 947.9] | n/a | 747.0 [704.3, 753.2] | n/a | 20.4 (20.1) | 20.5 (n/a) | 22.9 (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.3, 956.5] | +0.0 % | 956.4 [956.3, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 957.0 [954.0, 958.0] | +0.1 % | 945.5 [943.0, 946.8] | -1.1 % | 20.3 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 940.5 [935.0, 943.9] | -1.7 % | 871.2 [869.5, 871.6] | -8.9 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 946.0 [934.5, 952.8] | -1.1 % | 929.0 [920.3, 932.8] | -2.9 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 955.0 [953.3, 956.0] | -0.1 % | 949.0 [946.0, 958.8] | -0.8 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 941.0 [925.5, 951.0] | -1.6 % | 927.0 [919.0, 932.0] | -3.1 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 945.5 [943.3, 947.0] | -1.1 % | 414.0 [413.0, 416.8] | -56.7 % | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 954.0 [953.0, 955.8] | -0.3 % | 952.0 [948.0, 955.0] | -0.5 % | 20.1 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 946.0 [927.3, 948.8] | -1.1 % | 927.5 [920.3, 932.8] | -3.0 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 953.9 [950.7, 955.0] | -0.3 % | 952.3 [948.5, 957.6] | -0.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 954.2 [953.5, 956.3] | -0.2 % | 953.6 [951.7, 955.7] | -0.3 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 949.3 [947.8, 951.2] | -0.7 % | 937.6 [933.6, 939.7] | -2.0 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 10/10 Gbit/s, 2 ms RTT, fq_codel, offloads on

Link rate 10000 / 10000 Mbit/s; payload rate 9564.1 / 9564.1 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 9563.3 [9561.7, 9564.0] | -0.0 % | 6558.5 [4896.9, 6843.9] | -31.4 % | 2.1 (2.1) | 2.7 (n/a) | 3.6 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | 2.1 (2.1) | 2.1 (n/a) | 2.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 9530.0 [9530.0, 9530.0] | -0.4 % | 9530.0 [9530.0, 9530.0] | -0.4 % | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 7045.0 [6855.0, 7195.0] | n/a | 7080.0 [6380.0, 7650.0] | n/a | 2.1 (2.1) | 2.2 (n/a) | 2.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 9560.0 [9560.0, 9560.0] | -0.0 % | 9560.0 [9560.0, 9560.0] | -0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 7118.8 [5473.3, 7422.3] | -25.6 % | 7879.8 [5257.0, 8478.9] | -17.6 % | 2.0 (2.1) | 3.0 (n/a) | 21.3 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 7152.8 [5531.3, 7271.0] | -25.2 % | 4441.5 [3282.4, 4533.9] | -53.6 % | 2.1 (2.1) | 2.7 (n/a) | 3.1 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 2440.6 [2019.2, 2520.4] | n/a | 1548.8 [826.8, 1568.0] | n/a | 2.1 (2.1) | 2.5 (n/a) | 5.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 9562.8 [9561.8, 9563.6] | -0.0 % | 6983.3 [5187.5, 7441.8] | -27.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 7540.6 [5966.2, 7804.4] | -21.2 % | 8219.6 [5479.3, 8769.0] | -14.1 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 2402.3 [2053.0, 2440.8] | n/a | 1142.7 [761.2, 1161.3] | n/a | 2.2 (2.1) | 2.6 (n/a) | 3.4 (n/a) |
| iperf3 (reference) | 30/30 | payload | 9564.2 [9564.1, 9564.3] | +0.0 % | 9564.3 [9564.2, 9564.4] | +0.0 % | n/a (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 9554.5 [9480.8, 9580.8] | -0.1 % | 5162.0 [3873.5, 5283.0] | -46.0 % | 2.2 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 9355.5 [9355.2, 9356.2] | -2.2 % | 8227.1 [8161.3, 8261.3] | -14.0 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 3074.0 [2496.0, 3281.5] | -67.9 % | 5991.5 [4589.3, 6188.5] | -37.4 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 9546.5 [9526.3, 9551.0] | -0.2 % | 5194.5 [3879.8, 5324.0] | -45.7 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 3045.5 [2368.3, 3358.8] | -68.2 % | 5898.0 [4746.5, 6247.8] | -38.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 4395.5 [4171.8, 4482.3] | -54.0 % | 3320.5 [3139.3, 3388.0] | -65.3 % | 2.1 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 9537.0 [9498.0, 9573.5] | -0.3 % | 5227.0 [3788.8, 5291.8] | -45.3 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 3255.5 [2311.5, 3415.0] | -66.0 % | 5810.5 [4679.3, 6212.8] | -39.2 % | 3.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 9558.7 [9546.1, 9565.1] | -0.1 % | 5399.6 [3883.6, 5505.1] | -43.5 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 5527.3 [3640.3, 5765.1] | -42.2 % | 6495.2 [5108.4, 6954.5] | -32.1 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 5842.7 [4899.8, 6031.4] | -38.9 % | 4122.4 [3285.8, 4309.7] | -56.9 % | 2.0 (2.1) | n/a (n/a) | n/a (n/a) |

## 300/30 Mbit/s, 20 ms RTT, 200 ms FIFO

Link rate 300 / 30 Mbit/s; payload rate 286.9 / 28.7 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 147.8 (139.8) | 193.1 (189.1) |
| Graphite Meter Terminal | 30/30 | payload | 286.9 [286.9, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.2 (20.1) | 177.0 (168.8) | 199.0 (195.0) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (170.1) | n/a (194.6) |
| Graphite Meter Browser, firefox | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | 20.0 (20.1) | 152.0 (137.5) | 193.3 (188.8) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 286.9 [286.8, 286.9] | -0.0 % | 28.7 [28.7, 28.7] | -0.1 % | n/a (20.1) | n/a (140.2) | n/a (187.1) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.7, 28.7] | -0.0 % | n/a (20.1) | n/a (141.2) | n/a (189.1) |
| iperf3 (reference) | 30/30 | payload | 286.9 [286.9, 287.0] | -0.0 % | 28.7 [28.6, 28.7] | -0.0 % | n/a (20.1) | n/a (175.7) | n/a (187.1) |
| LibreSpeed, chrome | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.6 [29.1, 30.0] | +3.0 % | 20.3 (20.1) | n/a (159.6) | n/a (186.4) |
| LibreSpeed CLI | 30/30 | payload | 283.0 [281.7, 284.0] | -1.4 % | 29.0 [29.0, 29.4] | +1.2 % | 20.2 (20.1) | n/a (173.8) | n/a (173.4) |
| LibreSpeed, firefox | 30/30 | payload | 285.0 [283.0, 286.0] | -0.7 % | 29.3 [28.7, 29.4] | +1.9 % | 21.0 (20.1) | n/a (164.4) | n/a (185.6) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 285.5 [284.0, 287.0] | -0.5 % | 28.2 [27.6, 28.8] | -1.7 % | 20.1 (20.1) | n/a (164.5) | n/a (166.8) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 285.5 [283.3, 286.0] | -0.5 % | 29.3 [28.9, 29.6] | +2.1 % | 21.0 (20.1) | n/a (161.9) | n/a (185.7) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 286.0 [286.0, 287.0] | -0.3 % | 27.9 [27.5, 28.9] | -2.8 % | 20.1 (20.1) | n/a (160.5) | n/a (171.3) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 286.0 [285.0, 287.0] | -0.3 % | 29.4 [28.8, 29.6] | +2.3 % | 21.0 (20.1) | n/a (157.0) | n/a (187.4) |
| OpenSpeedTest, chrome | 30/30 | payload | 286.1 [286.0, 286.9] | -0.3 % | 29.9 [29.0, 31.3] | +4.4 % | 20.0 (20.1) | n/a (161.6) | n/a (196.9) |
| OpenSpeedTest, firefox | 30/30 | payload | 286.5 [285.9, 287.4] | -0.1 % | 30.0 [29.5, 31.2] | +4.6 % | 20.0 (20.1) | n/a (176.0) | n/a (197.7) |

## 100/100 Mbit/s, 40 ms RTT, 1 % loss each way, fq_codel

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 18.3 [17.6, 19.0] | n/a | 20.6 [19.9, 21.3] | n/a | 40.3 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 18.3 [17.7, 18.8] | n/a | 19.8 [19.5, 20.1] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 18.4 [17.9, 19.1] | n/a | 19.6 [19.2, 20.3] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 18.6 [17.7, 19.1] | n/a | 21.1 [19.9, 22.2] | n/a | 40.8 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 18.2 [17.4, 19.1] | n/a | 20.2 [19.7, 20.6] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 18.5 [18.1, 18.8] | n/a | 20.4 [19.9, 20.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 12.8 [12.4, 13.2] | n/a | 12.9 [12.6, 13.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 16.6 [15.8, 17.3] | n/a | 9.4 [9.0, 10.1] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 11.1 [10.7, 11.5] | n/a | 11.8 [10.8, 12.4] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 21.3 [20.3, 22.1] | n/a | 9.6 [8.9, 10.1] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 16.8 [16.1, 17.0] | n/a | 9.6 [9.0, 10.0] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 21.0 [20.1, 21.8] | n/a | 9.3 [9.0, 9.5] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 16.5 [16.2, 17.4] | n/a | 9.6 [9.2, 10.1] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 20.9 [20.1, 21.8] | n/a | 9.6 [9.2, 10.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 19.1 [18.7, 20.0] | n/a | 21.2 [20.1, 22.4] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 19.6 [19.2, 20.3] | n/a | 21.5 [20.5, 22.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 40 ms RTT, 0.1 % loss each way, fq_codel

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 86.3 [82.2, 90.2] | n/a | 95.9 [91.3, 104.8] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 87.1 [81.4, 95.4] | n/a | 86.4 [80.7, 90.8] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal, HTTP/2 | 30/30 | payload | 13.9 [11.9, 16.6] | n/a | 13.4 [11.4, 15.3] | n/a | 40.2 (40.1) | 40.2 (n/a) | 40.2 (n/a) |
| Graphite Meter Terminal, HTTP/3 | 30/30 | payload | 120.5 [91.0, 148.7] | n/a | 152.6 [88.9, 225.4] | n/a | 40.2 (40.1) | 40.1 (n/a) | 40.1 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 86.0 [82.4, 90.5] | n/a | 88.2 [82.6, 93.7] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 85.6 [82.1, 90.1] | n/a | 103.0 [100.1, 112.6] | n/a | 40.0 (40.1) | 41.0 (n/a) | 41.0 (n/a) |
| Graphite Meter Browser, HTTP/2, chrome | 30/30 | payload | 15.0 [12.5, 18.0] | n/a | 16.8 [13.3, 18.5] | n/a | 40.3 (40.1) | 40.5 (n/a) | 40.5 (n/a) |
| Graphite Meter Browser, HTTP/3, chrome | 30/30 | payload | 112.4 [81.8, 142.7] | n/a | 23.8 [21.4, 28.6] | n/a | 40.2 (40.1) | 40.3 (n/a) | 40.4 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 87.0 [81.2, 90.2] | n/a | 99.7 [93.3, 109.9] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 85.0 [79.2, 89.8] | n/a | 100.5 [91.3, 107.2] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, WebTransport, chrome | 30/30 | payload | 95.6 [70.1, 138.7] | n/a | 515.3 [508.6, 519.3] | n/a | 40.5 (40.1) | 40.3 (n/a) | 40.6 (n/a) |
| iperf3 (reference) | 30/30 | payload | 50.0 [47.7, 52.4] | n/a | 50.8 [48.4, 53.1] | n/a | n/a (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 99.1 [87.7, 122.5] | n/a | 37.0 [33.5, 39.7] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 52.6 [47.0, 60.9] | n/a | 47.3 [43.0, 53.1] | n/a | 40.2 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 148.5 [130.8, 169.3] | n/a | 38.4 [34.1, 42.3] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 99.0 [82.8, 113.8] | n/a | 56.9 [46.4, 73.0] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 123.0 [109.8, 154.3] | n/a | 37.1 [34.3, 42.2] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, HTTP/2, chrome | 30/30 | payload | 13.3 [11.0, 14.6] | n/a | 13.0 [11.1, 15.4] | n/a | 40.3 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 94.6 [87.6, 106.5] | n/a | 56.8 [44.2, 70.4] | n/a | 40.1 (40.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 146.0 [123.5, 166.5] | n/a | 39.0 [35.0, 40.8] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 78.4 [75.2, 82.3] | n/a | 93.3 [87.0, 98.4] | n/a | 40.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 77.4 [73.9, 81.9] | n/a | 89.5 [86.7, 94.4] | n/a | 41.0 (40.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, HTTP/2, chrome | 30/30 | payload | 11.4 [9.9, 12.8] | n/a | 13.5 [11.8, 14.6] | n/a | 40.5 (40.1) | n/a (n/a) | n/a (n/a) |

## 300/300 Mbit/s, 160 ms RTT, fq_codel

Link rate 300 / 300 Mbit/s; payload rate 286.9 / 286.9 Mbit/s. iperf3 does not fill this link, so it has no accuracy reference: compare the tools with each other and with iperf3 (4 TCP streams). Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 281.5 [268.8, 283.4] | n/a | 274.0 [266.0, 277.0] | n/a | 160.3 (160.1) | 160.4 (n/a) | 160.4 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 280.5 [278.0, 283.4] | n/a | 278.1 [218.9, 282.8] | n/a | 160.0 (160.1) | 160.0 (n/a) | 160.0 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 274.1 [270.7, 277.7] | n/a | 277.6 [263.9, 281.0] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 281.9 [275.4, 284.5] | n/a | 272.5 [268.1, 276.5] | n/a | 160.0 (160.1) | 163.0 (n/a) | 161.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 276.6 [267.1, 280.8] | n/a | 255.7 [252.1, 259.0] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 277.8 [268.9, 280.7] | n/a | 254.1 [252.0, 256.2] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 219.6 [200.2, 230.8] | n/a | 215.6 [202.3, 245.6] | n/a | n/a (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 270.0 [267.0, 273.0] | n/a | 238.5 [233.5, 245.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 217.6 [210.2, 221.6] | n/a | 122.6 [122.0, 123.1] | n/a | 160.2 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 271.5 [267.0, 275.8] | n/a | 224.0 [221.3, 230.0] | n/a | 162.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 269.0 [268.0, 274.0] | n/a | 230.5 [224.0, 235.0] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 274.0 [269.3, 278.8] | n/a | 228.0 [221.5, 232.0] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 269.0 [264.3, 272.8] | n/a | 235.0 [226.5, 240.8] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 273.0 [269.0, 277.0] | n/a | 225.5 [221.3, 233.3] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 269.1 [265.0, 272.8] | n/a | 274.9 [271.3, 277.5] | n/a | 160.0 (160.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 270.2 [267.3, 275.2] | n/a | 273.6 [271.9, 275.7] | n/a | 161.0 (160.1) | n/a (n/a) | n/a (n/a) |

## 100/100 Mbit/s, 20 ms RTT, fq_codel, one competing flow each way

Link rate 100 / 100 Mbit/s; payload rate 95.6 / 95.6 Mbit/s. One bulk TCP flow each way shares the link. A tool's share grows over its run as its flows take their part, and each tool averages a different window, so there is no single reference: compare the tools with each other and with iperf3 (4 TCP streams). Each run's median share, measured on the shaper, is in the raw data. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 80.3 [80.2, 80.3] | n/a | 80.7 [80.7, 81.0] | n/a | 20.3 (20.1) | 20.5 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 80.4 [80.3, 80.4] | n/a | 80.8 [80.8, 80.8] | n/a | 20.2 (20.1) | 20.3 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 80.3 [80.3, 80.3] | n/a | 80.8 [80.8, 80.9] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.7 [80.7, 80.8] | n/a | 20.0 (20.1) | 23.0 (n/a) | 21.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.7 [80.7, 81.2] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 80.2 [80.2, 80.3] | n/a | 80.7 [80.7, 81.1] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 74.9 [74.8, 75.0] | n/a | 75.2 [75.0, 75.4] | n/a | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.0 [70.6, 71.4] | n/a | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed CLI | 30/30 | payload | 69.4 [69.3, 69.4] | n/a | 68.8 [68.8, 69.3] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 80.1 [79.9, 80.3] | n/a | 70.2 [69.8, 70.5] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, chrome | 30/30 | payload | 77.8 [77.7, 77.8] | n/a | 71.9 [71.1, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Go backend, firefox | 30/30 | payload | 80.0 [79.9, 80.2] | n/a | 70.1 [69.8, 70.6] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, chrome | 30/30 | payload | 77.7 [77.7, 77.8] | n/a | 71.8 [71.2, 72.6] | n/a | 20.2 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed Rust backend, firefox | 30/30 | payload | 80.1 [80.0, 80.2] | n/a | 70.1 [69.9, 70.6] | n/a | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 80.1 [80.1, 80.2] | n/a | 80.8 [80.5, 81.3] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 80.3 [80.3, 80.4] | n/a | 80.7 [80.2, 81.0] | n/a | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## 1/1 Gbit/s, 20 ms RTT, fq_codel, behind nginx

Link rate 1000 / 1000 Mbit/s; payload rate 956.4 / 956.4 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. iperf3 bypasses nginx and measures the direct shaped path as a control. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 956.0 [954.0, 956.4] | -0.0 % | 956.1 [954.6, 956.5] | -0.0 % | 20.4 (20.1) | 21.9 (n/a) | 26.5 (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 948.4 [944.5, 952.3] | -0.8 % | 956.4 [955.5, 957.0] | +0.0 % | 20.0 (20.1) | 41.8 (n/a) | 28.8 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 954.8 [949.6, 955.6] | -0.2 % | 956.3 [953.6, 956.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 948.9 [945.1, 952.8] | -0.8 % | 956.3 [955.6, 956.8] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 956.4 [956.4, 956.5] | +0.0 % | 956.4 [956.2, 956.5] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, chrome | 30/30 | payload | 955.0 [953.3, 957.0] | -0.1 % | 917.0 [912.0, 921.0] | -4.1 % | 20.4 (20.1) | n/a (n/a) | n/a (n/a) |
| LibreSpeed, firefox | 30/30 | payload | 950.0 [936.0, 956.5] | -0.7 % | 897.5 [884.8, 904.3] | -6.2 % | 21.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, chrome | 30/30 | payload | 952.0 [950.1, 953.8] | -0.5 % | 923.5 [920.6, 927.3] | -3.4 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |
| OpenSpeedTest, firefox | 30/30 | payload | 952.5 [950.5, 954.2] | -0.4 % | 920.8 [914.6, 924.5] | -3.7 % | 20.0 (20.1) | n/a (n/a) | n/a (n/a) |

## Two servers, 200/200 Mbit/s path each, 20 ms RTT, fq_codel

Link rate 400 / 400 Mbit/s; payload rate 382.6 / 382.6 Mbit/s. Differences use the modeled TCP payload rate. QUIC rows retain their reported rates without a TCP percentage. Under fq_codel a latency probe skips the bulk queue, so loaded latency has no reference. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Reports | Download Mbit/s | vs TCP model | Upload Mbit/s | vs TCP model | Idle ms (base) | Loaded down ms (ref) | Loaded up ms (ref) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.3, 382.6] | -0.0 % | 20.2 (20.1) | 20.7 (n/a) | 20.5 (n/a) |
| Graphite Meter Terminal | 30/30 | payload | 382.6 [382.5, 382.6] | -0.0 % | 382.9 [382.8, 383.1] | +0.1 % | 20.2 (20.1) | 20.4 (n/a) | 20.2 (n/a) |
| Graphite Meter Terminal without loaded latency | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 383.0 [382.8, 383.1] | +0.1 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.4 [382.4, 382.5] | -0.0 % | 20.0 (20.1) | 23.0 (n/a) | 22.0 (n/a) |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.5 [382.4, 382.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | payload | 382.5 [382.5, 382.6] | -0.0 % | 382.5 [382.3, 382.6] | -0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |
| iperf3 (reference) | 30/30 | payload | 382.5 [382.5, 382.5] | -0.0 % | 382.6 [382.5, 382.6] | +0.0 % | n/a (20.1) | n/a (n/a) | n/a (n/a) |

## Unshaped, offloads on: as fast as the host allows

Unshaped single-test throughput on the runner’s virtual link. Rates show median [25th, 75th percentile].

| Tool | Runs ok | Download Mbit/s | Upload Mbit/s | Server CPU s/GB | Server peak MB | Client CPU s/GB |
| --- | --- | --- | --- | --- | --- | --- |
| Graphite Meter Browser, chrome | 30/30 | 26654.0 [16216.2, 29826.1] | 12278.7 [7146.6, 13168.7] | 0.06 | 13 | 0.82 |
| Graphite Meter Terminal | 30/30 | 84690.0 [49825.0, 85730.0] | 233250.0 [96857.5, 236800.0] | 0.05 | 16 | 0.06 |
| Graphite Meter Terminal, HTTP/2 | 30/30 | 17245.0 [16190.0, 20245.0] | 17345.0 [16900.0, 18397.5] | 0.41 | 8 | 0.37 |
| Graphite Meter Terminal, HTTP/3 | 30/30 | 8525.0 [7945.0, 9912.5] | 9770.0 [8032.5, 9917.5] | 0.81 | 7 | 0.83 |
| Graphite Meter Terminal without loaded latency | 30/30 | 84840.0 [49787.5, 86122.5] | 233100.0 [95765.0, 234825.0] | 0.05 | 15 | 0.06 |
| Graphite Meter Browser, firefox | 30/30 | 7621.8 [5423.1, 7901.7] | 15592.7 [7885.2, 16961.3] | 0.06 | 13 | 1.46 |
| Graphite Meter Browser without loaded latency, chrome | 30/30 | 28698.8 [16492.0, 30918.8] | 13465.0 [7887.4, 14437.8] | 0.06 | 12 | 0.71 |
| Graphite Meter Browser without loaded latency, firefox | 30/30 | 8079.1 [5625.7, 8229.2] | 15915.7 [8737.9, 17760.2] | 0.06 | 13 | 1.28 |
| iperf3 (reference) | 30/30 | 61663.2 [39756.3, 63214.1] | 92289.7 [62084.5, 96390.2] | 0.10 | 49 | 0.13 |
| LibreSpeed, chrome | 30/30 | 15168.5 [11441.3, 15976.3] | 10647.0 [5420.0, 10954.3] | 0.28 | 80 | 1.17 |
| LibreSpeed CLI | 30/30 | 48821.7 [40586.9, 49903.3] | 26343.4 [23409.2, 26697.5] | 0.20 | 71 | 0.25 |
| LibreSpeed, firefox | 30/30 | 2888.0 [2312.3, 3138.5] | 7440.0 [5468.3, 8118.3] | 0.27 | 84 | 2.71 |
| LibreSpeed Go backend, chrome | 30/30 | 15335.5 [11472.5, 15955.8] | 10695.5 [5359.0, 10995.5] | 0.30 | 49 | 1.13 |
| LibreSpeed Go backend, firefox | 30/30 | 3026.0 [2323.8, 3273.0] | 7351.0 [5409.5, 7865.3] | 0.26 | 52 | 2.68 |
| LibreSpeed Rust backend, chrome | 30/30 | 15088.0 [11453.5, 15614.3] | 10760.0 [5444.3, 11002.0] | 0.23 | 22 | 1.17 |
| LibreSpeed Rust backend, firefox | 30/30 | 2929.5 [2433.0, 3188.8] | 7448.5 [5560.5, 7859.0] | 0.20 | 26 | 2.67 |
| OpenSpeedTest, chrome | 30/30 | 14710.6 [10547.7, 15519.5] | 11175.1 [5587.7, 11566.4] | 0.15 | 25 | 1.10 |
| OpenSpeedTest, firefox | 30/30 | 5608.6 [3616.1, 5755.7] | 8560.0 [6236.2, 8880.2] | 0.17 | 21 | 2.22 |
