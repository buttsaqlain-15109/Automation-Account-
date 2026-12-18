"""Shared page engine for the extra pages. Output goes to pages/<slug>/index.html.
Every $ figure on a generated page comes from P() (sample price x 1.15, nearest $5) or from the catalogue."""
import json, math, html, os, re, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'pages')
SITE = 'https://us.grokxseo.online'
WA = 'https://wa.me/447311127725'
EMAIL = 'Infosaqlainseo@gmail.com'
TODAY = '2026-12-17'
E = html.escape


def ours(p):
    from decimal import Decimal, ROUND_HALF_UP
    return int((Decimal(str(p)) * Decimal('1.15') / 5).quantize(Decimal('1'), rounding=ROUND_HALF_UP) * 5)


def money(n):
    return '${:,}'.format(int(n))


def P(sample_price):
    """Our price for a sample price, formatted."""
    return money(ours(sample_price))


def _tat(n):
    if not str(n).isdigit():
        return 'Ask us'
    n = int(n)
    return '1 day' if n <= 1 else f'{n} days' if n <= 14 else f'{n // 7} weeks'


def load_catalogue():
    inv = json.load(open(os.path.join(ROOT, 'content-work', 'inv.json')))['data']
    rows = []
    for r in inv:
        if not r['price'].replace('.', '').isdigit():
            continue
        rows.append({
            'name': r['publication'].strip(), 'url': r['url'].rstrip('/'), 'sample': float(r['price']),
            'price': ours(r['price']), 'da': int(r['da']) if r['da'].isdigit() else 0,
            'dr': int(float(r['dr'])) if r['dr'].replace('.', '').isdigit() else 0,
            'tat_days': int(r['tat']) if r['tat'].isdigit() else None, 'tat': _tat(r['tat']),
            'region': r['region'] or 'Global', 'tags': r['tags'], 'niche': r['niche'] or '',
            'dofollow': r['dofollow'] == 'Dofollow', 'sponsored': r['sponsored'] == 'Sponsored',
            'indexed': r['indexed'] == 'Indexed', 'ai': r.get('llm') == 'Yes',
        })
    return rows


CAT = load_catalogue()

# ---------- building blocks ----------

def outlets_table(rows, limit=40, caption=None):
    rows = sorted(rows, key=lambda r: (-r['da'], r['price']))[:limit]
    if not rows:
        return ''
    trs = []
    for r in rows:
        bits = []
        if r['dofollow']: bits.append('Dofollow')
        if not r['sponsored']: bits.append('Not sponsored')
        if r['ai']: bits.append('AI-cited')
        kind = r['tags'].split(',')[0].strip() or 'Feature'
        trs.append(f'<tr><td><strong>{E(r["name"])}</strong><br><span class="pg-small">{E(kind)} · {E(", ".join(bits) or "Standard")}</span></td>'
                   f'<td>{r["da"] or "–"}</td><td>{r["dr"] or "–"}</td><td>{E(r["tat"])}</td>'
                   f'<td class="col-highlight"><strong>{money(r["price"])}</strong></td></tr>')
    cap = f'<p class="pg-small" style="margin-bottom:10px">{E(caption)}</p>' if caption else ''
    return (f'{cap}<div class="pg-table-wrap"><table class="comparison-table pg-table"><thead><tr><th>Publication</th><th>DA</th><th>DR</th>'
            f'<th>Turnaround</th><th class="col-highlight">Price</th></tr></thead><tbody>{"".join(trs)}</tbody></table></div>')


def cards(items):
    """items: (title, text, href, action)"""
    out = []
    for t, p, href, action in items:
        out.append(f'''<a class="goal-card liquid-glass pg-card" href="{E(href)}"><div><h3>{E(t)}</h3><p>{E(p)}</p></div>
<div class="goal-action-row"><span>{E(action)}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg></div></a>''')
    return '<div class="goals-grid pg-grid">' + ''.join(out) + '</div>'


