# Self-hosted speed test bench

Graphite Meter, LibreSpeed and OpenSpeedTest on the same machines, the same simulated lines and in the same browsers.

> The maintainer of this bench also develops [Graphite Meter](https://github.com/zR-JB/graphite-meter). Found something unfair? [Open an issue](https://github.com/zR-JB/selfhosted-speedtest-bench/issues).

<!-- report-start -->
**25.12.2026** · **5,490 tests** · 15 machines · Chrome 159 · Firefox 162 · [All tables](results/2026-12-25-ci-run-51698793002) · [Raw data](results/2026-12-25-ci-run-51698793002/measurements.json.gz) · [Workflow run](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51698793002)

A **clear lead** means at least 5 % better than every other tool, or 0.5 percentage points closer to iperf3: overall, on at least 13 of 15 machines and behind on no CPU model.

## Speed

What the line delivered from second 4 to 6 of every transfer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/speed-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/speed-light.svg" alt="Speed on fast lines. No limit, Chrome, Download, Gbit/s: Graphite Meter 19.9 (clear lead), LibreSpeed Go 12.1, LibreSpeed PHP 12.1, LibreSpeed Rust 12.3, OpenSpeedTest 10.6. No limit, Chrome, Upload, Gbit/s: Graphite Meter 8.5, LibreSpeed Go 7.7, LibreSpeed PHP 7.6, LibreSpeed Rust 7.7, OpenSpeedTest 8.2. No limit, Firefox, Download, Gbit/s: Graphite Meter 6.5 (clear lead), LibreSpeed Go 2.6, LibreSpeed PHP 2.6, LibreSpeed Rust 2.4, OpenSpeedTest 3.6. No limit, Firefox, Upload, Gbit/s: Graphite Meter 10.0 (clear lead), LibreSpeed Go 6.2, LibreSpeed PHP 6.2, LibreSpeed Rust 6.1, OpenSpeedTest 7.0. 10 Gbit/s line, Chrome, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.5, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.2. 10 Gbit/s line, Chrome, Upload, Gbit/s: Graphite Meter 7.9, LibreSpeed Go 7.8, LibreSpeed PHP 7.7, LibreSpeed Rust 7.7, OpenSpeedTest 8.0. 10 Gbit/s line, Firefox, Download, Gbit/s: Graphite Meter 6.3 (clear lead), LibreSpeed Go 2.5, LibreSpeed PHP 2.3, LibreSpeed Rust 2.4, OpenSpeedTest 3.6. 10 Gbit/s line, Firefox, Upload, Gbit/s: Graphite Meter 8.3 (clear lead), LibreSpeed Go 6.4, LibreSpeed PHP 6.3, LibreSpeed Rust 6.4, OpenSpeedTest 7.1" width="100%">
</picture>

## Packet loss

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/loss-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/loss-light.svg" alt="Speed with packet loss. 0.1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 67, LibreSpeed PHP 68, LibreSpeed Rust 69, OpenSpeedTest 82. 0.1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 76, LibreSpeed Go 51, LibreSpeed PHP 40, LibreSpeed Rust 45, OpenSpeedTest 83. 0.1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 76, LibreSpeed Go 83, LibreSpeed PHP 85, LibreSpeed Rust 85, OpenSpeedTest 86. 0.1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 75, LibreSpeed Go 38, LibreSpeed PHP 40, LibreSpeed Rust 40, OpenSpeedTest 83. 1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 16.9, LibreSpeed PHP 17.3, LibreSpeed Rust 16.3, OpenSpeedTest 20.0. 1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 20.1, LibreSpeed Go 9.9, LibreSpeed PHP 10.1, LibreSpeed Rust 10.0, OpenSpeedTest 20.3. 1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 20.6, LibreSpeed Go 20.0, LibreSpeed PHP 20.6, LibreSpeed Rust 20.8, OpenSpeedTest 20.3. 1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 20.2, LibreSpeed Go 9.9, LibreSpeed PHP 9.8, LibreSpeed Rust 9.8, OpenSpeedTest 19.7" width="100%">
</picture>

## Long distance and shared lines

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/distance-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/distance-light.svg" alt="Long distance and a shared line. 160 ms ping, Chrome, Download, Mbit/s: Graphite Meter 278, LibreSpeed Go 284, LibreSpeed PHP 280, LibreSpeed Rust 284, OpenSpeedTest 274. 160 ms ping, Chrome, Upload, Mbit/s: Graphite Meter 266, LibreSpeed Go 242, LibreSpeed PHP 237, LibreSpeed Rust 238, OpenSpeedTest 285. 160 ms ping, Firefox, Download, Mbit/s: Graphite Meter 279, LibreSpeed Go 285, LibreSpeed PHP 278, LibreSpeed Rust 284, OpenSpeedTest 276. 160 ms ping, Firefox, Upload, Mbit/s: Graphite Meter 272, LibreSpeed Go 232, LibreSpeed PHP 236, LibreSpeed Rust 238, OpenSpeedTest 282. Line shared with another transfer, Chrome, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 79, LibreSpeed PHP 79, LibreSpeed Rust 79, OpenSpeedTest 82. Line shared with another transfer, Chrome, Upload, Mbit/s: Graphite Meter 83, LibreSpeed Go 73, LibreSpeed PHP 72, LibreSpeed Rust 73, OpenSpeedTest 82. Line shared with another transfer, Firefox, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 81, LibreSpeed PHP 81, LibreSpeed Rust 81, OpenSpeedTest 82. Line shared with another transfer, Firefox, Upload, Mbit/s: Graphite Meter 84, LibreSpeed Go 72, LibreSpeed PHP 72, LibreSpeed Rust 73, OpenSpeedTest 82" width="100%">
</picture>

## Reported speed and latency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/agreement-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/agreement-light.svg" alt="Reported speed and latency. Reported speed on a 1 Gbit/s line, Chrome, Download: Graphite Meter 0.03, LibreSpeed Go 0.25, LibreSpeed PHP 0.29, LibreSpeed Rust 0.35, OpenSpeedTest 0.15. Reported speed on a 1 Gbit/s line, Chrome, Upload: Graphite Meter 0.07, LibreSpeed Go 0.78, LibreSpeed PHP 1.26, LibreSpeed Rust 0.78, OpenSpeedTest 0.43. Reported speed on a 1 Gbit/s line, Firefox, Download: Graphite Meter 0.02, LibreSpeed Go 2.08, LibreSpeed PHP 1.40, LibreSpeed Rust 1.97, OpenSpeedTest 0.17. Reported speed on a 1 Gbit/s line, Firefox, Upload: Graphite Meter 0.05 (clear lead), LibreSpeed Go 3.81, LibreSpeed PHP 3.50, LibreSpeed Rust 3.75, OpenSpeedTest 1.22. Upload with a long queue, Chrome: Graphite Meter 0.26, LibreSpeed Go 4.42, LibreSpeed PHP 0.93, LibreSpeed Rust 4.48, OpenSpeedTest 1.44. Upload with a long queue, Firefox: Graphite Meter 0.27 (clear lead), LibreSpeed Go 3.15, LibreSpeed PHP 3.12, LibreSpeed Rust 2.16, OpenSpeedTest 1.79. Idle latency, Chrome: Graphite Meter 0.0, LibreSpeed Go −0.1, LibreSpeed PHP +0.1, LibreSpeed Rust −0.1, OpenSpeedTest +0.1. Idle latency, Firefox: Graphite Meter −0.2, LibreSpeed Go +0.9, LibreSpeed PHP +1.3, LibreSpeed Rust +0.8, OpenSpeedTest −0.1" width="100%">
</picture>

## Server CPU and memory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/server-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/server-light.svg" alt="Server CPU and memory. Server CPU, HTTP/1.1, no encryption, Download, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 0.23, LibreSpeed PHP 0.27, LibreSpeed Rust 0.18, OpenSpeedTest 0.10. Server CPU, HTTP/1.1, no encryption, Upload, CPU s per GB: Graphite Meter 0.05 (clear lead), LibreSpeed Go 3.55, LibreSpeed PHP 3.73, LibreSpeed Rust 2.53, OpenSpeedTest 2.95. Server CPU, HTTP/2, TLS, Download, CPU s per GB: Graphite Meter 0.75 (clear lead), LibreSpeed Go 1.07, OpenSpeedTest 0.86. Server CPU, HTTP/2, TLS, Upload, CPU s per GB: Graphite Meter 3.33, LibreSpeed Go 4.37, OpenSpeedTest 4.29. Server CPU, HTTP/1.1 behind nginx, nginx included, Download, CPU s per GB: Graphite Meter 0.48 (clear lead), LibreSpeed PHP 2.10, OpenSpeedTest 1.55. Server CPU, HTTP/1.1 behind nginx, nginx included, Upload, CPU s per GB: Graphite Meter 3.78, LibreSpeed PHP 3.93, OpenSpeedTest 3.91. Server memory, direct, : Graphite Meter 16 (clear lead), LibreSpeed Go 48, LibreSpeed PHP 79, LibreSpeed Rust 22, OpenSpeedTest 29. Server memory behind nginx, : Graphite Meter 40 (clear lead), LibreSpeed PHP 623, OpenSpeedTest 218" width="100%">
</picture>

## Browser CPU

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/browser-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/browser-light.svg" alt="Browser CPU. 100 Mbit/s line, Chrome, Whole test, CPU s: Graphite Meter 7.8, LibreSpeed Go 7.0, LibreSpeed PHP 7.2, LibreSpeed Rust 7.4, OpenSpeedTest 14.2. 100 Mbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 46.8, LibreSpeed Go 35.7, LibreSpeed PHP 36.8, LibreSpeed Rust 37.9, OpenSpeedTest 41.3. 100 Mbit/s line, Firefox, Whole test, CPU s: Graphite Meter 12.3, LibreSpeed Go 8.6, LibreSpeed PHP 8.5, LibreSpeed Rust 8.6, OpenSpeedTest 20.3. 100 Mbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 74.2, LibreSpeed Go 45.2, LibreSpeed PHP 44.9, LibreSpeed Rust 45.3, OpenSpeedTest 59.0. 1 Gbit/s line, Chrome, Whole test, CPU s: Graphite Meter 14.7, LibreSpeed Go 14.2, LibreSpeed PHP 14.4, LibreSpeed Rust 14.5, OpenSpeedTest 29.7. 1 Gbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 9.2, LibreSpeed Go 7.6, LibreSpeed PHP 7.7, LibreSpeed Rust 7.9, OpenSpeedTest 8.8. 1 Gbit/s line, Firefox, Whole test, CPU s: Graphite Meter 18.8, LibreSpeed Go 16.5, LibreSpeed PHP 16.5, LibreSpeed Rust 16.4, OpenSpeedTest 36.2. 1 Gbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 11.8, LibreSpeed Go 9.4, LibreSpeed PHP 9.5, LibreSpeed Rust 9.4, OpenSpeedTest 10.9. No limit, Chrome, Whole test, CPU s: Graphite Meter 45.5, LibreSpeed Go 27.6, LibreSpeed PHP 27.8, LibreSpeed Rust 28.0, OpenSpeedTest 49.9. No limit, Chrome, Per GB transferred, CPU s: Graphite Meter 1.2 (clear lead), LibreSpeed Go 1.5, LibreSpeed PHP 1.5, LibreSpeed Rust 1.5, OpenSpeedTest 1.6. No limit, Firefox, Whole test, CPU s: Graphite Meter 44.9, LibreSpeed Go 31.5, LibreSpeed PHP 31.7, LibreSpeed Rust 31.2, OpenSpeedTest 53.4. No limit, Firefox, Per GB transferred, CPU s: Graphite Meter 2.0 (clear lead), LibreSpeed Go 3.6, LibreSpeed PHP 3.6, LibreSpeed Rust 3.6, OpenSpeedTest 3.1" width="100%">
</picture>

## HTTP versions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/http-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/http-light.svg" alt="HTTP versions. 10 Gbit/s line, HTTP/1.1, no encryption, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.5, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.2. 10 Gbit/s line, HTTP/1.1, no encryption, Upload, Gbit/s: Graphite Meter 7.9, LibreSpeed Go 7.8, LibreSpeed PHP 7.7, LibreSpeed Rust 7.7, OpenSpeedTest 8.0. 10 Gbit/s line, HTTP/2, TLS, Download, Gbit/s: Graphite Meter 6.0, LibreSpeed Go 5.4, OpenSpeedTest 5.7. 10 Gbit/s line, HTTP/2, TLS, Upload, Gbit/s: Graphite Meter 4.7, LibreSpeed Go 3.1, OpenSpeedTest 4.5. 10 Gbit/s line, HTTP/3, TLS, Download, Gbit/s: Graphite Meter 2.5. 10 Gbit/s line, HTTP/3, TLS, Upload, Gbit/s: Graphite Meter 2.3. 10 Gbit/s line, WebTransport, TLS, Download, Gbit/s: Graphite Meter 2.5. 10 Gbit/s line, WebTransport, TLS, Upload, Gbit/s: Graphite Meter 1.8. 0.1 % packet loss, HTTP/1.1, no encryption, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 67, LibreSpeed PHP 68, LibreSpeed Rust 69, OpenSpeedTest 82. 0.1 % packet loss, HTTP/1.1, no encryption, Upload, Mbit/s: Graphite Meter 76, LibreSpeed Go 51, LibreSpeed PHP 40, LibreSpeed Rust 45, OpenSpeedTest 83. 0.1 % packet loss, HTTP/2, TLS, Download, Mbit/s: Graphite Meter 14, LibreSpeed Go 13, OpenSpeedTest 13. 0.1 % packet loss, HTTP/2, TLS, Upload, Mbit/s: Graphite Meter 12, LibreSpeed Go 11, OpenSpeedTest 10. 0.1 % packet loss, HTTP/3, TLS, Download, Mbit/s: Graphite Meter 89. 0.1 % packet loss, HTTP/3, TLS, Upload, Mbit/s: Graphite Meter 24. 0.1 % packet loss, WebTransport, TLS, Download, Mbit/s: Graphite Meter 97. 0.1 % packet loss, WebTransport, TLS, Upload, Mbit/s: Graphite Meter 598" width="100%">
</picture>

## Terminal clients

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/terminal-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/terminal-light.svg" alt="Terminal clients. No limit, Download, Gbit/s: Graphite Meter 124 (clear lead), … over HTTP/2 16, … over HTTP/3 7, LibreSpeed CLI 30, iperf3 34. No limit, Upload, Gbit/s: Graphite Meter 202 (clear lead), … over HTTP/2 19, … over HTTP/3 8, LibreSpeed CLI 19, iperf3 65. 10 Gbit/s line, Download, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.3, … over HTTP/3 6.0, LibreSpeed CLI 9.6, iperf3 9.6. 10 Gbit/s line, Upload, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.5, … over HTTP/3 7.1, LibreSpeed CLI 8.4, iperf3 9.6. 0.1 % packet loss, Download, Mbit/s: Graphite Meter 78, … over HTTP/2 13, … over HTTP/3 109, LibreSpeed CLI 42, iperf3 52. 0.1 % packet loss, Upload, Mbit/s: Graphite Meter 76, … over HTTP/2 13, … over HTTP/3 134, LibreSpeed CLI 38, iperf3 51" width="100%">
</picture>

## All 21 runs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-25-ci-run-51698793002/history-dark.svg">
  <img src="results/2026-12-25-ci-run-51698793002/history-light.svg" alt="Every published run in Chrome." width="100%">
</picture>

## Tested versions

| Tool | Version | Connections down / up | Transfer length |
| --- | --- | --- | --- |
| Graphite Meter | 0.16.1 | 6 / 6 | up to 10 s |
| LibreSpeed Go | 1.1.6 | 5–6 / 3 | up to 15 s |
| LibreSpeed PHP | 6.3.3 | 5–6 / 3 | up to 15 s |
| LibreSpeed Rust | 1.4.0 | 5–6 / 3 | up to 15 s |
| OpenSpeedTest | 2.5.4 | 6 / 6 | 12 s |
| Graphite Meter Terminal | 0.16.1 | 6 / 6 | 10 s |
| LibreSpeed CLI | 1.0.15 | 3 / 3 | 15 s |
| iperf3 (reference) | 3.19.1 | 4 / 4 | 10 s |
<!-- report-end -->

## Limits

- The lines are simulated inside one machine. There is no network card, switch or Wi-Fi.
- Every tool keeps its own defaults, except that OpenSpeedTest runs with `?clean`, which adds no overhead factor. More connections usually get more through a line that loses packets.
- iperf3 runs on the same machine in the same pass, but not at the same moment.
- Server CPU is the CPU time of the server's container. Kernel time for network interrupts is not counted.
- The HTTP/2 rows change protocol and encryption together. HTTP/1.1 with TLS is not tested.
- GitHub assigns the machines. Speeds from 10 Gbit/s and all CPU numbers weigh five CPU models equally.

[How it works, all definitions](METHOD.md)

## Run it

Linux with cgroup v2, Podman and Node 22 or later.

```sh
node bench/run.js --scenarios accuracy-100 --reps 1
node bench/summarize.js results/local-*
```
