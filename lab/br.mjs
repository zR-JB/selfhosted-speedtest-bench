import { spawn } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
const kind = process.argv[2], env = process.env, sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const chrome = spawn("google-chrome", [`--user-data-dir=/tmp/gm-prof${process.pid}`, "--remote-debugging-port=9222", "--no-first-run", "--no-default-browser-check", "--no-sandbox", "--window-size=1280,900", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
await new Promise((r) => { let l = ""; chrome.stderr.on("data", (c) => /DevTools listening/.test((l += c)) && r()); });
const ws = new WebSocket((await (await fetch("http://127.0.0.1:9222/json/list")).json()).find((t) => t.type === "page").webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r)); await sleep(12000); // Chrome is still starting for a while, whoever is measured
let id = 0; const wait = new Map(); ws.onmessage = ({ data }) => { const m = JSON.parse(data); wait.get(m.id)?.(m.result); };
const send = (method, params) => new Promise((r) => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const js = async (e) => (await send("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true }))?.result?.value;
const until = async (e, ms = 40000) => { for (const t = Date.now(); Date.now() - t < ms; await sleep(100)) if (await js(e)) return true; throw new Error("timeout " + e); };
const threads = (p) => { let s = 0; try { for (const t of readdirSync(`/proc/${p}/task`)) s += Number(readFileSync(`/proc/${p}/task/${t}/schedstat`, "utf8").split(" ")[0]); } catch {} return s / 1e6; };
const net = (c, t) => { const m = {}; for (const p of readdirSync("/proc")) if (/^\d/.test(p)) { let a = ""; try { a = readFileSync(`/proc/${p}/cmdline`, "utf8"); } catch {} if (!/^[^\0 ]*(chrome|Xvfb)[\0 ]/.test(a)) continue; const k = /Xvfb/.test(a) ? "xvfb" : /network\.mojom/.test(a) ? "net" : (/type=([a-z-]+)/.exec(a)?.[1] ?? "browser"); try { for (const t of readdirSync(`/proc/${p}/task`)) { const n = k + ":" + readFileSync(`/proc/${p}/task/${t}/comm`, "utf8").trim().replace(/\d+$/, "").replace(/ /g, "_"); m[n] = (m[n] ?? 0) + Number(readFileSync(`/proc/${p}/task/${t}/schedstat`, "utf8").split(" ")[0]) / 1e6; } } catch {} } return m; };
const rx = () => Number(/va:\s*(\d+)/.exec(readFileSync(`/proc/${env.ANS}/net/dev`, "utf8"))[1]);
const srv = () => { if (env.SPID !== "0") { let p = env.SPID; return threads(p); } let s = 0; for (const p of readdirSync("/proc")) if (/^\d/.test(p)) try { if (/nginx: worker/.test(readFileSync(`/proc/${p}/cmdline`, "utf8"))) s += threads(p); } catch {} return s; };
const go = async (u) => { await send("Page.navigate", { url: u }); await sleep(700); };
if (kind === "ost") {
  await go("http://10.9.1.1:3000/"); await until(`(()=>{const s=document.getElementById("startButtonDesk");if(!s||getComputedStyle(document.getElementById("loading_app")).display!=="none")return false;s.dispatchEvent(new MouseEvent("click",{bubbles:true}));return true})()`);
  await until(`(t=>/upload/i.test(t)&&!/init/i.test(t))(document.getElementById("oDoLiveStatus")?.textContent??"")`);
} else {
  await go("http://10.9.1.1:7246/"); await js(`localStorage.setItem("graphite-meter:v1",${JSON.stringify(JSON.stringify({ config: { stages: { latency: false, download: false }, skipLoadedLatencyWhenStageOff: !!env.NOLAT } }))})`);
  await go("http://10.9.1.1:7246/"); if (env.LF) await js(`globalThis.LF=${env.LF}`);
  if (env.HIDE || env.CSS) await js(`(()=>{const s=new CSSStyleSheet();s.replaceSync(${JSON.stringify((env.CSS ?? env.HIDE + "{visibility:hidden!important}"))});document.adoptedStyleSheets=[...document.adoptedStyleSheets,s]})()`);
  await until(`(()=>{const b=[...document.querySelectorAll("button")].find(b=>[b.textContent,b.getAttribute("aria-label")].some(l=>l?.trim().startsWith("Start")));if(!b||b.disabled)return false;b.click();return true})()`);
  await until(`document.querySelector("#console")?.dataset.phase==="upload"`);
}
await sleep(1300);
const c0 = net(), s0 = srv(), b0 = rx(), t0 = performance.now(); await sleep(3000);
const c1 = net(), s1 = srv(), b1 = rx(), dt = (performance.now() - t0) / 1e3, gb = (b1 - b0) / 1e9;
const fr = JSON.parse("[]"), g = fr.slice(1).map((t, i) => t - fr[i]).sort((a, b) => a - b), q = (p) => g[Math.floor(g.length * p)]?.toFixed(0);
const per = Object.fromEntries(Object.entries(c1).map(([k, v]) => [k, Math.round((v - (c0[k] ?? 0)) / gb)]).filter(([, v]) => v > 4));
const cs = Object.fromEntries(Object.entries(c1).map(([k, v]) => [k, Math.round((v - (c0[k] ?? 0)) / dt)]));
if (env.PERS) console.log(`${(env.NOTE || env.HIDE || "-").padEnd(34)} ${Math.round((gb * 8e3) / dt)} Mbit/s  chrome ${Object.values(cs).reduce((a, b) => a + b, 0)} ms/s  ` + JSON.stringify(cs), (await js(`document.querySelector("#console")?.dataset.phase`)));
else console.log(JSON.stringify({ mbit: Math.round((gb * 8e3) / dt), chrome: Object.values(per).reduce((a, b) => a + b, 0), srv: Math.round((s1 - s0) / gb), fps: Math.round(g.length / dt), p90: q(0.9), p99: q(0.99), per, phase: await js(`document.querySelector("#console")?.dataset.phase`) }));
chrome.kill("SIGKILL"); process.exit(0);
