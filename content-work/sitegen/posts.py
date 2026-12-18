"""Blog posts under /blog/<slug>/ and the /blog/ hub. Every post is written for GrokXSEO in our own words.
Post text lives in posts_*.py as light markup:
  ## Heading         -> h2
  - item             -> bullet list
  [text](/url)       -> link
  **bold**           -> strong
  blank line         -> new paragraph
Prices are pulled from the catalogue or P() at build time, written as {price:<regex>} or {P:<sample>}."""
import re
from engine import CAT, SITE, page_ni, section, cards, money, P, E

POSTS = []
CATS = {
    'visa': ('Visa evidence', 'EB-1A and O-1 published material: what counts, how much and how to present it.'),
    'removal': ('Link removal', 'Getting pages out of Google, and what to do when they will not go.'),
    'yahoo': ('Yahoo Finance', 'How companies end up on Yahoo Finance, and what it does for them.'),
    'fundraising': ('Fundraising PR', 'What investors find when they search for you, and how to prepare.'),
    'entrepreneur': ('Entrepreneur', 'The routes into Entrepreneur and its regional editions.'),
    'strategy': ('PR strategy', 'Plain answers on whether PR pays off and how to buy it.'),
}
VISA_NOTE = ('**Please note:** this is general information, not legal advice. We are not immigration lawyers. '
             'Rules and practice change, so check every decision about your petition with your own attorney.')


def post(slug, cat, title, desc, lead, body, faqs=()):
    POSTS.append(dict(slug=slug, cat=cat, title=title, desc=desc, lead=lead, body=body, faqs=list(faqs)))


def price_of(rx, kind=None):
    rows = [r for r in CAT if re.search(rx, r['name'], re.I) and (kind is None or kind in r['tags'])]
    return money(min(r['price'] for r in rows)) if rows else 'a fixed price'


def _fill(text):
    text = re.sub(r'\{price:([^}|]+)\|([^}]+)\}', lambda m: price_of(m.group(1), m.group(2)), text)
    text = re.sub(r'\{price:([^}]+)\}', lambda m: price_of(m.group(1)), text)
    return re.sub(r'\{P:([\d.]+)\}', lambda m: P(float(m.group(1))), text)


def _inline(t):
    t = E(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" style="text-decoration:underline">\1</a>', t)


def render(md):
    md = _fill(md)
    out, sec, paras, items = [], None, [], []

    def flush_items():
        if items:
            paras.append('<ul class="pg-list">' + ''.join(f'<li>{_inline(i)}</li>' for i in items) + '</ul>')
            items.clear()

    def flush_sec():
        flush_items()
        if sec is not None or paras:
            out.append(f'<section class="pg-section">{f"<h2>{_inline(sec)}</h2>" if sec else ""}{"".join(paras)}</section>')
        paras.clear()

    for block in re.split(r'\n\s*\n', md.strip()):
        lines = [l.strip() for l in block.strip().split('\n') if l.strip()]
        for l in lines:
            if l.startswith('## '):
                flush_sec()
                sec = l[3:]
            elif l.startswith('- '):
                items.append(l[2:])
            else:
                flush_items()
                paras.append(f'<p>{_inline(l)}</p>')
        flush_items()
    flush_sec()
    return ''.join(out)


def words(md):
    return len(re.findall(r'\w+', md))


def build():
    import posts_visa, posts_removal, posts_business  # noqa: F401  (they fill POSTS)
    made = []
    for p in POSTS:
        body = p['body'] + ('\n\n' + VISA_NOTE if p['cat'] == 'visa' else '')
        cat_name = CATS[p['cat']][0]
        more = [q for q in POSTS if q['cat'] == p['cat'] and q is not p][:3]
        html = render(body)
        if more:
            html += section(f'More on {cat_name.lower()}', cards([(q['title'].split(' | ')[0], q['desc'], f'/blog/{q["slug"]}/', 'Read') for q in more]))
        ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'].split(' | ')[0][:110],
               "description": p['desc'], "datePublished": '2026-12-17', "dateModified": '2026-12-17',
               "author": {"@type": "Organization", "name": "GrokXSEO"}, "publisher": {"@type": "Organization", "name": "GrokXSEO", "url": SITE + '/'},
               "mainEntityOfPage": f'{SITE}/blog/{p["slug"]}/'}]
        made.append(page_ni(f'blog/{p["slug"]}', p['title'], p['desc'], p['title'].split(' | ')[0], _inline(_fill(p['lead'])), html,
                            [(q, _fill(a)) for q, a in p['faqs']], [('Blog', '/blog/'), (cat_name, f'/blog/#{p["cat"]}')], ld))
    hub = ''
    for key, (name, sub) in CATS.items():
        items = [(q['title'].split(' | ')[0], q['desc'], f'/blog/{q["slug"]}/', 'Read') for q in POSTS if q['cat'] == key]
        if items:
            hub += f'<section class="pg-section" id="{key}"><h2>{E(name)}</h2><p>{E(sub)}</p>{cards(items)}</section>'
    made.append(page_ni('blog', 'Blog: Visa Evidence, Link Removal, Yahoo Finance and PR Strategy | GrokXSEO',
                        'Plain-English articles on EB-1A and O-1 media evidence, removing links from Google, Yahoo Finance, fundraising PR and buying PR well.',
                        'Blog', 'Straight answers to the questions clients ask us most.', hub, (), None))
    return made
