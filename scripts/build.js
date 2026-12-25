// Builds the website into dist/.
// Every CSS, JS and data link gets a fingerprint of the file's content (?v=ab12cd34ef). Browsers can then keep
// those files for a year, and still fetch the new version at once whenever a file changes.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.join(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const fingerprint = (text) => crypto.createHash('sha256').update(text).digest('hex').slice(0, 10);
const read = (file) => fs.readFileSync(path.join(DIST, file), 'utf8');

fs.rmSync(DIST, { recursive: true, force: true });
fs.mkdirSync(DIST);

const TOP_LEVEL = ['index.html', 'privacy.html', 'terms.html', '404.html', '_headers', '_redirects', 'robots.txt', 'sitemap.xml', 'data', 'css', 'js'];
for (const name of fs.readdirSync(ROOT)) {
  if (TOP_LEVEL.includes(name) || name.startsWith('favicon') || name === 'apple-touch-icon.png') {
    fs.cpSync(path.join(ROOT, name), path.join(DIST, name), { recursive: true });
  }
}
fs.cpSync(path.join(ROOT, 'pages'), DIST, { recursive: true });

// The catalogue first, because its link is inside app.js and changes that file's own fingerprint
const DATA_LINK = /(['"])\/?data\/publications\.csv(?:\?v=[^'"]*)?\1/;
const app = read('js/app.js');
if (!DATA_LINK.test(app)) throw new Error('js/app.js no longer links to data/publications.csv');
fs.writeFileSync(path.join(DIST, 'js/app.js'), app.replace(DATA_LINK, `'/data/publications.csv?v=${fingerprint(read('data/publications.csv'))}'`));

const versions = {};
for (const dir of ['css', 'js']) {
  for (const name of fs.readdirSync(path.join(DIST, dir))) versions[`${dir}/${name}`] = fingerprint(read(`${dir}/${name}`));
}

let pages = 0;
for (const file of fs.readdirSync(DIST, { recursive: true })) {
  if (!file.endsWith('.html')) continue;
  const html = read(file).replace(/(href|src)="\/?((?:css|js)\/[\w.-]+)(?:\?[^"]*)?"/g, (match, attr, asset) => {
    if (!versions[asset]) throw new Error(`${file} links to a missing file: ${asset}`);
    return `${attr}="/${asset}?v=${versions[asset]}"`;
  });
  fs.writeFileSync(path.join(DIST, file), html);
  pages++;
}
console.log(`Built ${pages} pages into dist/`);
