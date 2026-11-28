import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import puppeteer from 'puppeteer-core';

const ROOT = process.cwd();
const PORT = 8778;
const W = Number(process.env.W || 1920);
const H = Number(process.env.H || 1080);
const FRAMES = Number(process.env.FRAMES || 1800);
const OUT = process.env.OUT || 'plane_frames';
fs.mkdirSync(OUT, { recursive: true });

const types = { '.html': 'text/html', '.glb': 'model/gltf-binary', '.js': 'text/javascript' };
const server = http.createServer((req, res) => {
  const url = new URL(req.url, `http://localhost:${PORT}`);
  const rel = url.pathname === '/' ? 'index.html' : url.pathname.slice(1);
  const candidates = [
    path.join(ROOT, 'plane', rel),
    path.join(ROOT, 'plane', 'public', rel),
    path.join(ROOT, rel),
  ];
  const file = candidates.find((p) => fs.existsSync(p) && fs.statSync(p).isFile());
  if (!file) { res.writeHead(404); res.end('not found'); return; }
  res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(PORT, '127.0.0.1', r));

const browser = await puppeteer.launch({
  headless: true,
  executablePath: process.env.CHROME || '/usr/bin/google-chrome',
  args: [
    '--no-sandbox', '--disable-dev-shm-usage',
    '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
    '--ignore-gpu-blocklist', '--disable-background-timer-throttling',
  ],
});
try {
  const page = await browser.newPage();
  await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => console.error('[pageerror]', e.message));
  page.on('console', (m) => console.log('[console]', m.type(), m.text()));
  page.on('requestfailed', (r) => console.error('[requestfailed]', r.url(), r.failure()?.errorText));
  page.on('response', (r) => { if (r.status() >= 400) console.error('[http]', r.status(), r.url()); });
  await page.goto(`http://127.0.0.1:${PORT}/?w=${W}&h=${H}`, { waitUntil: 'load' });
  await page.waitForFunction(() => window.__READY__ || window.__ERROR__, { timeout: 120000 });
  const err = await page.evaluate(() => window.__ERROR__ || null);
  if (err) throw new Error(err);
  for (let i = 0; i < FRAMES; i++) {
    const data = await page.evaluate((p) => window.renderFrame(p), i / (FRAMES - 1));
    if (!data) throw new Error(`empty frame ${i}`);
    fs.writeFileSync(path.join(OUT, `frame_${String(i).padStart(6, '0')}.png`),
      Buffer.from(data.split(',')[1], 'base64'));
    if (i % 300 === 0) console.log(`[plane] ${i}/${FRAMES}`);
  }
  console.log(`[plane] wrote ${FRAMES} frames to ${OUT}`);
} finally {
  await browser.close();
  server.close();
}