def faq_html(faqs):
    if not faqs:
        return ''
    items = ''.join(f'<details class="pg-faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)
    return f'<section class="pg-section"><h2>Questions people ask</h2>{items}</section>'


def stats(pairs):
    return '<div class="pg-stats">' + ''.join(f'<div class="liquid-glass pg-stat"><div class="pg-stat-n">{E(str(n))}</div><div class="pg-small">{E(l)}</div></div>' for n, l in pairs) + '</div>'


def cta(text='Tell us what you want to publish and we will send titles, prices and dates.'):
    return (f'<section class="pg-section pg-cta liquid-glass"><h2>Ready when you are</h2><p>{E(text)}</p>'
            f'<div class="pg-cta-row"><a class="btn btn-gold" href="{WA}?text={E("Hi, I would like to get featured.")}" target="_blank" rel="noopener">Message us on WhatsApp</a>'
            f'<a class="btn btn-outline-gold" href="/#publications">Browse all publications</a></div></section>')


def section(h2, body):
    return f'<section class="pg-section"><h2>{E(h2)}</h2>{body}</section>'


def paras(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


def bullets(items):
    return '<ul class="pg-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


CSS = '''
.pg-wrap{max-width:1100px;margin:0 auto;padding:110px 24px 60px}
.pg-crumbs{font-size:.85rem;color:var(--color-muted);margin-bottom:14px}.pg-crumbs a{text-decoration:underline}
.pg-hero h1{font-family:var(--font-display);font-size:clamp(2rem,4.6vw,3.2rem);line-height:1.1;margin-bottom:14px;letter-spacing:-.01em}
.pg-hero p.pg-lead{font-size:1.15rem;color:var(--color-muted);max-width:760px;line-height:1.6}
.pg-section{margin-top:56px}.pg-section h2{font-family:var(--font-display);font-size:clamp(1.5rem,3vw,2.1rem);margin-bottom:14px}
.pg-section p{color:var(--color-muted);line-height:1.7;margin-bottom:12px;max-width:820px}
.pg-list{padding-left:20px;list-style:disc;color:var(--color-muted);line-height:1.8;max-width:820px}
.pg-small{font-size:.85rem;color:var(--color-muted)}
.pg-table-wrap{overflow-x:auto;border-radius:16px}.pg-table td,.pg-table th{white-space:normal}
.pg-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-top:28px}
.pg-stat{padding:18px;border-radius:16px}.pg-stat-n{font-family:var(--font-display);font-size:1.8rem}
.pg-grid{margin-top:8px}.pg-card{text-decoration:none;color:inherit}
.pg-faq{border-bottom:1px solid rgba(127,127,127,.25);padding:14px 0}.pg-faq summary{cursor:pointer;font-weight:600}
.pg-faq p{margin-top:8px}
.pg-cta{padding:32px;border-radius:24px;text-align:center}.pg-cta p{margin:0 auto 18px}
.pg-cta-row{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.pg-top{position:fixed;top:0;left:0;right:0;z-index:50;backdrop-filter:blur(12px);background:rgba(255,255,255,.75);border-bottom:1px solid rgba(127,127,127,.15)}
.pg-top-in{max-width:1100px;margin:0 auto;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.pg-top nav{display:flex;gap:18px;flex-wrap:wrap;font-size:.95rem}.pg-top nav a{text-decoration:none}.pg-top nav a:hover{text-decoration:underline}
.pg-foot{border-top:1px solid rgba(127,127,127,.2);margin-top:70px;padding:40px 24px;font-size:.92rem;color:var(--color-muted)}
.pg-foot-in{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px}
.pg-foot h3{font-size:1rem;margin-bottom:8px;color:inherit}.pg-foot li{margin:4px 0}.pg-foot a:hover{text-decoration:underline}
@media(max-width:640px){.pg-top nav{display:none}.pg-wrap{padding-top:90px}}
'''

FONT = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..600;1,8..60,400..600&family=Figtree:wght@300..900&display=swap'

NAV = [('/#publications', 'Publications'), ('/regions/', 'Regions'), ('/services/', 'Services'), ('/insights/', 'Guides'), ('/blog/', 'Blog'), ('/contact/', 'Contact')]


def footer():
    return f'''<footer class="pg-foot"><div class="pg-foot-in">
<div><a href="/" class="alwayzz-logo" style="font-size:1.4rem">GrokXSEO<span class="alwayzz-trademark">®</span></a><p style="margin-top:10px">Press releases and featured articles on real news sites, priced before you pay. Published, or your money back.</p></div>
<div><h3>Popular</h3><ul><li><a href="/yahoo-finance-press-release/">Yahoo Finance press release</a></li><li><a href="/usa-today-feature-article/">USA Today feature</a></li><li><a href="/google-news-indexed-package/">Google News packages</a></li><li><a href="/eb1a-o1-visa-media-coverage/">EB-1A / O-1 coverage</a></li><li><a href="/dofollow-backlinks-for-seo/">Dofollow links for SEO</a></li></ul></div>
<div><h3>Browse</h3><ul><li><a href="/#publications">All publications</a></li><li><a href="/regions/">PR by region</a></li><li><a href="/services/">Services</a></li><li><a href="/insights/">Guides</a></li><li><a href="/blog/">Blog</a></li><li><a href="/shop/">Shop</a></li><li><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></li></ul></div>
<div><h3>Talk to us</h3><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +44 7311 127725</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>&copy; 2026 GrokXSEO</li></ul></div>
</div></footer>'''


def page(slug, title, desc, h1, lead, body, faqs=(), crumbs=None, schema_extra=None, noindex=False, canonical=None, page_type='WebPage', show_cta=True):
    url = f'{SITE}/{slug}/'
    canon = canonical or url
    crumbs = crumbs or []
    crumb_html = '<a href="/">Home</a>' + ''.join(f' / <a href="{E(h)}">{E(t)}</a>' for t, h in crumbs) + f' / {E(h1 if len(h1) < 60 else title.split("|")[0].strip())}'
    ld = [{"@context": "https://schema.org", "@type": page_type, "name": title, "url": url, "description": desc,
           "publisher": {"@type": "Organization", "name": "GrokXSEO", "url": SITE + '/'}}]
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    if schema_extra:
        ld.extend(schema_extra)
    nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    robots = '\n<meta name="robots" content="noindex,follow">' if noindex else ''
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="GrokXSEO">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="icon" type="image/x-icon" href="/favicon.ico"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONT}" rel="stylesheet">
<link rel="stylesheet" href="/css/tailwind.css"><link rel="stylesheet" href="/css/style.css">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
<header class="pg-top"><div class="pg-top-in"><a href="/" class="alwayzz-logo" aria-label="GrokXSEO home">GrokXSEO<span class="alwayzz-trademark">®</span></a><nav aria-label="Main">{nav}</nav><a class="btn btn-gold" style="height:38px;padding:0 16px;font-size:14px" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div></header>
<main class="pg-wrap">
<div class="pg-crumbs">{crumb_html}</div>
<div class="pg-hero"><h1>{E(h1)}</h1><p class="pg-lead">{lead}</p></div>
{body}
{faq_html(faqs)}
{cta() if show_cta else ''}
</main>
{footer()}
</body>
</html>
'''
    d = os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(doc)
    return slug


def pick(seed, options):
    """Stable choice between wording variants so similar pages don't read the same."""
    h = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    return options[h % len(options)]


NOINDEX = set()


def page_ni(slug, *a, **k):
    """Same as page(), and records whether it was noindexed so the sitemap can leave it out."""
    if k.get('noindex'):
        NOINDEX.add(slug)
    return page(slug, *a, **k)
