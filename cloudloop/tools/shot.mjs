import puppeteer from 'puppeteer-core';
import fs from 'node:fs';

const outDir = process.argv[2] || 'build/cloud_stills';
const variant = process.argv[3] || 'A';
const w = parseInt(process.argv[4] || '960', 10);
const h = parseInt(process.argv[5] || '540', 10);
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
page.on('console', (m) => console.log('[page]', m.text()));
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.goto(url, { waitUntil: 'load' });
try {
  await page.waitForFunction('window.ready === true', { timeout: 120000 });
} catch (e) {
  console.log('[page-content]', (await page.content()).slice(0, 4000));
  throw e;
}

for (const [i, t] of [0, 0.25, 0.5, 0.75, 1].entries()) {
  await page.evaluate((v) => window.renderAt(v), t);
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  await page.screenshot({ path: `${outDir}/${variant}_${i}.png` });
  const sig = await page.evaluate(() => {
    const c = document.querySelector('canvas');
    const d = c.getContext('webgl2').getParameter(0x0BA2); // viewport
    return [d.join(','), c.toDataURL('image/png').length].join('|');
  });
  console.log(`[shot] ${variant} t=${t} sig=${sig} uniform=${JSON.stringify(await page.evaluate(() => window.debugUniform ? window.debugUniform() : null))}`);
}
await browser.close();
