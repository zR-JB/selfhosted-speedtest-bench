import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import { join } from "node:path";
import test from "node:test";
import { analyse } from "./reference.js";
import { quantile, readResults } from "./results.js";
import { counterTotal, serverPhases, serverUsage } from "./testbed.js";
import { ToolTimeoutError, until } from "./driver/wait.js";

test("quantile computes exact inclusive quartiles and handles empty input", () => {
  assert.equal(quantile([], 0.5), null);
  assert.equal(quantile([42], 0.5), 42);
  assert.equal(quantile([10, 20, 30, 40], 0.5), 25);
  assert.equal(quantile([10, 20, 30, 40], 0.25), 17.5);
  assert.equal(quantile([10, 20, 30, 40], 0.75), 32.5);
});

test("readResults filters pre-noise, post-noise, high CPU steal, and collapsed clean-link iperf3 blocks", () => {
  const tmp = mkdtempSync(join(os.tmpdir(), "sb-unit-"));
  try {
    mkdirSync(join(tmp, "runs"));
    const blocks = [
      // Healthy clean block
      { scenario: "accuracy-1000", rep: 1, noise: { hashMs: 100, stealTicks: 0 }, noiseAfter: { hashMs: 102, stealTicks: 10 }, startedAt: 1_000, endedAt: 31_000 },
      // Post-block CPU contention (> 1.25x median hashMs)
      { scenario: "accuracy-1000", rep: 2, noise: { hashMs: 100, stealTicks: 10 }, noiseAfter: { hashMs: 165, stealTicks: 20 }, startedAt: 32_000, endedAt: 62_000 },
      // High hypervisor steal (> 5% of 4 CPUs * 30s * 100 ticks = 600 ticks)
      { scenario: "accuracy-100", rep: 1, noise: { hashMs: 100, stealTicks: 20 }, noiseAfter: { hashMs: 101, stealTicks: 1_500 }, startedAt: 63_000, endedAt: 93_000 },
      // Clean shaped link where iperf3 control collapsed (< 75% ceiling)
      { scenario: "accuracy-100", rep: 2, noise: { hashMs: 100, stealTicks: 1_500 }, noiseAfter: { hashMs: 101, stealTicks: 1_505 }, startedAt: 94_000, endedAt: 124_000 },
      // Lossy link: low iperf3 rate is expected and must NOT be excluded
      { scenario: "loss-100", rep: 1, noise: { hashMs: 100, stealTicks: 1_505 }, noiseAfter: { hashMs: 100, stealTicks: 1_510 }, startedAt: 125_000, endedAt: 155_000 },
      // Legacy manifest block without noiseAfter/startedAt/endedAt: healthy
      { scenario: "proxy-1000", rep: 1, noise: { hashMs: 101, stealTicks: 1_510 } },
    ];
    writeFileSync(join(tmp, "manifest.json"), JSON.stringify({ host: { cpus: 4 }, blocks }));
    const write = (name, obj) => writeFileSync(join(tmp, "runs", `${name}.json`), JSON.stringify(obj));

    write("1", { scenario: "accuracy-1000", rep: 1, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 956, uploadMbit: 956 } });
    write("2", { scenario: "accuracy-1000", rep: 1, tool: "graphite-meter", reported: { outcome: "complete", downloadMbit: 956, uploadMbit: 955 } });
    write("3", { scenario: "accuracy-1000", rep: 2, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 956, uploadMbit: 956 } });
    write("4", { scenario: "accuracy-100", rep: 1, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 95.6, uploadMbit: 95.6 } });
    write("5", { scenario: "accuracy-100", rep: 2, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 42, uploadMbit: 95.6 } });
    write("6", { scenario: "accuracy-100", rep: 2, tool: "graphite-meter", reported: { outcome: "complete", downloadMbit: 45, uploadMbit: 95.6 } });
    write("7", { scenario: "loss-100", rep: 1, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 12.8, uploadMbit: 12.7 } });
    write("8", { scenario: "proxy-1000", rep: 1, tool: "iperf3", reported: { outcome: "complete", downloadMbit: 956, uploadMbit: 956 } });

    const { runs, noisy } = readResults([tmp]);
    assert.equal(noisy, 4);
    assert.equal(runs.length, 4);
    assert.deepEqual(
      runs.map((r) => `${r.scenario}:${r.rep}:${r.tool}`).sort(),
      [
        "accuracy-1000:1:graphite-meter",
        "accuracy-1000:1:iperf3",
        "loss-100:1:iperf3",
        "proxy-1000:1:iperf3",
      ],
    );
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
});

