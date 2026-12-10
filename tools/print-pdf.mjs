// Print an HTML file to PDF with Google Chrome over the DevTools protocol.
// usage: node tools/print-pdf.mjs <input.html> <output.pdf> [footerLeftText]
// Set CHROME_BIN to point at a specific Chrome/Chromium binary.
import { spawn } from 'node:child_process';
import { writeFileSync, existsSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';

const [input, output, footerLeft = ''] = process.argv.slice(2);
if (!input || !output) { console.error('usage: node print.mjs <in.html> <out.pdf> [footerLeft]'); process.exit(2); }

const userDir = `/tmp/chrome-prof-${randomUUID()}`;
const candidates = [process.env.CHROME_BIN, 'google-chrome', 'chromium', 'chromium-browser', '/usr/bin/google-chrome'].filter(Boolean);
const bin = candidates.find((c) => { try { return c.includes('/') ? existsSync(c) : !!execSync(`command -v ${c}`).toString().trim(); } catch { return false; } });
if (!bin) { console.error('no chrome binary found; set CHROME_BIN'); process.exit(2); }
const chrome = spawn(bin, [
  '--headless=new', '--disable-gpu', '--no-sandbox', '--no-first-run',
  '--no-default-browser-check', '--disable-extensions', '--hide-scrollbars',
  '--force-color-profile=srgb', '--font-render-hinting=none',
  `--user-data-dir=${userDir}`, '--remote-debugging-port=0', 'about:blank',
], { stdio: ['ignore', 'pipe', 'pipe'] });

const endpoint = await new Promise((resolve, reject) => {
  let buf = '';
  const timer = setTimeout(() => reject(new Error('chrome devtools endpoint timeout')), 20000);
  chrome.stderr.on('data', (d) => {
    buf += d.toString();
    const m = buf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
    if (m) { clearTimeout(timer); resolve(m[1]); }
  });
  chrome.on('exit', (c) => { clearTimeout(timer); reject(new Error('chrome exited ' + c)); });
});

const base = endpoint.replace(/^ws:\/\//, 'http://').replace(/\/devtools\/browser\/.*$/, '');
const target = await (await fetch(`${base}/json/new?about:blank`, { method: 'PUT' })).json();

const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = () => rej(new Error('ws error')); });

let id = 0;
const pending = new Map();
const events = [];
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? reject(new Error(JSON.stringify(msg.error))) : resolve(msg.result);
  } else if (msg.method) events.push(msg.method);
};
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const mid = ++id; pending.set(mid, { resolve, reject });
  ws.send(JSON.stringify({ id: mid, method, params }));
});

const waitFor = async (method, ms = 20000) => {
  const start = Date.now();
  while (!events.includes(method)) {
    if (Date.now() - start > ms) throw new Error(`timeout waiting for ${method}`);
    await new Promise((r) => setTimeout(r, 100));
  }
};

const footer = `<div style="width:100%;padding:0 14mm;font-family:'DejaVu Sans',sans-serif;font-size:7.5pt;color:#6b7280;display:flex;justify-content:space-between;align-items:center;">
<span>${String(footerLeft).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}</span><span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`;

await send('Page.enable');
await send('Page.navigate', { url: 'file://' + input });
await waitFor('Page.loadEventFired');
await new Promise((r) => setTimeout(r, 600));
const { data } = await send('Page.printToPDF', {
  printBackground: true,
  preferCSSPageSize: true,
  displayHeaderFooter: true,
  headerTemplate: '<div></div>',
  footerTemplate: footer,
  marginTop: 16 / 25.4, marginBottom: 18 / 25.4, marginLeft: 14 / 25.4, marginRight: 14 / 25.4,
});
writeFileSync(output, Buffer.from(data, 'base64'));
console.log(`wrote ${output}`);
ws.close();
chrome.kill('SIGKILL');
process.exit(0);
