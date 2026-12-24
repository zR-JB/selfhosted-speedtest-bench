# Method

## Numbers in the report

| Number | Definition |
| --- | --- |
| Speed | Bytes the shaper delivered from second 4 to 6 of each transfer, packet headers included. The same seconds for every tool. A transfer that ends earlier or has a missing reading has no value. The first is common for LibreSpeed at 160 ms ping. |
| Typical value | The median of up to two passes on each machine, then the median over the machines. |
| Typical value where the CPU is the limit | Speeds on the 10 Gbit/s line and without a limit, and CPU per GB: the median for each of five common CPU models, then their geometric mean. A run without one of the models gets an estimate from how that model compares in the other runs. |
| Clear lead, bold | Better than every other tool by at least 5 % in the typical value and, on matched passes, on the same 13 of 15 machines (all but two), and not behind any of them on any CPU model. For the difference from iperf3 the margin is 0.5 percentage points, and all three checks use the difference without its sign. No lead is named unless the leader and every rival both have a value in at least nine tenths of the passes. Failed passes count as missing. iperf3 does not compete. |
| Difference from iperf3 | The speed a tool reports against the speed iperf3 reports on the same machine in the same pass. The number is the median over all tests of the difference without its sign, so readings above and below iperf3 do not cancel out. Dots and marks keep the sign. iperf3 runs before or after the tool, not at the same moment. |
| Idle latency | Reported latency minus the lowest of ten pings before the pass. |
| Latency under load | Reported latency minus that ping and the median queue delay, which the bench samples every 100 ms. Only possible on the line with the fixed queue. |
| Server CPU | CPU seconds of the server container during a transfer, per GB on its interface in both directions. Behind nginx it includes nginx, and has no value if either counter cannot be read. Kernel time for network interrupts is not counted. |
| Server memory | `memory.peak` of the container. Behind nginx it is the sum of both peaks. |
| Browser CPU | CPU seconds of all browser processes for the whole test, per GB on the line. |
| CPU for a whole test | Browser plus server CPU, added up within each test. Per GB is that sum divided by the GB the same test moved on the line. Then the median per machine and the plain median over the machines, without the weighting by CPU model that the charts use. In the detailed report. A test with any missing value is left out. |
| Own share | Speed of the tool's own traffic on a line it shares with one other TCP transfer. More is not better. |

On 22.12.2026 the simulated network moved to its own CPU cores ([#31](https://github.com/zR-JB/selfhosted-speedtest-bench/pull/31)). Speed and CPU values
before and after that day do not compare.

## Tools

Exact versions, image digests and browser builds are in [`pins.json`](pins.json). Every tool keeps its own defaults, except that OpenSpeedTest runs with `?clean`.

| Tool | Runs as | Connections down / up | Transfer length |
| --- | --- | --- | --- |
| Graphite Meter | Official image | 6 / 6 on HTTP/1.1, 1 / 4 on HTTP/2, 1 / 2 on HTTP/3, 1 / 1 on WebTransport | Up to 10 s, stops early when stable |
| LibreSpeed PHP | Official image, classic page | 5 / 3 in Chrome, 6 / 3 in Firefox | Up to 15 s, stops early |
| LibreSpeed Go | Release binary with its own `settings.toml` | 5 / 3 in Chrome, 6 / 3 in Firefox | Up to 15 s, stops early |
| LibreSpeed Rust | Official image | 5 / 3 in Chrome, 6 / 3 in Firefox | Up to 15 s, stops early |
| OpenSpeedTest | Official image, `?clean` so that it adds no overhead factor to the speed it reports | 6 / 6 | 12 s |
| Graphite Meter Terminal | Release binary against the Graphite Meter server | 6 / 6 on HTTP/1.1, 1 / 4 on HTTP/2, 1 / 1 on HTTP/3 | 10 s |
| LibreSpeed CLI | Release binary against LibreSpeed PHP | 3 / 3 | 15 s |
| iperf3 | Reference, one TCP receiver | 4 / 4 | 10 s after a 2 s start |

HTTP/2, HTTP/3 and WebTransport run with TLS and a self-signed certificate, in Chrome and the terminal client only.
HTTP/1.1 runs without TLS.

The client runs `iperf3 -c HOST -P 4 -t 10 -O 2 -J`, adding `-R` for downloads. The reference leaves `-Z` and `--skip-rx-copy` off.
On an unlimited line, the stream count, copy settings and virtual links inside one machine all affect the result.

## Behind nginx

The browser talks plain HTTP/1.1 to nginx, and nginx opens a new connection to the tool for each request. This is not an
HTTPS proxy. Each tool gets the nginx settings its own documentation asks for, so request buffering and body limits
differ between tools. Server CPU and memory include nginx.

## Test setup

```
 client container            shaper container                server container
 (browser, CLI, iperf3) <-veth-> tc: netem + tbf <-veth-> (one tool, fresh each run)
   10.71.1.10        cl: shapes downloads | sv: shapes uploads      10.71.2.10
```

- The shaper adds half the ping on each side, limits the rate and queues with `fq_codel`, or with a fixed queue on the 30 Mbit/s line. MTU is 1,500 bytes.
- Offloads are off up to 1 Gbit/s and with packet loss. They are on from 10 Gbit/s and without a limit.
- Client, shaper and server each have their own CPU cores on the four-core machines, including the cores that receive packets.
- Browsers run with a window under Xvfb and a fresh profile per test. Chrome's account sign-in is off in that profile, because its toolbar prompt would animate during a transfer.
- Every machine runs all lines twice, the second time with the tools in reverse order.
- A pass is dropped if a CPU probe takes over 125 % of that machine's median, if the host takes over 5 % of the CPU time, or if iperf3 stays below 75 % of what the line allows on the plain 100 Mbit/s, 1 Gbit/s and 10 Gbit/s lines, behind nginx and with the long queue.
- The [candidate workflow](.github/workflows/candidate.yml) measures unreleased Graphite Meter builds. Its numbers stay in that workflow run and never enter this report, which covers pinned releases only.
- The bench runs monthly and when a pinned version changes. A [smoke test](.github/workflows/smoke.yml) runs first, and the report is [published automatically](.github/workflows/publish-report.yml).

All lines are in [`scenarios.json`](scenarios.json), the code that starts and reads each tool is in [`bench/driver/adapters`](bench/driver/adapters).
