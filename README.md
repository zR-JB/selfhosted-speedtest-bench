# Self-hosted speed test bench

Graphite Meter, LibreSpeed and OpenSpeedTest on the same machines, the same simulated lines and in the same browsers.

> The maintainer of this bench also develops [Graphite Meter](https://github.com/zR-JB/graphite-meter). Found something unfair? [Open an issue](https://github.com/zR-JB/selfhosted-speedtest-bench/issues).

<!-- report-start -->
**24.12.2026** · **5,490 tests** · 15 machines · Chrome 159 · Firefox 162 · [All tables](results/2026-12-24-ci-run-51492258296) · [Raw data](results/2026-12-24-ci-run-51492258296/measurements.json.gz) · [Workflow run](https://github.com/zR-JB/selfhosted-speedtest-bench/actions/runs/51492258296)

A **clear lead** means at least 5 % better than every other tool, or 0.5 percentage points closer to iperf3: overall, on at least 13 of 15 machines and behind on no CPU model.

## Speed

What the line delivered from second 4 to 6 of every transfer.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/speed-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/speed-light.svg" alt="Speed on fast lines. No limit, Chrome, Download, Gbit/s: Graphite Meter 18.4 (clear lead), LibreSpeed Go 11.2, LibreSpeed PHP 11.2, LibreSpeed Rust 11.0, OpenSpeedTest 9.7. No limit, Chrome, Upload, Gbit/s: Graphite Meter 7.5, LibreSpeed Go 7.1, LibreSpeed PHP 7.1, LibreSpeed Rust 7.0, OpenSpeedTest 7.6. No limit, Firefox, Download, Gbit/s: Graphite Meter 5.9 (clear lead), LibreSpeed Go 2.1, LibreSpeed PHP 1.7, LibreSpeed Rust 2.2, OpenSpeedTest 3.3. No limit, Firefox, Upload, Gbit/s: Graphite Meter 9.1 (clear lead), LibreSpeed Go 5.7, LibreSpeed PHP 5.8, LibreSpeed Rust 5.7, OpenSpeedTest 6.6. 10 Gbit/s line, Chrome, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.4, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.0. 10 Gbit/s line, Chrome, Upload, Gbit/s: Graphite Meter 7.6, LibreSpeed Go 7.4, LibreSpeed PHP 7.3, LibreSpeed Rust 7.4, OpenSpeedTest 7.8. 10 Gbit/s line, Firefox, Download, Gbit/s: Graphite Meter 5.9 (clear lead), LibreSpeed Go 2.3, LibreSpeed PHP 2.3, LibreSpeed Rust 2.4, OpenSpeedTest 3.3. 10 Gbit/s line, Firefox, Upload, Gbit/s: Graphite Meter 8.1 (clear lead), LibreSpeed Go 6.1, LibreSpeed PHP 6.1, LibreSpeed Rust 6.1, OpenSpeedTest 6.9" width="100%">
</picture>

## Packet loss

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/loss-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/loss-light.svg" alt="Speed with packet loss. 0.1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 64, LibreSpeed PHP 65, LibreSpeed Rust 65, OpenSpeedTest 82. 0.1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 81, LibreSpeed Go 48, LibreSpeed PHP 37, LibreSpeed Rust 56, OpenSpeedTest 80. 0.1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 76, LibreSpeed Go 81, LibreSpeed PHP 82, LibreSpeed Rust 82, OpenSpeedTest 84. 0.1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 78, LibreSpeed Go 38, LibreSpeed PHP 41, LibreSpeed Rust 41, OpenSpeedTest 83. 1 % packet loss, Chrome, Download, Mbit/s: Graphite Meter 20.1, LibreSpeed Go 16.8, LibreSpeed PHP 16.4, LibreSpeed Rust 17.5, OpenSpeedTest 20.0. 1 % packet loss, Chrome, Upload, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 10.0, LibreSpeed PHP 10.0, LibreSpeed Rust 10.2, OpenSpeedTest 20.5. 1 % packet loss, Firefox, Download, Mbit/s: Graphite Meter 19.6, LibreSpeed Go 20.0, LibreSpeed PHP 20.4, LibreSpeed Rust 20.2, OpenSpeedTest 20.2. 1 % packet loss, Firefox, Upload, Mbit/s: Graphite Meter 20.4, LibreSpeed Go 10.0, LibreSpeed PHP 9.8, LibreSpeed Rust 10.2, OpenSpeedTest 20.1" width="100%">
</picture>

## Long distance and shared lines

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/distance-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/distance-light.svg" alt="Long distance and a shared line. 160 ms ping, Chrome, Download, Mbit/s: Graphite Meter 281, LibreSpeed Go 278, LibreSpeed PHP 281, LibreSpeed Rust 280, OpenSpeedTest 275. 160 ms ping, Chrome, Upload, Mbit/s: Graphite Meter 268, LibreSpeed Go 229, LibreSpeed PHP 237, LibreSpeed Rust 237, OpenSpeedTest 282. 160 ms ping, Firefox, Download, Mbit/s: Graphite Meter 285, LibreSpeed Go 276, LibreSpeed PHP 284, LibreSpeed Rust 288, OpenSpeedTest 267. 160 ms ping, Firefox, Upload, Mbit/s: Graphite Meter 270, LibreSpeed Go 245, LibreSpeed PHP 232, LibreSpeed Rust 229, OpenSpeedTest 281. Line shared with another transfer, Chrome, Download, Mbit/s: Graphite Meter 84, LibreSpeed Go 79, LibreSpeed PHP 79, LibreSpeed Rust 79, OpenSpeedTest 82. Line shared with another transfer, Chrome, Upload, Mbit/s: Graphite Meter 84, LibreSpeed Go 74, LibreSpeed PHP 73, LibreSpeed Rust 73, OpenSpeedTest 84. Line shared with another transfer, Firefox, Download, Mbit/s: Graphite Meter 82, LibreSpeed Go 81, LibreSpeed PHP 81, LibreSpeed Rust 81, OpenSpeedTest 82. Line shared with another transfer, Firefox, Upload, Mbit/s: Graphite Meter 83, LibreSpeed Go 74, LibreSpeed PHP 74, LibreSpeed Rust 73, OpenSpeedTest 84" width="100%">
</picture>

## Reported speed and latency

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/agreement-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/agreement-light.svg" alt="Reported speed and latency. Reported speed on a 1 Gbit/s line, Chrome, Download: Graphite Meter 0.02, LibreSpeed Go 0.26, LibreSpeed PHP 0.26, LibreSpeed Rust 0.25, OpenSpeedTest 0.12. Reported speed on a 1 Gbit/s line, Chrome, Upload: Graphite Meter 0.10, LibreSpeed Go 0.51, LibreSpeed PHP 1.20, LibreSpeed Rust 0.57, OpenSpeedTest 0.46. Reported speed on a 1 Gbit/s line, Firefox, Download: Graphite Meter 0.04, LibreSpeed Go 2.24, LibreSpeed PHP 1.98, LibreSpeed Rust 2.20, OpenSpeedTest 0.19. Reported speed on a 1 Gbit/s line, Firefox, Upload: Graphite Meter 0.10 (clear lead), LibreSpeed Go 3.92, LibreSpeed PHP 4.54, LibreSpeed Rust 4.33, OpenSpeedTest 1.39. Upload with a long queue, Chrome: Graphite Meter 0.12, LibreSpeed Go 4.70, LibreSpeed PHP 1.69, LibreSpeed Rust 5.11, OpenSpeedTest 1.71. Upload with a long queue, Firefox: Graphite Meter 0.18, LibreSpeed Go 3.27, LibreSpeed PHP 3.23, LibreSpeed Rust 1.82, OpenSpeedTest 2.22. Idle latency, Chrome: Graphite Meter 0.0, LibreSpeed Go −0.1, LibreSpeed PHP +0.1, LibreSpeed Rust −0.1, OpenSpeedTest −0.1. Idle latency, Firefox: Graphite Meter −0.2, LibreSpeed Go +0.8, LibreSpeed PHP +1.3, LibreSpeed Rust +1.1, OpenSpeedTest 0.0" width="100%">
</picture>

## Server CPU and memory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/server-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/server-light.svg" alt="Server CPU and memory. Server CPU, HTTP/1.1, no encryption, Download, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 0.25, LibreSpeed PHP 0.29, LibreSpeed Rust 0.20, OpenSpeedTest 0.11. Server CPU, HTTP/1.1, no encryption, Upload, CPU s per GB: Graphite Meter 0.06 (clear lead), LibreSpeed Go 3.55, LibreSpeed PHP 3.56, LibreSpeed Rust 2.57, OpenSpeedTest 2.90. Server CPU, HTTP/2, TLS, Download, CPU s per GB: Graphite Meter 0.81, LibreSpeed Go 1.15, OpenSpeedTest 0.90. Server CPU, HTTP/2, TLS, Upload, CPU s per GB: Graphite Meter 4.22, LibreSpeed Go 4.37, OpenSpeedTest 4.23. Server CPU, HTTP/1.1 behind nginx, nginx included, Download, CPU s per GB: Graphite Meter 0.51 (clear lead), LibreSpeed PHP 2.30, OpenSpeedTest 1.66. Server CPU, HTTP/1.1 behind nginx, nginx included, Upload, CPU s per GB: Graphite Meter 4.58, LibreSpeed PHP 3.99, OpenSpeedTest 3.94. Server memory, direct, : Graphite Meter 15 (clear lead), LibreSpeed Go 48, LibreSpeed PHP 78, LibreSpeed Rust 22, OpenSpeedTest 29. Server memory behind nginx, : Graphite Meter 40 (clear lead), LibreSpeed PHP 622, OpenSpeedTest 218" width="100%">
</picture>

## Browser CPU

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/browser-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/browser-light.svg" alt="Browser CPU. 100 Mbit/s line, Chrome, Whole test, CPU s: Graphite Meter 8.5, LibreSpeed Go 7.4, LibreSpeed PHP 7.6, LibreSpeed Rust 7.8, OpenSpeedTest 15.5. 100 Mbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 51.5, LibreSpeed Go 37.8, LibreSpeed PHP 38.8, LibreSpeed Rust 39.8, OpenSpeedTest 45.1. 100 Mbit/s line, Firefox, Whole test, CPU s: Graphite Meter 13.3, LibreSpeed Go 9.0, LibreSpeed PHP 9.1, LibreSpeed Rust 9.2, OpenSpeedTest 22.0. 100 Mbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 79.9, LibreSpeed Go 47.6, LibreSpeed PHP 47.8, LibreSpeed Rust 47.9, OpenSpeedTest 63.8. 1 Gbit/s line, Chrome, Whole test, CPU s: Graphite Meter 15.0, LibreSpeed Go 14.5, LibreSpeed PHP 14.6, LibreSpeed Rust 14.7, OpenSpeedTest 29.4. 1 Gbit/s line, Chrome, Per GB transferred, CPU s: Graphite Meter 9.4, LibreSpeed Go 7.8, LibreSpeed PHP 7.8, LibreSpeed Rust 8.1, OpenSpeedTest 8.7. 1 Gbit/s line, Firefox, Whole test, CPU s: Graphite Meter 19.1, LibreSpeed Go 16.6, LibreSpeed PHP 16.6, LibreSpeed Rust 16.6, OpenSpeedTest 37.0. 1 Gbit/s line, Firefox, Per GB transferred, CPU s: Graphite Meter 12.0, LibreSpeed Go 9.6, LibreSpeed PHP 9.7, LibreSpeed Rust 9.8, OpenSpeedTest 11.1. No limit, Chrome, Whole test, CPU s: Graphite Meter 46.2, LibreSpeed Go 27.8, LibreSpeed PHP 28.0, LibreSpeed Rust 28.2, OpenSpeedTest 50.3. No limit, Chrome, Per GB transferred, CPU s: Graphite Meter 1.3 (clear lead), LibreSpeed Go 1.6, LibreSpeed PHP 1.7, LibreSpeed Rust 1.7, OpenSpeedTest 1.7. No limit, Firefox, Whole test, CPU s: Graphite Meter 46.5, LibreSpeed Go 32.0, LibreSpeed PHP 32.0, LibreSpeed Rust 32.3, OpenSpeedTest 53.9. No limit, Firefox, Per GB transferred, CPU s: Graphite Meter 2.2 (clear lead), LibreSpeed Go 3.9, LibreSpeed PHP 3.9, LibreSpeed Rust 3.9, OpenSpeedTest 3.4" width="100%">
</picture>

## HTTP versions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/http-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/http-light.svg" alt="HTTP versions. 10 Gbit/s line, HTTP/1.1, no encryption, Download, Gbit/s: Graphite Meter 9.6, LibreSpeed Go 9.4, LibreSpeed PHP 9.4, LibreSpeed Rust 9.4, OpenSpeedTest 9.0. 10 Gbit/s line, HTTP/1.1, no encryption, Upload, Gbit/s: Graphite Meter 7.6, LibreSpeed Go 7.4, LibreSpeed PHP 7.3, LibreSpeed Rust 7.4, OpenSpeedTest 7.8. 10 Gbit/s line, HTTP/2, TLS, Download, Gbit/s: Graphite Meter 5.8, LibreSpeed Go 5.1, OpenSpeedTest 5.3. 10 Gbit/s line, HTTP/2, TLS, Upload, Gbit/s: Graphite Meter 4.3, LibreSpeed Go 3.1, OpenSpeedTest 4.3. 10 Gbit/s line, HTTP/3, TLS, Download, Gbit/s: Graphite Meter 2.3. 10 Gbit/s line, HTTP/3, TLS, Upload, Gbit/s: Graphite Meter 2.0. 10 Gbit/s line, WebTransport, TLS, Download, Gbit/s: Graphite Meter 2.4. 10 Gbit/s line, WebTransport, TLS, Upload, Gbit/s: Graphite Meter 1.6. 0.1 % packet loss, HTTP/1.1, no encryption, Download, Mbit/s: Graphite Meter 77, LibreSpeed Go 64, LibreSpeed PHP 65, LibreSpeed Rust 65, OpenSpeedTest 82. 0.1 % packet loss, HTTP/1.1, no encryption, Upload, Mbit/s: Graphite Meter 81, LibreSpeed Go 48, LibreSpeed PHP 37, LibreSpeed Rust 56, OpenSpeedTest 80. 0.1 % packet loss, HTTP/2, TLS, Download, Mbit/s: Graphite Meter 12, LibreSpeed Go 11, OpenSpeedTest 12. 0.1 % packet loss, HTTP/2, TLS, Upload, Mbit/s: Graphite Meter 13, LibreSpeed Go 12, OpenSpeedTest 13. 0.1 % packet loss, HTTP/3, TLS, Download, Mbit/s: Graphite Meter 79. 0.1 % packet loss, HTTP/3, TLS, Upload, Mbit/s: Graphite Meter 23. 0.1 % packet loss, WebTransport, TLS, Download, Mbit/s: Graphite Meter 83. 0.1 % packet loss, WebTransport, TLS, Upload, Mbit/s: Graphite Meter 597" width="100%">
</picture>

## Terminal clients

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/terminal-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/terminal-light.svg" alt="Terminal clients. No limit, Download, Gbit/s: Graphite Meter 114 (clear lead), … over HTTP/2 15, … over HTTP/3 6, LibreSpeed CLI 28, iperf3 32. No limit, Upload, Gbit/s: Graphite Meter 209 (clear lead), … over HTTP/2 14, … over HTTP/3 7, LibreSpeed CLI 18, iperf3 61. 10 Gbit/s line, Download, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.1, … over HTTP/3 5.9, LibreSpeed CLI 9.6, iperf3 9.6. 10 Gbit/s line, Upload, Gbit/s: Graphite Meter 9.6, … over HTTP/2 9.6, … over HTTP/3 7.1, LibreSpeed CLI 8.4, iperf3 9.6. 0.1 % packet loss, Download, Mbit/s: Graphite Meter 79, … over HTTP/2 13, … over HTTP/3 99, LibreSpeed CLI 40, iperf3 53. 0.1 % packet loss, Upload, Mbit/s: Graphite Meter 79, … over HTTP/2 12, … over HTTP/3 110, LibreSpeed CLI 39, iperf3 48" width="100%">
</picture>

## All 20 runs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="results/2026-12-24-ci-run-51492258296/history-dark.svg">
  <img src="results/2026-12-24-ci-run-51492258296/history-light.svg" alt="Every published run in Chrome." width="100%">
</picture>

## Tested versions

| Tool | Version | Connections down / up | Transfer length |
| --- | --- | --- | --- |
| Graphite Meter | 0.16.0 | 6 / 6 | up to 10 s |
| LibreSpeed Go | 1.1.6 | 5–6 / 3 | up to 15 s |
| LibreSpeed PHP | 6.3.3 | 5–6 / 3 | up to 15 s |
| LibreSpeed Rust | 1.4.0 | 5–6 / 3 | up to 15 s |
| OpenSpeedTest | 2.5.4 | 6 / 6 | 12 s |
| Graphite Meter Terminal | 0.16.0 | 6 / 6 | 10 s |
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
