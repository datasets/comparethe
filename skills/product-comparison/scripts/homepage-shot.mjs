// Homepage screenshots for a comparison's app sections and pages.
// node homepage-shot.mjs <out-folder> name=https://… [name=https://… …]     (macOS, Chrome, Node 22+)
// WAIT=20 waits longer for a slow animation. HIDE=".popup, .backdrop" takes those elements out of the picture.
// Opens each page in a throwaway Chrome, turns down optional cookies if asked, waits for it to draw, saves <name>.jpg at 1280x800.
import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync, mkdirSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
const [out, ...pairs] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const port = 9300 + Math.floor(Math.random() * 500);
const profile = mkdtempSync(join(tmpdir(), "shot-"));
const chrome = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, "--no-first-run", "--hide-scrollbars", "--lang=en-US", "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (let i = 0; i < 200; i++) { try { await fetch(`http://127.0.0.1:${port}/json/version`); break; } catch { await sleep(250); } }
async function shot(name, url) {
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => (ws.onopen = r));
  let id = 0; const waiting = {}; ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) waiting[d.id]?.(d.result); };
  const send = (method, params = {}) => new Promise(r => { waiting[++id] = r; ws.send(JSON.stringify({ id, method, params })); });
  await send("Emulation.setDeviceMetricsOverride", { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
  await send("Page.navigate", { url }); await sleep(Number(process.env.WAIT || 11) * 1000);
  await send("Runtime.evaluate", { expression: `[...document.querySelectorAll("button,a")].find(b => /^(reject all|reject|decline|decline all|only necessary|necessary only|deny)$/i.test(b.innerText.trim()))?.click()` });
  await sleep(2500);
  // A notice with no "reject" button: take it out of the picture, without accepting anything.
  await send("Runtime.evaluate", { expression: `[...document.querySelectorAll("body *")].filter(e => /cookie/i.test(e.innerText || "") && e.innerText.length < 900 && ["fixed", "sticky"].includes(getComputedStyle(e).position)).forEach(e => e.remove()); [...document.querySelectorAll("*")].filter(e => e.shadowRoot && /cookie/i.test(e.shadowRoot.textContent)).forEach(e => e.remove())` });
  if (process.env.HIDE) await send("Runtime.evaluate", { expression: `document.querySelectorAll(${JSON.stringify(process.env.HIDE)}).forEach(e => e.remove())` });
  await sleep(300);
  const { data } = await send("Page.captureScreenshot", { format: "jpeg", quality: 78 });
  writeFileSync(join(out, `${name}.jpg`), Buffer.from(data, "base64")); console.log("saved", name); ws.close();
}
await Promise.all(pairs.map(p => shot(p.slice(0, p.indexOf("=")), p.slice(p.indexOf("=") + 1)).catch(e => console.log("failed", p, e.message))));
const gone = new Promise(r => chrome.once("exit", r));
chrome.kill(); await gone;
rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
