// One host, three roles in their own network namespaces: client <-> shaper <-> server, joined by direct veth pairs.
// Podman's bridges are not used: they hand the shaper 64 KB GSO packets, which tbf drops and netem loses whole.
import { execFile } from "node:child_process";
import { chmodSync, mkdtempSync, rmSync } from "node:fs";
import { readFile } from "node:fs/promises";
import os from "node:os";
import { join } from "node:path";
import { promisify } from "node:util";

const exec = promisify(execFile);

// GitHub runners lack a systemd user session for rootless cgroups, so CI runs rootful (SB_ROOTFUL=1).
const ROOTFUL = process.env.SB_ROOTFUL === "1";
const PODMAN = ROOTFUL ? ["sudo", "podman"] : ["podman"];
const PRIVILEGED = ROOTFUL ? ["sudo"] : ["podman", "unshare"];

export const NET = {
  client: "10.71.1.10",
  server: "10.71.2.10",
  clientGateway: "10.71.1.1",
  serverGateway: "10.71.2.1",
  server2: "10.71.3.10",
  server2Gateway: "10.71.3.1",
};
export const TOOLS_IMAGE = "localhost/sb-tools:latest";
// One machine can host several independent instances: each has its own container names and its own CPU sets.
const PREFIX = process.env.SB_PREFIX ?? "sb";
export const C = Object.fromEntries(
  Object.entries({
    shaper: "shaper",
    client: "client",
    server: "server",
    server2: "server2",
    proxy: "proxy",
    competeServer: "compete-srv",
    competeClient: "compete-cl",
  }).map(([role, name]) => [role, `${PREFIX}-${name}`]),
);
const CPUS = process.env.SB_CPUSETS ? JSON.parse(process.env.SB_CPUSETS) : { shaper: "0", server: "1", client: "2-3" };
const COMPETITOR_PORT = 5202;

async function sh([cmd, ...args], { timeoutMs = 120_000 } = {}) {
  const { stdout } = await exec(cmd, args, { maxBuffer: 256 << 20, timeout: timeoutMs });
  return stdout.trim();
}

export const podman = (...args) => sh([...PODMAN, ...args], { timeoutMs: 600_000 });
const privileged = (script) => sh([...PRIVILEGED, "sh", "-ec", script]);
const pid = (name) => podman("inspect", "-f", "{{.State.Pid}}", name);

let cpusets = true;
// Setting a receive mask needs real root.
const steered = () => cpusets && ROOTFUL;
// Every bench container has a memory cap and is the kernel's first choice if the host runs short, so a runaway
// browser or server can only fail its own run, never take the desktop or other processes with it.
const MEMORY = { shaper: "1g", server: "4g", client: "8g" };
const cpuArgs = (role) => [
  ...(cpusets ? ["--cpuset-cpus", CPUS[role]] : []),
  "--memory",
  MEMORY[role],
  "--oom-score-adj",
  "500",
];

// Offloads off on both ends, so every hop carries real 1,500 byte frames.
const flat = (p, dev) => `nsenter -t ${p} -n ethtool -K ${dev} tso off gso off gro off`;

// "2-3,5" as the hexadecimal mask the kernel takes.
const cpuMask = (cpus) =>
  cpus
    .split(",")
    .flatMap((range) => {
      const [first, last = first] = range.split("-").map(Number);
      return Array.from({ length: last - first + 1 }, (_, i) => first + i);
    })
    .reduce((mask, cpu) => mask + 2 ** cpu, 0)
    .toString(16);

// Without steering, a veth hop runs on whichever core sent the packet, so the shaper's timers and forwarding settle
// on the server's core or the client's by chance and are charged to it. Each end receives on its own container's cores.
const steer = (p, dev, role) =>
  `nsenter -t ${p} -n unshare -m sh -ec 'mount -t sysfs sysfs /sys; echo ${cpuMask(CPUS[role])} >/sys/class/net/${dev}/queues/rx-0/rps_cpus'`;

