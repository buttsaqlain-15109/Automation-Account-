// Safety check that runs before every deploy. It reads dist/ and stops the deploy if something is broken.
const fs = require('fs');
const path = require('path');

const DIST = path.join(__dirname, '..', 'dist');
const files = fs.readdirSync(DIST, { recursive: true }).map((f) => f.split(path.sep).join('/'));
const read = (f) => fs.readFileSync(path.join(DIST, f), 'utf8');
const problems = [];

const redirects = read('_redirects').split('\n').filter((l) => l.startsWith('/')).map((l) => l.split(/\s+/)[0]);
const exists = (url) => {
  const p = decodeURIComponent(url.split(/[?#]/)[0]);
  if (p === '/') return true;
  const f = p.replace(/^\//, '');
  return files.includes(f.replace(/\/$/, '') + '/index.html') || (files.includes(f) && !f.endsWith('/')) || files.includes(f.replace(/\/$/, '') + '.html') || redirects.includes(p);
};

const htmlFiles = files.filter((f) => f.endsWith('.html'));
for (const f of htmlFiles) {
  const html = read(f);
  if (!/<title>[^<]+<\/title>/.test(html)) problems.push(`${f}: no page title`);
  if (/<[a-z][^>]*\son[a-z]+=/i.test(html)) problems.push(`${f}: inline on... handler, which the security policy blocks`);
  if (/<script(?![^>]*\bsrc=)(?![^>]*application\/ld\+json)[^>]*>/i.test(html)) problems.push(`${f}: inline script, which the security policy blocks`);
  if (/(?:src|href)="http:\/\//i.test(html)) problems.push(`${f}: insecure http:// link`);
  for (const [, url] of html.matchAll(/(?:href|src)="(\/[^"/][^"]*|\/)"/g)) {
    if (!exists(url)) problems.push(`${f}: broken link ${url}`);
  }
  for (const [, asset, v] of html.matchAll(/="\/((?:css|js)\/[^"?]+)(\?v=[0-9a-f]{10})?"/g)) {
    if (!v) problems.push(`${f}: ${asset} has no version, visitors could see an old copy`);
  }
  for (const [, json] of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    try { JSON.parse(json); } catch (e) { problems.push(`${f}: broken structured data`); }
  }
}

for (const [, url] of read('sitemap.xml').matchAll(/<loc>https:\/\/us\.grokxseo\.online([^<]*)<\/loc>/g)) {
  if (!exists(url)) problems.push(`sitemap.xml: page not found ${url}`);
}

const SECRET = /sk-ant-[\w-]{20,}|sk-[A-Za-z0-9]{32,}|AIza[\w-]{35}|ghp_\w{36}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY/;
for (const f of files.filter((n) => /\.(html|js|css|csv|txt|xml)$/.test(n))) {
  if (SECRET.test(read(f))) problems.push(`${f}: looks like it contains a secret key`);
}

for (const header of ['Content-Security-Policy', 'Strict-Transport-Security', 'X-Frame-Options', 'X-Content-Type-Options', 'immutable']) {
  if (!read('_headers').includes(header)) problems.push(`_headers: ${header} is missing`);
}

const priced = read('data/publications.csv').split('\n').filter((l) => /\d/.test(l)).length;
if (priced < 1000) problems.push(`publications.csv: only ${priced} rows, expected more than 1,000`);

if (problems.length) {
  console.error(`${problems.length} problem(s) found, nothing was deployed:\n- ` + [...new Set(problems)].join('\n- '));
  process.exit(1);
}
console.log(`All checks passed: ${htmlFiles.length} pages, ${priced} catalogue rows`);