test("serverPhases separates sustained download, upload, and short bursts into other", () => {
  // Format: [t_ms, user_usec, sys_usec, rx_bytes, tx_bytes]
  const samples = [];
  let t = 0;
  let u = 0;
  let s = 0;
  let rx = 0;
  let tx = 0;
  samples.push([t, u, s, rx, tx]);
  // 2 intervals short burst (200 ms -> < 500 ms threshold -> "other"), followed by 1 idle interval
  for (let i = 0; i < 2; i++) {
    t += 100; u += 10_000; tx += 1_000_000;
    samples.push([t, u, s, rx, tx]);
  }
  t += 100;
  samples.push([t, u, s, rx, tx]);
  // 6 intervals sustained download (server tx dominant, 10 MB / 100ms)
  for (let i = 0; i < 6; i++) {
    t += 100; u += 20_000; s += 10_000; tx += 10_000_000; rx += 100_000;
    samples.push([t, u, s, rx, tx]);
  }
  // 6 intervals sustained upload (server rx dominant, 10 MB / 100ms)
  for (let i = 0; i < 6; i++) {
    t += 100; u += 50_000; s += 50_000; rx += 10_000_000; tx += 100_000;
    samples.push([t, u, s, rx, tx]);
  }
  const split = serverPhases(samples);
  assert.ok(Math.abs(split.other.cpuSeconds - 0.02) < 1e-6);
  assert.ok(Math.abs(split.down.cpuSeconds - 0.18) < 1e-6);
  assert.equal(split.down.directionBytes, 60_000_000);
  assert.equal(split.down.milliseconds, 600);
  assert.ok(Math.abs(split.up.cpuSeconds - 0.60) < 1e-6);
  assert.equal(split.up.directionBytes, 60_000_000);
  assert.equal(split.up.milliseconds, 600);
  assert.equal(split.down.steadyCpuSeconds, 0);
  assert.equal(split.down.steadyBytes, 0);
});

test("serverPhases separates steady-state CPU after the first 1.5 s ramp on phases >= 3 s", () => {
  const samples = [[0, 0, 0, 0, 0]];
  let t = 0, s = 0, rx = 0, tx = 0;
  // 15 intervals (1.5 s) heavy slow-start spike (20 ms sys / 100 ms), then 25 intervals (2.5 s) steady (1 ms sys / 100 ms)
  for (let i = 0; i < 40; i++) {
    t += 100;
    s += i < 15 ? 20_000 : 1_000;
    tx += 10_000_000;
    rx += 100_000;
    samples.push([t, 0, s, rx, tx]);
  }
  const split = serverPhases(samples);
  assert.ok(Math.abs(split.down.cpuSeconds - 0.325) < 1e-6);
  assert.ok(Math.abs(split.down.steadyCpuSeconds - 0.025) < 1e-6);
  assert.equal(split.down.steadyBytes, 25 * 10_100_000);
});

test("serverPhases records what the shaper delivered per second, from the transfer's start and through its pauses", () => {
  const samples = [[0, 0, 0, 0, 0, 0, 0]];
  const add = (intervals, tx, down) => {
    for (let i = 0; i < intervals; i++) {
      const last = samples.at(-1);
      samples.push([last[0] + 100, 0, 0, 0, last[4] + tx, last[5] + down, 0]);
    }
  };
  add(6, 100_000, 100_000); // page load
  add(10, 0, 0);
  add(12, 10_000_000, 9_000_000);
  add(4, 0, 0);
  add(9, 5_000_000, 5_000_000);
  const split = serverPhases(samples);
  assert.deepEqual(split.down.secondBytes, [90_000_000, 38_000_000]);
  assert.deepEqual(split.up.secondBytes, []);
});