async function link(shaperPid, peerPid, dev, address, gateway, role) {
  // A replaced server's namespace can outlive its container for a moment, and its link with it.
  await privileged(`
    nsenter -t ${shaperPid} -n ip link del ${dev} 2>/dev/null || true
    nsenter -t ${shaperPid} -n ip link add ${dev} type veth peer name eth0 netns ${peerPid}
    nsenter -t ${shaperPid} -n ip addr add ${gateway}/24 dev ${dev}
    nsenter -t ${shaperPid} -n ip link set ${dev} up
    nsenter -t ${peerPid} -n ip link set lo up
    nsenter -t ${peerPid} -n ip addr add ${address}/24 dev eth0
    nsenter -t ${peerPid} -n ip link set eth0 up
    nsenter -t ${peerPid} -n ip route add default via ${gateway}
    ${flat(shaperPid, dev)}
    ${flat(peerPid, "eth0")}
    ${steered() ? `${steer(shaperPid, dev, "shaper")}\n${steer(peerPid, "eth0", role)}` : ""}`);
}

async function start(name, role, image, args = [], command = []) {
  await remove([name], 0);
  await podman("run", "-d", "--rm", "--name", name, "--network", "none", ...cpuArgs(role), ...args, image, ...command);
}

export async function prepare(pins, root) {
  await podman("build", "-q", "-t", TOOLS_IMAGE, `${root}/images/tools`);
  // Locally built images (localhost/...) are used as they are; everything else is pulled by its pinned digest.
  const images = [
    ...new Set([pins.client, pins.proxy.image, ...Object.values(pins.tools).flatMap((tool) => tool.image ?? [])]),
  ].filter((image) => !image.startsWith("localhost/"));
  // Pull up to 3 images in parallel to cut cold-runner setup time without thrashing I/O.
  for (let i = 0; i < images.length; i += 3)
    await Promise.all(images.slice(i, i + 3).map((image) => podman("pull", "-q", image)));
  // Pinning needs one CPU each for shaper and server and two for the browser; smaller hosts run unpinned.
  cpusets =
    os.availableParallelism() >= 4 &&
    (await podman("run", "--rm", "--network", "none", "--cpuset-cpus", CPUS.shaper, TOOLS_IMAGE, "true").then(
      () => true,
      () => false,
    ));
  const [iperfVersion, tcVersion] = await Promise.all([
    podman("run", "--rm", "--network", "none", TOOLS_IMAGE, "iperf3", "--version"),
    podman("run", "--rm", "--network", "none", TOOLS_IMAGE, "tc", "-V").catch(() => ""),
  ]);
  const iperf3 = /^iperf (\S+)/m.exec(iperfVersion)?.[1] ?? null;
  const iproute2 = /iproute2-(\S+)/.exec(tcVersion)?.[1] ?? (tcVersion || null);
  return { cpusets: cpusets ? CPUS : null, steered: steered(), rootful: ROOTFUL, iperf3, ...(iproute2 ? { iproute2 } : {}) };
}

export async function up(pins, { browsers, driver, results }) {
  await start(C.shaper, "shaper", TOOLS_IMAGE, ["--cap-add", "NET_ADMIN", "--sysctl", "net.ipv4.ip_forward=1"], [
    "sleep",
    "infinity",
  ]);
  await start(
    C.client,
    "client",
    pins.client,
    [
      // An init that reaps: browser helpers orphaned at quit would otherwise stay as zombies and exhaust the pid limit.
      "--init",
      "--shm-size",
      "2g",
      "-e",
      "DISPLAY=:99",
      "-v",
      `${browsers}:/browsers:ro`,
      "-v",
      `${driver}:/driver:ro`,
      "-v",
      `${results}:/results`,
    ],
    ["sleep", "infinity"],
  );
  await link(await pid(C.shaper), await pid(C.client), "cl", NET.client, NET.clientGateway, "client");
  // Counts the competing flow where it crosses the shaper, so each run's own share of a shared link is known.
  await podman("exec", C.shaper, "sh", "-ec", `nft -f - <<'EOF'
table inet sb {
  counter compdown {}
  counter compup {}
  chain passing {
    type filter hook forward priority 0;
    tcp sport ${COMPETITOR_PORT} counter name "compdown"
    tcp dport ${COMPETITOR_PORT} counter name "compup"
  }
}
EOF`);
  await podman("exec", "-d", C.client, "Xvfb", ":99", "-screen", "0", "1280x900x24", "-nolisten", "tcp");
}

