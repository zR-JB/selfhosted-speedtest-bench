// Tables each run's server-side CPU by phase (testbed.js serverPhases): node bench/phases.js results/a [results/b ...]
import { readFileSync } from "node:fs";
import { quantile, readResults } from "./results.js";

const dirs = process.argv.slice(2);
if (!dirs.length) throw new Error("usage: node bench/phases.js <results dir>...");

const scenarios = JSON.parse(readFileSync(process.env.SB_SCENARIOS ?? new URL("../scenarios.json", import.meta.url), "utf8"));
const spread = (values, digits) => {
  const v = values.filter(Number.isFinite);
  const f = (x) => x.toFixed(digits);
  return v.length ? `${f(quantile(v, 0.5))} [${f(quantile(v, 0.25))}, ${f(quantile(v, 0.75))}]` : "n/a";
};

const { manifests, runs } = readResults(dirs);
const pins = manifests[0].pins;
const entry = (tool) => pins.tools[tool] ?? pins.clients?.[tool];
const name = (run) => {
  const tool = entry(run.tool);
  if (process.env.SB_SCENARIOS && run.tool.startsWith("graphite-meter")) {
    return tool.name.replace(/^(Graphite Meter terminal client|Graphite Meter Terminal|Graphite Meter)/,
      run.browser ? "Graphite Meter Browser" : "Graphite Meter Terminal");
  }
  return tool.name;
};
const label = (run) =>
  `${run.tool === "iperf3" ? "iperf3 (reference)" : name(run)}${run.browser ? `, ${run.browser}` : ""}`;

console.log("## Server CPU by phase");
console.log();
console.log(
  "Each run's server-side CPU split by its 100 ms samples: half a second or more of one direction carrying four times the other's bytes, at 1 Mbit/s or more, is a download or an upload phase; idle probing, page loads and bidirectional stages are other. Steady s/GB excludes the first 1.5 s slow-start ramp on phases lasting at least 3 s. Competing-traffic runs are left out, since the competitor shares the server's link. Median [25th, 75th percentile].",
);
for (const scenario of scenarios) {
  const mine = runs.filter((run) => run.scenario === scenario.id && run.serverPhases && run.reported.outcome === "complete");
  if (!mine.length) continue;
  console.log();
  console.log(`### ${scenario.title}`);
  console.log();
  const interfaceRate = mine.some((run) => run.serverPhases.up.milliseconds !== undefined);
  const hasSteady = mine.some((run) => run.serverPhases.down.steadyBytes > 0 || run.serverPhases.up.steadyBytes > 0);
  const steadyHeaders = hasSteady ? " Download steady s/GB | Upload steady s/GB |" : "";
  const extraHeaders = interfaceRate ? " Download interface Mbit/s | Upload interface Mbit/s |" : "";
  console.log(`| Tool | Runs | Download s/GB | Upload s/GB |${steadyHeaders} Other s | Other share |${extraHeaders}`);
  console.log(`| --- | --- | --- | --- |${hasSteady ? " --- | --- |" : ""} --- | --- |${interfaceRate ? " --- | --- |" : ""}`);
  for (const group of Map.groupBy(mine, (run) => `${run.tool}|${run.browser}`).values()) {
    const phases = group.map((run) => run.serverPhases);
    const cpu = (p, phase) => p[phase].cpuSeconds ?? NaN;
    const perGb = (phase) => phases.map((p) => (p[phase].bytes ? cpu(p, phase) / (p[phase].bytes / 1e9) : NaN));
    const steadyPerGb = (phase) => phases.map((p) => (p[phase].steadyBytes ? (p[phase].steadyCpuSeconds ?? NaN) / (p[phase].steadyBytes / 1e9) : NaN));
    const total = (p) => cpu(p, "down") + cpu(p, "up") + cpu(p, "other");
    const others = phases.map((p) => cpu(p, "other"));
    const shares = phases.map((p) => cpu(p, "other") / total(p));
    const rate = (phase) => spread(phases.map((p) => 0.008 * p[phase].directionBytes / p[phase].milliseconds), 1);
    const steady = hasSteady ? ` ${spread(steadyPerGb("down"), 3)} | ${spread(steadyPerGb("up"), 3)} |` : "";
    const extra = interfaceRate ? ` ${rate("down")} | ${rate("up")} |` : "";
    console.log(
      `| ${label(group[0])} | ${group.length} | ${spread(perGb("down"), 3)} | ${spread(perGb("up"), 3)} |${steady} ${spread(others, 3)} | ${spread(shares, 2)} |${extra}`,
    );
  }
}
