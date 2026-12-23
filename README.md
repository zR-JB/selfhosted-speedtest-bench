# Self-hosted speed test bench

A comparison of app-reported results for open-source, self-hosted speed tests on controlled virtual network paths.
Each server uses an upstream release. Pinned browsers and native terminal clients share the same paths and runner
resources as separate iperf3 reference runs.

**Conflict of interest:** this repository is maintained by the author of [Graphite Meter](https://github.com/zR-JB/graphite-meter),
one of the tools compared. The harness and adapters are public. Each hosted report links to its run for raw
measurements and generated configs while GitHub retains the artifacts. Corrections are welcome as issues.

[Throughput](#1-high-speed-throughput-10-gbits--unshaped) · [Accuracy & latency](#2-accuracy-hard-links--latency) ·
[Resources](#3-server--client-resource-efficiency) · [Transports](#4-protocol--transport-scaling) ·
[Paths & idle latency](#5-additional-paths--idle-latency) · [Runner hardware](#6-runner-hardware--kernel-split) ·
[Historic trends](#historic-trends) · [Method](#how-it-works) · [Run it](#run-it)

## Latest GitHub runner results

**22.12.2026** · **5,490/5,490** retained runs completed across **15 runner jobs** (0 runs excluded by the busy-host rule). The 25 and 40 Gbit/s shaped scenarios are skipped on these 4-vCPU runners. They require 8+ CPUs. Each chart plots the median across VMs after reducing each VM’s retained passes to its own median; whiskers and bands show the middle 50% (IQR) across VMs.

[Full report and tested versions](results/2026-12-22-ci-run-51183683006) · [Benchmark source](https://github.com/zR-JB/selfhosted-speedtest-bench/tree/e9b6f38e62e5db2d45075c0d85625d82ae6a84f6) · [Workflow run and raw artifacts](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51183683006) · [Previous report](results/2026-12-20-ci-run-50665677577)

- **10 Gbit/s & hard links:** Chrome downloads reach **9.53–9.57 Gbit/s** (`9.56 Gbit/s` link), while uploads stop at **8.13–8.47 Gbit/s** (Chrome) and **6.41–8.96 Gbit/s** (Firefox) with wide VM-to-VM spread. On 1% packet loss (Chrome), Graphite Meter Browser · Chrome leads download (**20.0 Mbit/s**) and OpenSpeedTest · Chrome leads upload (**19.9 Mbit/s**); on 160 ms RTT Chrome upload, Graphite Meter Browser · Chrome leads at **274.8 Mbit/s**.
- **Unshaped native upload:** Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 3/3 on AWS-kernel VMs, 12/12 on Azure-kernel VMs.
- **Server CPU (1 Gbit/s):** Graphite Meter Browser · Chrome uses the lowest Chrome server CPU on both download (**0.067 s/GB**) and upload (**0.068 s/GB**); among native clients, Graphite Meter Terminal uses the lowest upload CPU (**0.054 s/GB** at 957 Mbit/s).
- **Peak server RAM (1 Gbit/s):** Graphite Meter Browser · Chrome uses the lowest direct Chrome peak (**15.2 MB** vs 22.4–78.6 MB for peers; behind nginx, **37.0 MB** (server + nginx peaks) vs 219–623 MB).

### 1. High-speed throughput (10 Gbit/s & Unshaped)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-throughput-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-throughput-light.png" alt="10 Gbit/s shaped and unshaped throughput with VM IQR whiskers across all default native, Chrome, and Firefox clients and iperf3." width="100%">
</picture>

10 Gbit/s shaped links use 2 ms RTT with offloads on (`9.56 Gbit/s` modeled TCP payload ceiling); unshaped runs remove rate limits on 4-vCPU runners (1 server / 2 client / 1 shaper).
[Shaped summary](results/2026-12-22-ci-run-51183683006/#shaped-throughput) · [10 Gbit/s spread](results/2026-12-22-ci-run-51183683006/#10-gbits-upload-spread) · [Unshaped tables](results/2026-12-22-ci-run-51183683006/#unshaped-throughput-and-client-cpu)

### 2. Accuracy, hard links & latency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-accuracy-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-accuracy-light.png" alt="1 Gbit/s upload agreement vs same-pass iperf3, 1% loss and 160 ms high-BDP throughput, 30 Mbit/s FIFO upload counter dot plot, and paired Graphite Meter loaded RTT vs FIFO queue estimate." width="100%">
</picture>

On the 30 Mbit/s FIFO path, OpenSpeedTest’s reported upload exceeded the matched iperf3 receiver rate in **25/30 Chrome** and **27/30 Firefox** passes. Matched FIFO passes ran a median of 2.5 minutes apart (maximum 6.2, n=60).
[1 Gbit/s agreement](results/2026-12-22-ci-run-51183683006/#matched-1-gbits-agreement) · [Upload counter checks](results/2026-12-22-ci-run-51183683006/#upload-counter-checks) · [Idle & FIFO latency](results/2026-12-22-ci-run-51183683006/#idle-latency-against-icmp)

### 3. Server & client resource efficiency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-resources-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-resources-light.png" alt="Split 1 Gbit/s server download and upload CPU, unshaped total server CPU per GB, deployment-faceted peak server memory with achieved rates, and grouped client-side CPU efficiency." width="100%">
</picture>

Server CPU is container CPU time per decimal GB of server-interface traffic during each phase (counting both directions), or total container CPU per shaper GB on unshaped. Peak memory is per-run container memory.peak in decimal MB. Client CPU divides browser process-tree CPU (browser rows) or container cgroup CPU (native rows) by shaper GB.

**Run durations & early stopping (1 Gbit/s medians, down / up):** Each tool runs with its own default duration. Graphite Meter Browser and LibreSpeed stop transfer stages early once throughput stabilizes, while OpenSpeedTest and the native CLI clients run their full fixed windows; early stopping lowers total server CPU and bytes moved per test, while `s/GB` normalizes CPU per gigabyte over each tool’s active transfer phase. Measured 1 Gbit/s phase durations in this run: Graphite Meter Browser **6.5 / 6.5 s** (Chrome) and **6.5 / 6.5 s** (Firefox), LibreSpeed (Chrome) **7.0 / 8.4 s**, OpenSpeedTest (Chrome) **14.8 / 12.4 s**, Graphite Meter Terminal **11.4 / 11.5 s**, LibreSpeed CLI **15.7 / 15.1 s**, and iperf3 **12.1 / 12.1 s**.
[Full resource tables](results/2026-12-22-ci-run-51183683006/#server-resources-at-1-gbits) · [All server CPU phases](results/2026-12-22-ci-run-51183683006/server-cpu.md) · [Without-loaded-latency delta](results/2026-12-22-ci-run-51183683006/#graphite-meter-without-loaded-latency)

### 4. Protocol & transport scaling

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-transports-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-transports-light.png" alt="HTTP/1.1 vs HTTP/2 vs HTTP/3 vs WebTransport throughput in Chrome (10 Gbit/s) and native terminal clients (separate 10 Gbit/s and unshaped scales)." width="100%">
</picture>

[1 Gbit/s transports](results/2026-12-22-ci-run-51183683006/#11-gbits-20-ms-rtt-fq_codel) · [10 Gbit/s transports](results/2026-12-22-ci-run-51183683006/#1010-gbits-2-ms-rtt-fq_codel-offloads-on) · [Reverse proxy](results/2026-12-22-ci-run-51183683006/#11-gbits-20-ms-rtt-fq_codel-behind-nginx)

### 5. Additional paths & idle latency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-paths-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-paths-light.png" alt="1 Gbit/s 0.1% loss, 100 Mbit/s competing traffic, 1 Gbit/s behind nginx, and paired idle latency vs ICMP across 20, 40, and 160 ms paths." width="100%">
</picture>

[0.1% loss](results/2026-12-22-ci-run-51183683006/#11-gbits-40-ms-rtt-01--loss-each-way-fq_codel) · [Competing traffic](results/2026-12-22-ci-run-51183683006/#100100-mbits-20-ms-rtt-fq_codel-one-competing-flow-each-way) · [Behind nginx](results/2026-12-22-ci-run-51183683006/#11-gbits-20-ms-rtt-fq_codel-behind-nginx) · [Idle latency vs ICMP](results/2026-12-22-ci-run-51183683006/#idle-latency-against-icmp)

### 6. Runner hardware & kernel split

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-22-ci-run-51183683006/chart-hardware-dark.png">
  <img src="results/2026-12-22-ci-run-51183683006/chart-hardware-light.png" alt="Per-VM unshaped native upload grouped by GitHub runner CPU and cloud kernel, alongside paired per-VM Graphite Meter Terminal minus iperf3 differences." width="100%">
</picture>

Graphite Meter Terminal had a higher upload rate than iperf3 on **15 of 15 VMs** after matching passes. The split was 3/3 on AWS-kernel VMs, 12/12 on Azure-kernel VMs. [Hardware breakdown](results/2026-12-22-ci-run-51183683006/#unshaped-native-upload-by-runner-hardware) · [All pooled pass tables](results/2026-12-22-ci-run-51183683006/#pooled-pass-tables)

<!-- historic-trends-start -->
## Historic trends

Automatically updated after every full 15-job GitHub runner campaign (**19 campaigns** from **18.10.2026** to **22.12.2026**). Each point is the campaign median of VM medians; vertical ticks show the middle 50% (IQR) of VMs; dotted vertical lines mark Graphite Meter release transitions. A dashed line marks where the testbed began to keep each hop's network work on its own cores: CPU before it includes emulator work for every tool and is not comparable with CPU after it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-trends-dark.png">
  <img src="results/history-trends-light.png" alt="Throughput, accuracy and server resource trends across all published GitHub runner campaigns." width="100%">
</picture>

### Paired relative trends (0% = same-VM reference)

GitHub runner CPUs and kernels shift between campaigns (for example Azure EPYC vs AWS Granite Rapids), which moves raw numbers up and down even for tools that never updated. To cancel runner shifts while preserving the real performance gaps between tools, each tool is expressed as a **% difference against the panel's reference on that exact same VM** (`0%` = peer median on Chrome throughput, `iperf3` on native upload and server RAM, `OpenSpeedTest` on 1 Gbit/s server CPU). Unchanging peers stay flat at their true relative offsets while genuine software changes step cleanly across releases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/history-relative-dark.png">
  <img src="results/history-relative-light.png" alt="Same-VM paired relative % difference vs panel reference across all published GitHub runner campaigns." width="100%">
</picture>
<!-- historic-trends-end -->

## What runs

| Tool | Server / client | Streams (down / up) | Duration | Rate & latency |
| --- | --- | --- | --- | --- |
| Graphite Meter Browser | `ghcr.io/zr-jb/graphite-meter`, defaults | 6 / 6 (H1) · 1 / 4 (H2) · 1 / 2 (H3) · 1 / 1 (WT) | Up to 10 s (early stop) | Payload rate · idle + loaded latency |
| LibreSpeed | `ghcr.io/librespeed/speedtest` (`latest`), classic page | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| LibreSpeed Go backend | Release binary + bundled `settings.toml`, embedded page | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| LibreSpeed Rust backend | `ghcr.io/librespeed/speedtest-rust`, defaults | 5 / 3 Chrome · 6 / 3 Firefox | Up to 15 s (early stop) | Payload rate (factor 1.00) · idle latency |
| OpenSpeedTest | `openspeedtest/latest` (nginx, HTTP/1.1), `?clean` | 6 / 6 | 12 s fixed | Payload rate (`?clean` = 1.00) · idle latency |
| Graphite Meter Terminal | Release binary (`--report`) against GM server | 6 / 6 (H1) · 1 / 4 (H2) · 1 / 1 (H3) | 10 s fixed | Payload rate · idle + loaded latency |
| LibreSpeed CLI | Release binary (`--json`) against LibreSpeed PHP | 3 / 3 | 15 s fixed | Payload rate · idle latency |
| iperf3 (reference) | Upstream `iperf3` TCP receiver | 4 / 4 | 10 s (+2 s omit) | Payload rate · no latency |

- **HTTP/1.1 connection pool:** On HTTP/1.1, Graphite Meter Browser uses all 6 browser connections per origin because its WebSocket probes (`/ws/ping`) and upload receiver feed (`/ws/progress`) sit outside the 6-connection HTTP/1.1 pool (Chromium's separate `kWebSocket` pool; detached via `TakeTransport` in Firefox), while Firefox loaded HTTP/1.1 `HEAD /probe` Resource Timing rides Firefox's urgent-start/excessive connection slot. Lane 6 starts deferred on upload and yields on demand if an HTTP checkpoint or recovery check needs a slot.
- **Pins & browser setup:** Exact versions, image digests, browser builds, and checksums are pinned in [`pins.json`](pins.json) and recorded in each run's manifest. Browsers run headed under Xvfb with a fresh profile per run.
- **Variants:** Without-loaded-latency profiles run Graphite Meter with `--stages download,upload` (idle & loaded probes disabled). TLS transport variants (Graphite Meter H2/H3/WebTransport, LibreSpeed Go H2, OpenSpeedTest H2) use one self-signed certificate per job in Chrome and forced ALPN in the terminal client; Firefox is omitted from QUIC/H2 TLS cells due to test-cert/worker limits.

[Graphite Meter browser defaults](https://github.com/zR-JB/graphite-meter/blob/v0.14.9/client/src/app/preferences.ts) ·
[Graphite Meter terminal flags](https://github.com/zR-JB/graphite-meter/blob/v0.14.9/docs/TERMINAL.md#flags) ·
[LibreSpeed web worker](https://github.com/librespeed/speedtest/blob/v6.3.2/speedtest_worker.js) ·
[LibreSpeed CLI flags](https://github.com/librespeed/speedtest-cli/blob/v1.0.15/main.go) ·
[OpenSpeedTest defaults](https://github.com/openspeedtest/Speed-Test/blob/f4263546f50694a154fdd27a03000390949068df/index.html)

## How it works

```
 client container            shaper container                server container
 (browser, CLI, iperf3) <-veth-> tc: netem + tbf <-veth-> (one tool, fresh each run)
   10.71.1.10        cl: shapes downloads | sv: shapes uploads      10.71.2.10
```

On the four-core runners the shaper, the server and the client each have their own cores, and every veth end receives on
its container's cores. Without that, the shaper's per-packet work settles on the server's or the client's core by chance
and is charged to that tool's CPU time.

- **Isolation & shaping:** Each role runs in its own Linux network namespace (`--network none`), joined by direct 1,500-byte MTU veth pairs with fixed per-role CPU sets and memory caps. The shaper splits RTT across both sides (`netem`), applies the rate (`tbf`), and queues with `fq_codel` or fixed-depth FIFO. Offloads are off up to 1 Gbit/s and under packet loss, and on for 10/25/40 Gbit/s and unshaped paths.
- **Pass ordering & host-noise filtering:** Every VM runs two passes across all scenarios (second pass reverses tool order) with a separate seed. A whole pass is discarded if pre- or post-pass CPU probes exceed 125% of that VM's median, hypervisor CPU steal exceeds 5%, or the clean-link `iperf3` control falls below 75% of the modeled ceiling.
- **Comparability & automation:** Tools keep their own durations and stream counts; adapters ([`bench/driver/adapters`](bench/driver/adapters)) press each UI's start button or parse native CLI reports, with `iperf3` serving as the receiver-side reference. Campaigns run monthly ([`bench.yml`](.github/workflows/bench.yml)) and on pin updates ([`watch.yml`](.github/workflows/watch.yml)), gated by [`smoke.yml`](.github/workflows/smoke.yml) and published automatically by [`publish-report.yml`](.github/workflows/publish-report.yml).

| Measure | Definition & reference |
| --- | --- |
| Throughput | Modeled TCP payload ceiling (`1,448 / 1,514` Ethernet frame with IPv4 + TCP timestamps) where `iperf3` reaches it; otherwise compared against same-pass `iperf3` and peer tools. |
| Idle & loaded latency | Idle baseline = minimum of 10 ICMP pings before each pass. On FIFO paths, loaded RTT reference = idle baseline + 100 ms-sampled median FIFO queue delay (`fq_codel` has no equivalent loaded reference). |
| Independent transfer rate | Passive server-interface byte counter during sustained intervals (includes protocol overhead; distinct timing window from the app). |
| Server CPU & RAM | Server container cgroup v2 CPU seconds per GB moved (split into download/upload/other phases at 100 ms intervals) and per-run `memory.peak` (behind-nginx sums both containers' peaks). |
| Client CPU | CPU seconds per shaper GB: browser process tree for browser runs, and container cgroup v2 CPU + peak memory for native terminal clients and `iperf3` (from November 2026 onward). |

Scenarios live in [`scenarios.json`](scenarios.json) (100 Mbit/s, 1/10/25/40 Gbit/s, 300/30 FIFO, 1% & 0.1% loss, 160 ms RTT, competing traffic, nginx reverse proxy, two-server catalogue, unshaped). Virtual links cannot capture real NIC, Wi-Fi, or switch behaviour. (Earlier single-pass receiver-counter smoke validation: [`results/2026-11-14-upload-counter-smoke.json`](results/2026-11-14-upload-counter-smoke.json).)

## Run it

Requires Linux with cgroup v2, Podman (`SB_ROOTFUL=1` for rootful), Node 22+, `nsenter`, `ethtool`, `curl`, `unzip`, and `xz`. Use `SB_PREFIX`, `SB_CPUSETS`, and `SB_PIN_OVERRIDES` for isolated or custom-build runs.

```sh
node bench/run.js --scenarios accuracy-100 --reps 1
node bench/summarize.js results/local-*
node bench/phases.js results/local-*
```