export async function down() {
  await remove([C.competeClient, C.competeServer, C.proxy, C.server, C.server2, C.client, C.shaper], 0);
}

// The server is replaced for every run, so no tool carries state or memory from an earlier one.
export async function serve(image, env = {}, command = [], args = []) {
  // Sidecars share the old server's namespace; they must go before the server can be replaced.
  await unserve();
  const vars = Object.entries(env).flatMap(([key, value]) => ["-e", `${key}=${value}`]);
  await start(C.server, "server", image, [...vars, ...args], command);
  await link(await pid(C.shaper), await pid(C.server), "sv", NET.server, NET.serverGateway, "server");
}

// A driver that died cannot take its browser down; kill whatever runs from the pinned browser directory.
export async function sweepClient() {
  await podman("exec", C.client, "sh", "-c", "pkill -9 -f '^/browsers/' || true");
  await new Promise((resolve) => setTimeout(resolve, 500));
}

// Removes containers one by one and waits until each is gone: older Podman returns before a --rm container's own
// cleanup ends, and fails a whole removal over one missing name.
async function remove(names, graceSeconds) {
  for (const name of names) await podman("rm", "-f", "-t", String(graceSeconds), name).catch(() => {});
  const until = Date.now() + 30_000;
  for (;;) {
    const left = (await podman("ps", "-a", "--format", "{{.Names}}")).split("\n").filter((n) => names.includes(n));
    if (!left.length) return;
    if (Date.now() > until) throw new Error(`containers did not go away: ${left.join(", ")}`);
    await new Promise((resolve) => setTimeout(resolve, 250));
  }
}

export const unserve = () => remove([C.competeClient, C.competeServer, C.proxy, C.server, C.server2], 2);

// The second server of a multi-server scenario, on its own link and subnet.
export async function serveSecond(image, env = {}, command = [], args = []) {
  const vars = Object.entries(env).flatMap(([key, value]) => ["-e", `${key}=${value}`]);
  await start(C.server2, "server", image, [...vars, ...args], command);
  await link(await pid(C.shaper), await pid(C.server2), "sv2", NET.server2, NET.server2Gateway, "server");
}

// The proxy shares the server's namespace and CPU set, like a proxy on the same host, and forwards over loopback.
export async function startProxy(image, port, configFile) {
  await podman("run", "-d", "--rm", "--name", C.proxy, "--network", `container:${C.server}`, ...cpuArgs("server"),
    "-v", `${configFile}:/etc/nginx/conf.d/default.conf:ro`, image);
  await waitForPort(port);
}

export async function waitForPort(port, host = NET.server, timeoutMs = 60_000) {
  const until = Date.now() + timeoutMs;
  for (;;) {
    const open = await clientTool("nc", "-z", "-w", "1", host, String(port)).then(
      () => true,
      () => false,
    );
    if (open) return;
    if (Date.now() > until) throw new Error(`server port ${port} did not open within ${timeoutMs} ms`);
    await new Promise((resolve) => setTimeout(resolve, 250));
  }
}

// One bulk TCP flow each way between sidecars in the client's and server's namespaces, on the shaper's CPU so the
// tool and browser CPUs stay untouched.
export async function startCompetitor() {
  await podman("run", "-d", "--rm", "--name", C.competeServer, "--network", `container:${C.server}`, ...cpuArgs("shaper"),
    TOOLS_IMAGE, "iperf3", "-s", "-p", String(COMPETITOR_PORT));
  await waitForPort(COMPETITOR_PORT);
  await podman("run", "-d", "--rm", "--name", C.competeClient, "--network", `container:${C.client}`, ...cpuArgs("shaper"),
    TOOLS_IMAGE, "iperf3", "-c", NET.server, "-p", String(COMPETITOR_PORT), "--bidir", "-t", "86400");
  // Long enough for both flows to leave slow start before the tool begins.
  await new Promise((resolve) => setTimeout(resolve, 3000));
}

export const stopCompetitor = () => remove([C.competeClient, C.competeServer], 0);

