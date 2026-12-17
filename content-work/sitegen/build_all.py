"""Regenerate every extra page into pages/, hide near-duplicates from Google, and rewrite sitemap.xml.
Run: python3 content-work/sitegen/build_all.py"""
import os, re, glob, html, shutil, sys, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import OUT, ROOT, SITE, TODAY
shutil.rmtree(OUT, ignore_errors=True)
import regions, publications, services, guides, products, posts
made = regions.build() + publications.build() + services.build() + guides.build() + products.build() + posts.build()
print(len(made), 'pages')

# ---- near-duplicate guard: of two indexed pages whose own text (site-wide boilerplate removed) overlaps by >= LIMIT,
# keep the one with higher priority and mark the other noindex. Hubs and posts win; listed keepers win.
LIMIT = 0.5
KEEP_FIRST = ['', 'shop', 'blog', 'insights', 'regions', 'services', 'digital-pr-agency-london', 'middle-east-digital-pr', 'litigation-pr',
              'tiktok-verification-press-coverage', 'online-reputation-management', 'fintech-pr', 'eb1a-o1-visa-media-coverage',
              'press-release-package-yahoo-globenewswire', 'yahoo-finance-press-release', 'usa-today-feature-article',
              'entrepreneur-editorial-placement', 'yahoo-finance-featured-article']


def text_of(path):
    s = open(path).read()
    m = re.search(r'<main.*?</main>', s, re.S)
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', m.group(0) if m else s, flags=re.S)
    w = re.findall(r'[a-z0-9$]+', html.unescape(re.sub(r'<[^>]+>', ' ', t)).lower())
    return {tuple(w[i:i + 5]) for i in range(len(w) - 4)}


files = {os.path.relpath(f, OUT)[:-len('/index.html')]: f for f in glob.glob(OUT + '/**/index.html', recursive=True)}
live = {k: f for k, f in files.items() if 'name="robots" content="noindex' not in open(f).read()}
sh = {k: text_of(f) for k, f in live.items()}
df = Counter(x for v in sh.values() for x in v)
cut = max(5, int(len(sh) * 0.08))
sh = {k: {x for x in v if df[x] <= cut} for k, v in sh.items()}


def prio(k):
    base = k.split('/')[-1]
    if k in KEEP_FIRST or base in KEEP_FIRST:
        return (0, k)
    if base.endswith('-guide'):
        return (4, len(k), k)
    return (1 if k.startswith('blog/') else 2 if '/' not in k else 3, len(k), k)


hidden = set()
for k in sorted(sh, key=prio):
    if k in hidden:
        continue
    for j in sorted(sh, key=prio):
        if j == k or j in hidden or prio(j) < prio(k):
            continue
        a, b = sh[k], sh[j]
        if a and b and len(a & b) / len(a | b) >= LIMIT:
            hidden.add(j)
for k in sorted(hidden):
    f = live[k]
    s = open(f).read()
    s = s.replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow">\n<link rel="canonical"', 1)
    open(f, 'w').write(s)
print(len(hidden), 'near-duplicate pages hidden from search:', ', '.join(sorted(hidden)))

# ---- sitemap: home, legal pages and every indexable generated page
urls = ['/', '/privacy', '/terms'] + sorted(f'/{k}/' for k in live if k not in hidden)
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
xml += [f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls]
xml.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(xml) + '\n')
print(len(urls), 'URLs in sitemap.xml')