test("reference.analyse computes FIFO queue delay and skips unshaped scenarios", () => {
  assert.equal(analyse([], { downMbit: null, upMbit: null }), null);
  // 30 Mbit/s upload => 3.75 MB/s; 750,000 bytes backlog = 200 ms queue delay
  const mkSample = (t, bytes, backlog) => ({
    t,
    qdiscs: [
      { dev: "cl", kind: "tbf", bytes: 0, backlog: 0 },
      { dev: "sv", kind: "tbf", bytes, backlog },
    ],
    competitor: {},
  });
  const res = analyse(
    [mkSample(0, 0, 0), mkSample(0.1, 375_000, 750_000), mkSample(0.2, 750_000, 750_000)],
    { downMbit: 300, upMbit: 30, queue: "fifo" },
  );
  assert.equal(res.kind, "fifo");
  assert.equal(res.up.loadedSamples, 2);
  assert.ok(Math.abs(res.up.medianQueueMs - 200) < 1e-6);
  assert.ok(Math.abs(res.up.medianOwnLinkMbit - 30) < 1e-6);
});

test("driver wait.until distinguishes ToolTimeoutError from harness errors", async () => {
  const fakePage = { evaluate: async () => false };
  const past = Date.now() - 1;
  await assert.rejects(() => until(fakePage, "false", past), (err) => !(err instanceof ToolTimeoutError));
  await assert.rejects(() => until(fakePage, "false", past, { toolTimeout: true }), ToolTimeoutError);
});

test("serverUsage has no total when a cgroup cannot be read or restarted", () => {
  const side = (cpuUsec, memoryPeakBytes) => ({ cpuUsec, memoryPeakBytes });
  const before = [side(1e6, 10), side(2e6, 20)];
  const usage = (...after) => serverUsage(before, after);
  assert.deepEqual(usage(side(3e6, 30), side(5e6, 40)), { serverCpuSeconds: 5, serverMemoryPeakBytes: 70 });
  assert.deepEqual(usage(side(3e6, 30), side(NaN, NaN)), { serverCpuSeconds: null, serverMemoryPeakBytes: null });
  assert.deepEqual(usage(side(9e6, 30), side(1e6, 40)), { serverCpuSeconds: null, serverMemoryPeakBytes: 70 });
  assert.deepEqual(serverUsage([side(1e6, 10), side(NaN, NaN)], [side(3e6, 30), side(5e6, 40)]), { serverCpuSeconds: null, serverMemoryPeakBytes: 70 });
});

test("serverPhases keeps the transfer but not the CPU of a phase with an unreadable or restarted counter", () => {
  const samples = (change) => {
    const all = [];
    for (let i = 0; i <= 40; i++) {
      const down = Math.min(i, 20) * 1e7;
      const up = Math.max(i - 20, 0) * 1e7;
      all.push([i * 100, i * 1e4, 0, up, down, down, up]);
    }
    change(all);
    return serverPhases(all);
  };
  const whole = samples(() => {});
  const unread = samples((all) => { all[3][1] = all[3][2] = null; });
  assert.ok(Number.isNaN(unread.down.cpuSeconds));
  assert.deepEqual(unread.down.secondBytes, whole.down.secondBytes);
  assert.equal(unread.down.bytes, whole.down.bytes);
  assert.deepEqual(unread.up, whole.up);
  assert.ok(Number.isNaN(samples((all) => { for (const sample of all.slice(30)) sample[1] -= 2.5e5; }).up.cpuSeconds));
  const fell = samples((all) => all.forEach((sample, i) => { sample[2] = i * 5e4; if (i > 1) sample[1] -= 6e4; }));
  assert.ok(Number.isNaN(fell.down.cpuSeconds) && fell.up.cpuSeconds > 0);
  for (const lost of [[0], [10], [40], Array.from({ length: 41 }, (_, i) => i)])
    assert.equal(samples((all) => { for (const i of lost) all[i][3] = all[i][4] = null; }), null);
});