// What a finished run must not leave behind; anything listed here would distort or break the runs after it.
export async function residue() {
  const problems = [];
  const containers = (await podman("ps", "--format", "{{.Names}}")).split("\n").filter((n) => n.startsWith(`${PREFIX}-`));
  const extra = containers.filter((name) => ![C.shaper, C.client].includes(name));
  if (extra.length) problems.push(`containers left: ${extra.join(", ")}`);
  const processes = (await podman("exec", C.client, "ps", "-eo", "comm", "--no-headers"))
    .split("\n")
    .map((line) => line.trim())
    .filter((name) => name && !["podman-init", "catatonit", "sleep", "Xvfb", "ps"].includes(name));
  if (processes.length) problems.push(`client processes left: ${processes.join(", ")}`);
  const loops = Number(await podman("exec", C.shaper, "sh", "-c", "pgrep -f 'while \\[ ! -f /tmp/stop' | wc -l"));
  if (loops) problems.push(`${loops} queue sampler(s) still running`);
  return problems;
}

// Tools that run on the client side (iperf3, ping) share the client's namespace and CPU set.
export const clientTool = (...command) => clientRun([], command);

export const clientRun = (args, command) =>
  podman("run", "--rm", "--network", `container:${C.client}`, ...cpuArgs("client"), ...args, TOOLS_IMAGE, ...command);

// Runs a native client or iperf3 in the client namespace and records its container cgroup v2 CPU and peak memory.
export async function clientRunMeasured(args, command) {
  const statsDir = mkdtempSync(join(os.tmpdir(), "sb-cli-"));
  chmodSync(statsDir, 0o777);
  try {
    const wrapper = [
      "sh",
      "-c",
      'rc=0; "$@" || rc=$?; ' +
        "cat /sys/fs/cgroup/cpu.stat > /sb-stats/cpu.stat 2>/dev/null || true; " +
        "cat /sys/fs/cgroup/memory.peak > /sb-stats/memory.peak 2>/dev/null || true; " +
        'exit "$rc"',
      "sb-measure",
      ...command,
    ];
    let stdout = "";
    let failed = null;
    try {
      stdout = await clientRun(["-v", `${statsDir}:/sb-stats`, ...args], wrapper);
    } catch (error) {
      failed = error;
      stdout = error.stdout ?? "";
    }
    const stat = await readFile(`${statsDir}/cpu.stat`, "utf8").catch(() => null);
    const peak = await readFile(`${statsDir}/memory.peak`, "utf8").catch(() => null);
    const cpuUsec = stat ? Number(/usage_usec (\d+)/.exec(stat)?.[1] ?? NaN) : NaN;
    const memoryPeakBytes = peak ? Number(peak.trim()) : NaN;
    return {
      stdout,
      failed,
      clientCpuSeconds: Number.isFinite(cpuUsec) ? cpuUsec / 1e6 : null,
      clientMemoryPeakBytes: Number.isFinite(memoryPeakBytes) ? memoryPeakBytes : null,
    };
  } finally {
    rmSync(statsDir, { recursive: true, force: true });
  }
}

const queue = (s, rateMbit) => {
  const bytesPerMs = (rateMbit * 1e6) / 8 / 1000;
  const burst = Math.max(Math.round(bytesPerMs * 4), 16_000);
  if (s.queue === "fifo") return `tbf rate ${rateMbit}mbit burst ${burst} limit ${Math.round(bytesPerMs * s.queueMs)}`;
  // tbf's byte limit is 32-bit; under fq_codel it is unused, so one second's worth is capped below 2^31.
  return `tbf rate ${rateMbit}mbit burst ${burst} limit ${Math.min(Math.round(bytesPerMs * 1000), 2 ** 31 - 1)}`;
};

