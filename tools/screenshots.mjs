#!/usr/bin/env node
// Takes full-page screenshots of every page of the site at desktop and phone widths.
//
//   npm run screenshots              # pages served from this folder (what you are about to publish)
//   npm run screenshots -- --live    # the live site, https://ariop.co.uk
//   npm run screenshots -- --base https://example.com --pages /,/about/
//
// Pictures are saved in screenshots/<local|live>/<page>-<width>.png (the folder is ignored by git).
// It only reads pages: it never clicks, types or sends anything.

import { createServer } from 'node:http';
import { readFile, mkdir, stat } from 'node:fs/promises';
import { extname, join, normalize, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const LIVE = 'https://ariop.co.uk';
const PAGES = ['/', '/about/', '/data-ai/', '/labs/', '/digital/', '/studios/', '/store/', '/contact/', '/privacy/', '/404.html'];
const SIZES = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'phone', width: 390, height: 844 },
];
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.mp4': 'video/mp4', '.jpg': 'image/jpeg', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain',
};

const args = process.argv.slice(2);
const flag = (name) => args.includes(name);
const option = (name) => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : undefined; };

// Serves this folder the way GitHub Pages does (folder/ -> folder/index.html).
function serveFolder() {
  const server = createServer(async (req, res) => {
    try {
      let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      if (path.endsWith('/')) path += 'index.html';
      const file = normalize(join(ROOT, path));
      if (!file.startsWith(ROOT) || /[\\/]\./.test(file.slice(ROOT.length))) throw new Error('outside');
      if ((await stat(file)).isDirectory()) { res.writeHead(301, { location: path + '/' }); return res.end(); }
      res.writeHead(200, { 'content-type': TYPES[extname(file)] || 'application/octet-stream' });
      res.end(await readFile(file));
    } catch {
      res.writeHead(404, { 'content-type': 'text/html; charset=utf-8' });
      res.end(await readFile(join(ROOT, '404.html')).catch(() => 'Not found'));
    }
  });
  return new Promise((ok) => server.listen(0, '127.0.0.1', () => ok(server)));
}

const live = flag('--live');
let base = option('--base') || (live ? LIVE : null);
const pages = option('--pages') ? option('--pages').split(',') : PAGES;
let server;
if (!base) { server = await serveFolder(); base = `http://127.0.0.1:${server.address().port}`; }
const outDir = join(ROOT, 'screenshots', base.startsWith('http://127.0.0.1') ? 'local' : 'live');
await mkdir(outDir, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
let failures = 0;
try {
  for (const size of SIZES) {
    const context = await browser.newContext({ viewport: { width: size.width, height: size.height }, deviceScaleFactor: 1 });
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', (e) => errors.push(e.message));
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    for (const path of pages) {
      const name = (path.replace(/^\/|\/$|\.html$/g, '') || 'home').replace(/\//g, '-');
      const file = join(outDir, `${name}-${size.width}.png`);
      errors.length = 0;
      try {
        const response = await page.goto(base + path, { waitUntil: 'networkidle', timeout: 30000 });
        await page.evaluate(() => document.fonts.ready);
        const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        await page.screenshot({ path: file, fullPage: true });
        const status = response ? response.status() : 'no response';
        const notes = [];
        if (status !== 200 && !path.startsWith('/404')) notes.push(`status ${status}`);
        if (overflow > 0) notes.push(`sideways scroll ${overflow}px`);
        if (errors.length) notes.push(`console errors: ${errors.join(' | ')}`);
        if (notes.length) failures++;
        console.log(`${notes.length ? 'CHECK' : 'ok   '} ${size.name.padEnd(7)} ${path.padEnd(12)} -> ${file.slice(ROOT.length + 1)}${notes.length ? '  (' + notes.join('; ') + ')' : ''}`);
      } catch (e) {
        failures++;
        console.log(`FAIL  ${size.name.padEnd(7)} ${path.padEnd(12)} ${e.message.split('\n')[0]}`);
      }
    }
    await context.close();
  }
} finally {
  await browser.close();
  server?.close();
}
console.log(failures ? `\n${failures} page view(s) need a look.` : '\nAll pages captured with no problems found.');
process.exitCode = failures ? 1 : 0;