test("counterTotal notices one counter that falls while the others grow", () => {
  const total = counterTotal();
  assert.deepEqual(total([[10, 10], [5, 5]]), [15, 15]);
  assert.deepEqual(total([[2, 20], [50, 50]]), [null, null]);
  assert.deepEqual(total([[3, 21], [51, 51]]), [54, 72]);
  assert.deepEqual(total([[NaN, NaN], [52, 52]]), [null, null]);
  assert.deepEqual(total([[1, 22], [53, 53]]), [null, null]);
  assert.deepEqual(total([[2, 23], [54, 54]]), [56, 77]);
});

test("reports leave out missing server readings instead of counting them as 0", () => {
  const tmp = mkdtempSync(join(os.tmpdir(), "sb-unit-"));
  try {
    mkdirSync(join(tmp, "runs"));
    const phase = { bytes: 1e9, cpuSeconds: null, directionBytes: 1e9, milliseconds: 1000, steadyBytes: 0, steadyCpuSeconds: 0, secondBytes: [] };
    writeFileSync(join(tmp, "manifest.json"), JSON.stringify({
      pins: { tools: { openspeedtest: { name: "OpenSpeedTest", version: "1", reports: { quantity: "payload" } } }, browsers: {} },
      host: { cpu: "test", cpus: 4, kernel: "test" }, blocks: [],
    }));
    writeFileSync(join(tmp, "runs", "a.json"), JSON.stringify({
      tool: "openspeedtest", browser: "chrome", scenario: "unshaped", rep: 1, linkBytes: { down: 1e9, up: 1e9 },
      reported: { outcome: "complete", downloadMbit: 1, uploadMbit: 1, browserCpuSeconds: 4 },
      serverCpuSeconds: null, serverMemoryPeakBytes: null, serverPhases: { down: phase, up: phase, other: phase },
    }));
    const data = join(tmp, "data.json");
    const print = (script) => execFileSync("node", [new URL(script, import.meta.url).pathname, tmp],
      { encoding: "utf8", env: { ...process.env, SB_REPORT_DATA: data } }).split("\n").find((line) => line.startsWith("| OpenSpeedTest"));
    assert.match(print("summarize.js"), /\| n\/a \| n\/a \| 2\.00 \|$/);
    assert.match(print("phases.js"), /\| 1 \| n\/a \| n\/a \| n\/a \| n\/a \|/);
    const [run] = JSON.parse(readFileSync(data, "utf8")).runs;
    assert.ok(!("serverCpuSeconds" in run) && !("serverMemoryPeakBytes" in run) && !("cpuSeconds" in run.serverPhases.down));
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
});

test("serverPhases gives no seconds for a direction whose shaper counter is missing or falls", () => {
  const phases = (change = () => {}) => {
    const [client, server] = [counterTotal(), counterTotal()];
    return serverPhases(Array.from({ length: 141 }, (_, i) => {
      const raw = { cpu: i * 1e4, down: Math.min(i, 70) * 1e7, up: Math.max(i - 70, 0) * 1e7 };
      const link = [raw.up, raw.down];
      change(raw, i);
      return [i * 100, raw.cpu, raw.cpu, ...link, client([[0, raw.down]])[1], server([[0, raw.up]])[1]];
    }));
  };
  const whole = phases();
  assert.deepEqual(whole.down.secondBytes.slice(4, 6), [1e8, 1e8]);
  const reset = phases((raw, i) => { if (i >= 45) raw.down -= 45e7; });
  assert.deepEqual(reset, { ...whole, down: { ...whole.down, secondBytes: [] } });
  assert.deepEqual(phases((raw, i) => { if (i >= 100) raw.up -= 30e7; }), { ...whole, up: { ...whole.up, secondBytes: [] } });
  assert.deepEqual(phases((raw, i) => { if (i === 50) raw.down = NaN; }).down.secondBytes, []);
  const unread = phases((raw, i) => { if (i === 50) raw.cpu = null; });
  assert.deepEqual([unread.down.secondBytes, unread.down.bytes], [whole.down.secondBytes, whole.down.bytes]);
});