// Each direction is shaped on the shaper's egress toward the receiver: cl carries downloads, sv carries uploads.
// With two servers each has its own path: its downloads are shaped where they leave the server, its uploads on the
// shaper's link toward it, and the client link carries only the delay.
export async function shape(s) {
  const script = [];
  const two = s.servers === 2;
  const links = two
    ? [
        ["cl", null],
        ["sv", s.upMbit],
        ["sv2", s.upMbit],
      ]
    : [
        ["cl", s.downMbit],
        ["sv", s.upMbit],
      ];
  for (const [dev, rate] of links) {
    script.push(`tc qdisc del dev ${dev} root 2>/dev/null || true`);
    if (rate == null && !s.rttMs && !s.lossPct) continue;
    const loss = s.lossPct ? ` loss ${s.lossPct}%` : "";
    script.push(`tc qdisc add dev ${dev} root handle 1: netem delay ${s.rttMs / 2}ms${loss} limit 1000000`);
    if (rate == null) continue;
    script.push(`tc qdisc add dev ${dev} parent 1:1 handle 10: ${queue(s, rate)}`);
    if (s.queue === "fq_codel") script.push(`tc qdisc add dev ${dev} parent 10:1 handle 20: fq_codel`);
  }
  await podman("exec", C.shaper, "sh", "-ec", script.join("\n"));
  // Offloads stay off where shaping and loss must act on real frames; multi-gigabit and unshaped runs use them, as
  // real network cards do, so the shaper's per-packet cost does not become the limit.
  const state = s.offloads ? "on" : "off";
  const running = (await podman("ps", "--format", "{{.Names}}")).split("\n");
  const shaper = await pid(C.shaper);
  const ends = [[shaper, "cl"], [await pid(C.client), "eth0"]];
  if (running.includes(C.server)) ends.push([shaper, "sv"], [await pid(C.server), "eth0"]);
  if (running.includes(C.server2)) ends.push([shaper, "sv2"], [await pid(C.server2), "eth0"]);
  await privileged(ends.map(([p, dev]) => `nsenter -t ${p} -n ethtool -K ${dev} tso ${state} gso ${state} gro ${state}`).join("\n"));
  if (!two) return;
  for (const name of [C.server, C.server2]) {
    const p = await pid(name);
    await privileged(`
      nsenter -t ${p} -n tc qdisc replace dev eth0 root handle 10: ${queue(s, s.downMbit)}
      nsenter -t ${p} -n tc qdisc add dev eth0 parent 10:1 handle 20: fq_codel`);
  }
}

export async function linkBytes() {
  const links = JSON.parse(await podman("exec", C.shaper, "ip", "-s", "-j", "link", "show"));
  const bytes = (dev) => links.find((l) => l.ifname === dev)?.stats64;
  return {
    down: bytes("cl")?.tx.bytes ?? 0,
    up: (bytes("sv")?.tx.bytes ?? 0) + (bytes("sv2")?.tx.bytes ?? 0),
  };
}

// Samples the bottleneck queues every 100 ms on the shaper itself, so the reference adds no traffic to the path.
export async function startSampler() {
  await podman(
    "exec",
    "-d",
    C.shaper,
    "sh",
    "-c",
    'rm -f /tmp/samples /tmp/stop; while [ ! -f /tmp/stop ]; do printf "%s\\t%s\\t%s\\n" "$(cut -d" " -f1 /proc/uptime)" "$(tc -s -j qdisc show)" "$(nft -j list counters table inet sb)" >> /tmp/samples; usleep 100000; done',
  );
}

export async function stopSampler() {
  await podman("exec", C.shaper, "touch", "/tmp/stop");
  await new Promise((resolve) => setTimeout(resolve, 300));
  const text = await podman("exec", C.shaper, "cat", "/tmp/samples").catch(() => "");
  // A line cut short by the stop, or a tool call that printed nothing, is skipped rather than guessed at.
  return text.split("\n").flatMap((line) => {
    try {
      const [t, qdiscs, counters] = line.split("\t");
      const competitor = Object.fromEntries(
        JSON.parse(counters)
          .nftables.filter((entry) => entry.counter)
          .map(({ counter }) => [counter.name, counter]),
      );
      return [{ t: Number(t), qdiscs: JSON.parse(qdiscs), competitor }];
    } catch {
      return [];
    }
  });
}

export async function serverCgroup(name = C.server) {
  const path = await podman("inspect", "-f", "{{.State.CgroupPath}}", name);
  const read = (file) => readFile(`/sys/fs/cgroup${path}/${file}`, "utf8").catch(() => null);
  const stat = await read("cpu.stat");
  const peak = await read("memory.peak");
  return {
    cpuUsec: Number(/usage_usec (\d+)/.exec(stat ?? "")?.[1] ?? NaN),
    memoryPeakBytes: peak ? Number(peak) : NaN,
  };
}

