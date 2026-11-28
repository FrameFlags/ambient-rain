import puppeteer from 'puppeteer-core';
import fs from 'node:fs';

const frames = parseInt(process.argv[2] || '300', 10);
const outDir = process.argv[3] || 'build/cloud_frames';
const variant = process.argv[4] || 'A';
const w = parseInt(process.argv[5] || '960', 10);
const h = parseInt(process.argv[6] || '540', 10);
fs.mkdirSync(outDir, { recursive: true });

const browser = await puppeteer.launch({
  executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome',
  headless: true,
  args: ['--no-sandbox', '--disable-dev-shm-usage', '--use-gl=angle',
         '--use-angle=swiftshader', '--enable-webgl', '--enable-unsafe-swiftshader', '--disable-gpu-sandbox'],
});
const page = await browser.newPage();
await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
const url = `file://${process.cwd()}/${process.env.PAGE || 'cloudloop/index.html'}?variant=${variant}&w=${w}&h=${h}`;
await page.goto(url, { waitUntil: 'load' });
await page.waitForFunction('window.ready === true', { timeout: 120000 });

const start = Date.now();
for (let i = 0; i < frames; i++) {
  const t = i / frames;
  await page.evaluate((v) => window.renderAt(v), t);
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  await page.screenshot({ path: `${outDir}/frame_${String(i).padStart(5, '0')}.png` });
  if (i % 30 === 0 || i === frames - 1) {
    const sec = ((Date.now() - start) / 1000).toFixed(1);
    console.log(`[record] ${variant} ${i + 1}/${frames} elapsed=${sec}s`);
  }
}
await browser.close();
