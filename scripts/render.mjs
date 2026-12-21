// Renders screenshots and the one-page A4 PDF from docs/index.html.
// Usage: node scripts/render.mjs [--shots]
import puppeteer from 'puppeteer';
import http from 'node:http';
import {readFile} from 'node:fs/promises';
import path from 'node:path';

const root = path.resolve('docs');
const types = {'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.woff2':'font/woff2','.pdf':'application/pdf'};
const server = http.createServer(async (req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html'));
  try { res.writeHead(200, {'content-type': types[path.extname(p)] || 'application/octet-stream'}); res.end(await readFile(p)); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const browser = await puppeteer.launch({args: ['--no-sandbox']});
const page = await browser.newPage();
const shots = process.argv.includes('--shots');
if (shots) {
  for (const [name, w, h, dark] of [['desktop', 1280, 900, false], ['desktop-dark', 1280, 900, true], ['mobile', 390, 844, false]]) {
    await page.setViewport({width: w, height: h, deviceScaleFactor: 1});
    await page.emulateMediaFeatures([{name: 'prefers-color-scheme', value: dark ? 'dark' : 'light'}]);
    await page.goto(url, {waitUntil: 'networkidle0'});
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({path: `/home/user/m3cv/shots/${name}.png`, fullPage: true});
  }
}
await page.emulateMediaFeatures([{name: 'prefers-color-scheme', value: 'light'}]);
await page.goto(url, {waitUntil: 'networkidle0'});
await page.evaluate(() => document.fonts.ready);
if (process.argv.includes('--debug')) {
  await page.emulateMediaType('print'); await page.setViewport({width: 794, height: 1123});
  console.log(JSON.stringify(await page.evaluate(() => [document.documentElement.scrollHeight,
    [...document.querySelectorAll('.page > *, .main > *, .side > *')].map(e => [e.className, Math.round(e.getBoundingClientRect().top), Math.round(e.getBoundingClientRect().bottom)])])));
  await page.emulateMediaType(null);
}
await page.pdf({path: 'docs/Hrachya-Babujyan-CV.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true});
await browser.close(); server.close();
console.log('rendered');