// The server side's use between two snapshots of the same cgroups. One unreadable or restarted counter makes the total
// null, since a sum over the others would pass for a cheaper server.
export function serverUsage(before, after) {
  const sum = (values) => (values.every((value) => value >= 0) ? values.reduce((a, b) => a + b, 0) : null);
  const cpuUsec = sum(after.map((side, i) => side.cpuUsec - before[i].cpuUsec));
  return {
    serverCpuSeconds: cpuUsec == null ? null : cpuUsec / 1e6,
    serverMemoryPeakBytes: sum(after.map((side) => side.memoryPeakBytes)),
  };
}

// Adds up pairs of counters sample by sample. The total is null when any counter cannot be read or fell since it was last
// read, which the others' growth would hide.
export function counterTotal() {
  let last = [];
  return (pairs) => {
    const whole = pairs.every((pair, i) => pair.every((value, k) => value >= (last[i]?.[k] ?? 0)));
    last = pairs.map((pair, i) => (pair.every(Number.isFinite) ? pair : last[i]));
    return whole ? pairs.reduce(([a, b], [c, d]) => [a + c, b + d], [0, 0]) : [null, null];
  };
}

// Samples every 100 ms from the host: the CPU of the server-side cgroups, the bytes on the server namespaces' links, so
// a run's CPU can be split by phase, and the bytes the shaper delivered. An unreadable file gives null, never a guess.
export async function startServerSampler(cgroups, namespaces) {
  const inspect = (name, field) => podman("inspect", "-f", `{{.State.${field}}}`, name);
  const paths = await Promise.all(cgroups.map((name) => inspect(name, "CgroupPath")));
  const pids = await Promise.all(namespaces.map((name) => inspect(name, "Pid")));
  const cpu = async (path) => {
    const stat = (await readFile(`/sys/fs/cgroup${path}/cpu.stat`, "utf8").catch(() => "")).split("\n");
    const field = (key) => Number(stat.find((line) => line.startsWith(`${key} `))?.split(" ")[1] ?? NaN);
    return [field("user_usec"), field("system_usec")];
  };
  const link = async (p, ...names) => {
    const lines = (await readFile(`/proc/${p}/net/dev`, "utf8").catch(() => "")).split("\n").map((line) => line.trim());
    return names.map((name) => {
      const fields = lines.find((line) => line.startsWith(`${name}:`))?.split(":")[1].trim().split(/\s+/).map(Number);
      return fields ? [fields[0], fields[8]] : [NaN, NaN];
    });
  };
  const shaper = await inspect(C.shaper, "Pid");
  const uplinks = namespaces.length > 1 ? ["sv", "sv2"] : ["sv"];
  const [cpuTotal, linkTotal, clientTotal, serverTotal] = Array.from({ length: 4 }, counterTotal);
  const samples = [];
  const sample = async () => {
    const t = performance.now();
    const [cpus, links, [client, ...servers]] = await Promise.all([
      Promise.all(paths.map(cpu)),
      Promise.all(pids.map((p) => link(p, "eth0"))),
      link(shaper, "cl", ...uplinks),
    ]);
    samples.push([t, ...cpuTotal(cpus), ...linkTotal(links.flat()), clientTotal([client])[1], serverTotal(servers)[1]]);
  };
  let stopped = false;
  let timer;
  let pending;
  const next = () => {
    timer = setTimeout(() => {
      pending = sample().then(() => stopped || next());
    }, 100).unref();
  };
  await sample();
  next();
  return async () => {
    stopped = true;
    clearTimeout(timer);
    await pending;
    await sample();
    return samples;
  };
}

// A sustained direction is a phase: this many 100 ms intervals in a row where one direction carries DOMINANT times the
// other's bytes and at least 1 Mbit/s. Shorter bursts, such as page loads, join idle probing and bidirectional stages
// as "other".
const DOMINANT = 4;
const SUSTAINED = 5;
const MIN_BYTES_PER_MS = 1e6 / 8 / 1000;
// Steady-state phase window excludes the initial TCP slow-start ramp (first 1.5 s) when the phase runs >= 3 s,
// so early-stopping tools are not distorted against longer fixed-duration tools by Simpson's paradox.
const STEADY_SKIP_MS = 1500;
const STEADY_MIN_PHASE_MS = 3000;

