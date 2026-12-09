#!/usr/bin/env node
// Opens the built 3D lab (3d-lab/dist/) in Chromium at desktop and phone widths,
// saves screenshots to screenshots/3d-lab/, and FAILS if the page makes any request
// to another domain or logs an error. The privacy notice promises no third-party
// requests, so every 3D effect must pass this before it goes near the live site.
//
//   npm run 3d:check                 # build, then check
//   node tools/check-3d-lab.mjs --reduced-motion   # also check with reduced motion
//   CHROMIUM_PATH=/path/to/chrome npm run 3d:check  # use a Chromium other than Playwright's own
import { createServer } from 'node:http';
import { readFile, mkdir, stat } from 'node:fs/promises';
import { extname, join, normalize, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const DIST = join(ROOT, '3d-lab', 'dist');
const OUT = join(ROOT, 'screenshots', '3d-lab');
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.wasm': 'application/wasm',
  '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json', '.splinecode': 'application/octet-stream', '.hdr': 'application/octet-stream',
};

const server = createServer(async (req, res) => {
  try {
    let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (path.endsWith('/')) path += 'index.html';
    const file = normalize(join(DIST, path));
    if (!file.startsWith(DIST)) throw new Error('outside');
    await stat(file);
    res.writeHead(200, { 'content-type': TYPES[extname(file)] || 'application/octet-stream' });
    res.end(await readFile(file));
  } catch { res.writeHead(404); res.end('Not found'); }
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${server.address().port}/`;
await mkdir(OUT, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const problems = [];
const runs = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'phone', width: 390, height: 844 },
];
if (process.argv.includes('--reduced-motion')) runs.push({ name: 'desktop-reduced-motion', width: 1440, height: 900, reduced: true });

for (const run of runs) {
  const context = await browser.newContext({
    viewport: { width: run.width, height: run.height }, deviceScaleFactor: 1,
    reducedMotion: run.reduced ? 'reduce' : 'no-preference',
  });
  const page = await context.newPage();
  page.on('request', (r) => { if (!r.url().startsWith(base) && !r.url().startsWith('data:') && !r.url().startsWith('blob:')) problems.push(`[${run.name}] third-party request: ${r.url()}`); });
  page.on('pageerror', (e) => problems.push(`[${run.name}] page error: ${e.message}`));
  page.on('console', (m) => { if (m.type() === 'error') problems.push(`[${run.name}] console error: ${m.text()}`); });
  page.on('response', (r) => { if (r.status() >= 400) problems.push(`[${run.name}] ${r.status()} for ${r.url()}`); });
  await page.goto(base, { waitUntil: 'networkidle' });
  // Scroll through so lazy and scroll-triggered effects start, then return to the top.
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); } window.scrollTo(0, 0); });
  await page.waitForTimeout(2500);
  await page.screenshot({ path: join(OUT, `${run.name}.png`), fullPage: true });
  console.log(`saved screenshots/3d-lab/${run.name}.png`);
  await context.close();
}
await browser.close();
server.close();

if (problems.length) {
  console.error(`\n${problems.length} problem(s):\n` + [...new Set(problems)].join('\n'));
  process.exit(1);
}
console.log('\nNo third-party requests and no errors.');