// What the shaper delivered in each full second from the start of a transfer, pauses included. Blocks with less than a
// tenth of the largest one's bytes are page loads, not the transfer. A missing or falling reading leaves none, since the seconds
// around it are unknown.
function secondBytes(samples, blocks, column) {
  const largest = Math.max(...blocks.map((block) => block.bytes));
  const transfer = blocks.filter((block) => block.bytes >= largest / 10);
  if (!transfer.length || samples.some((sample, i) => sample[column] == null || sample[column] < samples[i - 1]?.[column])) return [];
  const delivered = (t) => {
    const next = Math.max(1, samples.findIndex((sample) => sample[0] >= t));
    const [before, after] = [samples[next - 1], samples[next]];
    return before[column] + ((after[column] - before[column]) * (t - before[0])) / (after[0] - before[0]);
  };
  const { start } = transfer[0];
  return Array.from({ length: Math.floor((transfer.at(-1).end - start) / 1000) }, (_, second) =>
    Math.round(delivered(start + 1000 * (second + 1)) - delivered(start + 1000 * second)));
}

/** CPU seconds and bytes of each phase; down is what the server side sent, up what it received. */
// A phase with an unreadable or restarted CPU counter has NaN CPU seconds, which JSON stores as null. Without every link
// reading the phases themselves are unknown, so there are none.
export function serverPhases(samples) {
  const intervals = [];
  if (samples.length < 2 || samples.some(([, , , rx, tx]) => rx == null || tx == null)) return null;
  for (let i = 1; i < samples.length; i++) {
    const [t0, user0, sys0, rx0, tx0] = samples[i - 1];
    const [t1, user1, sys1, rx1, tx1] = samples[i];
    if (t1 <= t0) continue;
    const [rx, tx, floor] = [rx1 - rx0, tx1 - tx0, MIN_BYTES_PER_MS * (t1 - t0)];
    const direction = tx > DOMINANT * rx && tx >= floor ? "down" : rx > DOMINANT * tx && rx >= floor ? "up" : "other";
    if (rx < 0 || tx < 0) return null;
    const counted = ![user0, sys0, user1, sys1].includes(null) && user1 >= user0 && sys1 >= sys0;
    intervals.push({ direction, cpu: counted ? (user1 - user0 + sys1 - sys0) / 1e6 : NaN, rx, tx, t0, t1, ms: t1 - t0 });
  }
  const phaseTotals = () => ({ cpuSeconds: 0, bytes: 0, directionBytes: 0, milliseconds: 0, steadyCpuSeconds: 0, steadyBytes: 0 });
  const split = { down: phaseTotals(), up: phaseTotals(), other: phaseTotals() };
  const blocks = { down: [], up: [], other: [] };
  for (let i = 0; i < intervals.length; ) {
    let j = i;
    while (j < intervals.length && intervals[j].direction === intervals[i].direction) j++;
    const phase = j - i >= SUSTAINED ? intervals[i].direction : "other";
    const totals = split[phase];
    let blockMs = 0;
    for (let k = i; k < j; k++) blockMs += intervals[k].ms;
    const collectSteady = phase !== "other" && blockMs >= STEADY_MIN_PHASE_MS;
    let elapsed = 0;
    const block = { start: intervals[i].t0, end: intervals[j - 1].t1, bytes: 0 };
    blocks[phase].push(block);
    for (; i < j; i++) {
      const { cpu, rx, tx, ms } = intervals[i];
      totals.cpuSeconds += cpu;
      totals.bytes += rx + tx;
      const directionBytes = phase === "down" ? tx : phase === "up" ? rx : 0;
      totals.directionBytes += directionBytes;
      block.bytes += directionBytes;
      totals.milliseconds += ms;
      if (collectSteady && elapsed >= STEADY_SKIP_MS) {
        totals.steadyCpuSeconds += cpu;
        totals.steadyBytes += rx + tx;
      }
      elapsed += ms;
    }
  }
  split.down.secondBytes = secondBytes(samples, blocks.down, 5);
  split.up.secondBytes = secondBytes(samples, blocks.up, 6);
  return split;
}

export const driver = (args) =>
  sh([...PODMAN, "exec", C.client, "node", "/driver/main.js", JSON.stringify(args)], { timeoutMs: 300_000 });
