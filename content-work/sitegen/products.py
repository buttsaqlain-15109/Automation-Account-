"""Single-product pages under /product/ plus the /shop/ hub.
Prices are P(sample price) (sample x 1.15, nearest $5). Outlet facts (DA, DR, link type, turnaround) come from our catalogue.
Pages without enough of their own content are noindexed and grouped on a hub, so Google does not see thin near-duplicates."""
import json
from engine import CAT, SITE, WA, page_ni, outlets_table, section, paras, bullets, cards, money, ours, P, E, stats

A = 'style="text-decoration:underline"'


def wa(text):
    from urllib.parse import quote
    return f'{WA}?text={quote(text)}'


def order_box(name, price_text, note):
    return (f'<section class="pg-section liquid-glass" style="padding:28px;border-radius:24px">'
            f'<div class="pg-small">Price</div><div class="pg-stat-n" style="font-size:2.4rem">{E(price_text)}</div>'
            f'<p style="margin-top:8px">{note}</p>'
            f'<div class="pg-cta-row" style="justify-content:flex-start;margin-top:14px"><a class="btn btn-gold" href="{wa("Hi, I would like to order: " + name)}" target="_blank" rel="noopener">Order on WhatsApp</a>'
            f'<a class="btn btn-outline-gold" href="/shop/">See all products</a></div></section>')


def product_ld(slug, name, desc, price):
    if price is None:
        return []
    return [{"@context": "https://schema.org", "@type": "Product", "name": name, "description": desc,
             "brand": {"@type": "Brand", "name": "GrokXSEO"},
             "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                        "url": f'{SITE}/product/{slug}/', "seller": {"@type": "Organization", "name": "GrokXSEO"}}}]


NOT_AFFILIATED = '<p class="pg-small">{n} is a trademark of its owner. GrokXSEO is an independent service and is not affiliated with or endorsed by {n}.</p>'

# ---------------------------------------------------------------- outlet placements
# (slug, display name, sample price, catalogue name or None, kind, our one-line description of the outlet)
OUTLETS = [
    ('fontes-de-letras-diferentes', 'Fontes de Letras Diferentes', 109, 'Fontes de Letras Diferentes', 'Article', 'A Portuguese-language site about fonts, lettering and design, read mostly in Brazil and Portugal.'),
    ('citybiz', 'CityBiz', 399, 'CityBiz', 'Article', 'A US business news site that follows deals, executive moves and real estate in major metro areas.'),
    ('findatopdoc', 'FindaTopDoc', 89, 'FindaTopDoc', 'Article', 'A health information site that helps people find doctors and read about conditions and treatments.'),
    ('ceo-ca', 'CEO.CA', 89, 'CEO.CA', 'Article', 'A Canadian investor community best known for discussion of mining and resource stocks.'),
    ('the-san-francisco-tribune', 'The San Francisco Tribune', 149, 'San Francisco Tribune', 'Article', 'An online news and features site publishing under the San Francisco Tribune name.'),
    ('indie-hackers', 'Indie Hackers', 89, None, 'Article', 'A community where bootstrapped founders share revenue numbers, launches and lessons.'),
    ('ceo-weekly', 'CEO Weekly', 129, 'CEO Weekly', 'Article', 'An online business magazine that profiles founders and executives.'),
    ('iheart', 'iHeart', 89, 'iHeart', 'Article', 'The website of iHeartMedia, the US radio and podcast company.'),
    ('ny-weekly', 'NY Weekly', 129, 'NY Weekly', 'Article', 'An online magazine covering business, lifestyle and entertainment personalities.'),
    ('techbullion', 'TechBullion', 99, None, 'Article', 'A technology and fintech news site that covers start-ups and new products.'),
    ('opencart', 'OpenCart', 299, None, 'Article', 'The website of OpenCart, the open-source online store software.'),
    ('the-good-men-project', 'The Good Men Project', 149, 'Good Men Project', 'Article', 'A publication about modern manhood, relationships, work and wellbeing, with many contributor voices.'),
    ('the-source', 'The Source', 299, 'The Source', 'Article', 'The long-running hip-hop and culture magazine, now publishing online.'),
    ('podomatic', 'Podomatic', 89, 'Podomatic', 'Article', 'A podcast hosting and discovery platform.'),
    ('hackernoon', 'HackerNoon', 599, 'HackerNoon', 'Article', 'A technology publishing platform where engineers and founders write about software, crypto and start-ups.'),
    ('mashable-netherlands', 'Mashable Netherlands', 299, 'Mashable (NL)', 'Article', 'The Dutch-language edition of Mashable, covering technology and digital culture.'),
    ('the-next-web', 'The Next Web', 1799, 'The Next Web', 'Article', 'An Amsterdam-based technology news site focused on European start-ups and new tech.'),
    ('altafiber', 'Altafiber', 89, 'Altafiber', 'Press release', 'The news portal that internet provider Altafiber offers its customers, carrying syndicated news and releases.'),
    ('armstrong-mywire', 'Armstrong MyWire', 89, None, 'Press release', 'The customer news portal of the cable and internet provider Armstrong.'),
    ('hawaiian-telcom', 'Hawaiian Telcom', 89, None, 'Press release', 'The customer news portal of the Hawaii telecoms provider.'),
    ('my-carroll-county-news', 'My Carroll County News', 99, None, 'Press release', 'A local news site that carries community news and press releases.'),
    ('my-kxlg', 'My KXLG', 99, None, 'Press release', 'A local radio news site that carries community news and press releases.'),
    ('lincoln-journal', 'Lincoln Journal', 99, 'Lincoln Journal Star', 'Press release', 'The website of the daily newspaper for Lincoln, Nebraska, whose business pages carry distributed press releases.'),
    ('my-gvtc', 'My GVTC', 89, 'My GVTC', 'Press release', 'The customer news portal of GVTC, a Texas internet and phone provider.'),
    ('my-daily-record', 'My Daily Record', 99, None, 'Press release', 'A local news site that carries community news and press releases.'),
    ('centurylink', 'CenturyLink', 89, None, 'Press release', 'The news portal offered to customers of the internet provider CenturyLink.'),
    ('daily-tribune', 'Daily Tribune', 99, None, 'Press release', 'A local daily news site whose business section carries distributed press releases.'),
    ('windstream', 'Windstream', 89, 'WindStream', 'Press release', 'The news portal offered to customers of the internet provider Windstream.'),
    ('tds-portal', 'TDS Portal', 89, 'TDS Portal', 'Press release', 'The news portal offered to customers of TDS, a US internet and phone provider.'),
    ('markets-chronicle-journal', 'Markets Chronicle Journal', 89, 'Markets ChronicleJournal', 'Press release', 'The markets section of a Texas newspaper site, which carries company news and releases next to stock data.'),
    ('big-news-network', 'Big News Network', 89, 'Big News Network', 'Press release', 'A network of online news sites that republishes wire stories and company news by region.'),
    ('markets-financial-content', 'Markets Financial Content', 89, None, 'Press release', 'A market data service whose company pages carry press releases next to stock quotes.'),
    ('financial-content', 'Financial Content', 89, 'Financial Content', 'Press release', 'The market data provider behind the business pages of many newspaper sites, where releases appear next to quotes.'),
    ('the-national-law-review', 'The National Law Review', 99, 'The National Law Review', 'Press release', 'A legal news and analysis site read by lawyers and in-house counsel.'),
    ('kdh-news', 'KDH News', 99, 'KDH News', 'Press release', 'The website of the Killeen Daily Herald, a local newspaper in central Texas.'),
    ('wboc', 'WBOC', 99, 'WBOC', 'Press release', 'The website of the TV station serving the Delmarva Peninsula in Delaware, Maryland and Virginia.'),
    ('advfn', 'ADVFN', 299, 'ADVFN', 'Press release', 'A financial data and stock discussion site popular with private investors in the UK and beyond.'),
    ('ips-news', 'IPS News', 89, 'IPS News', 'Press release', 'The site of Inter Press Service, a news agency covering development, rights and the global south.'),
    ('street-insider', 'Street Insider', 89, 'Street Insider', 'Press release', 'A financial news site that traders use for fast market headlines.'),
    ('morningstar', 'Morningstar', 299, 'MorningStar', 'Press release', 'The investment research company, whose news pages carry distributed company releases.'),
    ('benzinga', 'Benzinga', 229, 'Benzinga', 'Press release', 'A financial news and data site for active investors and traders.'),
    ('digital-journal', 'Digital Journal', 229, 'Digital Journal', 'Press release', 'A Canadian online news site with a large section for company press releases.'),
    ('tradingview', 'TradingView', 499, None, 'Press release', 'The charting platform used by millions of traders, which shows a news feed next to each chart.'),
    ('investing-com', 'Investing.com', 299, 'Investing.com', 'Press release', 'One of the most visited financial markets sites, with quotes, news and analysis.'),
    ('the-globe-and-mail', 'The Globe and Mail', 229, 'Globe and Mail', 'Press release', 'The Canadian national newspaper, whose market pages carry distributed company releases.'),
    ('ap-news', 'AP News', 179, 'AP News', 'Press release', 'The news site of the Associated Press, which has a separate section for distributed press releases.'),
    ('business-insider-markets-dofollow', 'Business Insider Markets (dofollow)', 299, 'Business Insider (Markets)', 'Press release', 'The markets section of Business Insider, which carries company news next to stock data. This option carries a dofollow link.'),
]

PR_OFFERS = [
    ('press-release-offer-barchart', 'Barchart', 109, None, 'A market data and charting site for stocks, futures and commodities, whose news pages carry company releases.'),
    ('press-release-offer-manila-times', 'The Manila Times', 99, 'Manila Times', 'One of the oldest English-language daily newspapers in the Philippines.'),
    ('press-release-offer-openpr', 'openPR', 79, None, 'A long-running press release portal where companies publish news in English and German.'),
    ('press-release-offer-business-insider-markets', 'Business Insider Markets', 129, 'Business Insider (Markets)', 'The markets section of Business Insider, which carries company news next to stock data.'),
    ('press-release-offer-usa-today', 'USA Today network', 109, 'USA Today', 'A press release published through a distribution network that includes USA Today network pages. We confirm the exact page with you before you pay.'),
    ('press-release-offer-yahoo-finance', 'Yahoo Finance', 150, None, 'A press release on Yahoo Finance through a newswire partner.'),
]


def cat_rows(name):
    return [r for r in CAT if r['name'] == name] if name else []


def similar(rows_self, price, kind, exclude):
    """Other titles at a similar price with the same kind of listing: a real alternative list, different for each outlet."""
    want = 'Press Release' if kind == 'Press release' else 'Feature'
    pool = [r for r in CAT if want in r['tags'] and r['name'] != exclude and price * 0.6 <= r['price'] <= price * 1.6]
    return sorted(pool, key=lambda r: (-r['da'], r['price']))[:8]


def facts_sentences(name, rows, kind):
    if not rows:
        return []
    da = max(r['da'] for r in rows)
    dr = max(r['dr'] for r in rows)
    out = []
    if da:
        tier = 'very high' if da >= 85 else 'high' if da >= 65 else 'solid' if da >= 45 else 'modest'
        out.append(f'{E(name)} has a Domain Authority of {da}{f" and a Domain Rating of {dr}" if dr else ""}, which is {tier} for a {"news site" if kind == "Press release" else "publication"}.')
    if any(r['dofollow'] for r in rows):
        out.append('At least one of its listings in our catalogue carries a dofollow link, so it can pass search value to your site.')
    else:
        out.append('Its listings in our catalogue carry a nofollow link, so treat it as visibility and credibility rather than an SEO link.')
    if any(r['ai'] for r in rows):
        out.append('It is one of the titles we see cited in AI answers, which helps if you want to appear in tools like ChatGPT and Perplexity.')
    if any(r['indexed'] for r in rows):
        out.append('Its pages are indexed by Google, so your piece can be found in search.')
    tats = [r['tat_days'] for r in rows if r['tat_days']]
    if tats:
        t = min(tats)
        out.append(f'Typical turnaround is {"1 day" if t <= 1 else f"{t} days"} from approval.')
    reg = rows[0]['region']
    if reg and reg != 'Global':
        out.append(f'Its audience is mainly in {E(reg)}.')
    return out


def listing_table(rows):
    if not rows:
        return ''
    trs = ''.join(f'<tr><td>{E(r["tags"].split(",")[0].strip() or "Listing")}</td><td>{"Dofollow" if r["dofollow"] else "Nofollow"}</td>'
                  f'<td>{"Yes" if r["sponsored"] else "No"}</td><td>{E(r["tat"])}</td><td class="col-highlight"><strong>{money(r["price"])}</strong></td></tr>' for r in rows)
    return ('<div class="pg-table-wrap"><table class="comparison-table pg-table"><thead><tr><th>Listing type</th><th>Link</th><th>Labelled sponsored</th>'
            f'<th>Turnaround</th><th class="col-highlight">Price</th></tr></thead><tbody>{trs}</tbody></table></div>')


def outlet_page(slug, name, sample, catname, kind, blurb, made, crumb):
    rows = cat_rows(catname)
    price = ours(sample)
    what = 'press release' if kind == 'Press release' else 'article'
    facts = facts_sentences(name, rows, kind)
    index = bool(rows) and slug != 'press-release-offer-yahoo-finance'
    body = order_box(f'{name} {what}', money(price), f'One {what} on {E(name)}, written or edited by us and approved by you before it goes live. You get the live link once it is published.')
    body += section(f'About {name}', paras(E(blurb)) + (paras(' '.join(facts)) if facts else ''))
    if rows:
        body += section(f'Every {name} listing we carry', listing_table(rows) +
                        paras('This page is for the package priced above. The other listings for the same site differ in format, link type or placement, which is why their prices differ.'))
    body += section('What happens after you order', bullets([
        'Send your news, a link to your site and any quotes or images you want used.',
        f'We write the {what} or tidy the one you have, and send it to you for approval.',
        f'Once you approve it, we submit it to {E(name)} and send you the live link.',
        'No publication means a full refund.']))
    alt = similar(rows, price, kind, catname)
    if alt and index:
        body += section('Similar titles at a similar price', outlets_table(alt, 8, f'Other {what} options within roughly the same budget, from our full catalogue.'))
    body += NOT_AFFILIATED.format(n=E(name))
    desc = f'Get a {what} published on {name} for {money(price)}. You approve the text first, and you get the live link once it is published.'
    faqs = [(f'Can I write the {what} myself?', 'Yes. Send your draft and we will edit it to the publisher\'s rules before it is submitted.'),
            ('What if the publisher rejects it?', 'We revise it and resubmit. If it still cannot be published, you get a full refund.')]
    made.append(page_ni(f'product/{slug}', f'{name} {what.title()}: {money(price)} | GrokXSEO', desc,
                        f'Get published on {name}', f'{E(blurb)}', body, faqs, crumb,
                        product_ld(slug, f'{name} {what}', desc, price), noindex=not index))
    return price


# ---------------------------------------------------------------- press release packages (our own descriptions)
PACKAGES = [
    ('press-release-package-yahoo-newsfile', 'Yahoo Finance via Newsfile', 499,
     'Your release goes out on the Newsfile wire, which feeds Yahoo Finance and a set of financial sites. Good for listed companies and anyone who wants their news on a ticker-style finance page.',
     ['Yahoo', 'Newsfile']),
    ('press-release-package-ein-presswire', 'EIN Presswire distribution', 229,
     'A distribution through EIN Presswire, which sends releases to its own network of industry news sites and to partner outlets. A practical choice when you want broad pickup at a modest price.',
     ['EIN']),
    ('press-release-package-getnews', 'GetNews distribution', 119,
     'An entry-level distribution that places your release on a network of news and media sites. Useful for small launches and for building a first set of mentions.',
     ['GetNews']),
    ('press-release-package-dofollow-pr', 'Dofollow press release', 109,
     'A release placed only on sites that keep the link dofollow, for clients who want the SEO value as much as the visibility.',
     []),
    ('press-release-package-financial-news-crypto', 'Financial news distribution for crypto', 109,
     'A release for crypto and Web3 projects, placed on finance and crypto news sites that accept token and exchange news.',
     ['Crypto', 'Coin', 'Bitcoin']),
    ('press-release-package-mcclatchy-network', 'McClatchy newspaper network', 229,
     'One release published across a group of McClatchy local newspaper websites. Local daily mastheads carry weight with readers who trust their hometown paper.',
     ['Miami Herald', 'Sacramento Bee', 'Kansas City Star', 'Charlotte Observer', 'Fresno Bee']),
    ('press-release-package-usa-today-200-network', 'USA Today local network (200 sites)', 119,
     'A release carried across around 200 local news sites in the USA Today network. It spreads your news across many local markets at once.',
     []),
    ('press-release-package-yahoo-globenewswire', 'Yahoo Finance via GlobeNewswire', 599,
     'A release on GlobeNewswire, one of the main wires used by listed companies, which feeds Yahoo Finance and other finance portals.',
     ['Yahoo', 'GlobeNewswire']),
    ('press-release-package-yahoo-accesswire', 'Yahoo Finance via Accesswire', 450,
     'A release on the Accesswire wire, which also reaches Yahoo Finance and a range of finance and news portals, at a lower price than the largest wires.',
     ['Yahoo', 'Accesswire']),
    ('press-release-package-premium-da-80', 'Premium DA 80+ distribution', 270,
     'A release placed only on sites with a Domain Authority of 80 or more, for when authority matters more than the number of pickups.',
     []),
]


def package_rows(keys, slug):
    if slug == 'press-release-package-premium-da-80':
        return [r for r in CAT if 'Press Release' in r['tags'] and r['da'] >= 80]
    if slug == 'press-release-package-dofollow-pr':
        return [r for r in CAT if 'Press Release' in r['tags'] and r['dofollow']]
    if not keys:
        return []
    return [r for r in CAT if 'Press Release' in r['tags'] and any(k.lower() in r['name'].lower() for k in keys)]


# ---------------------------------------------------------------- bundles
BUNDLES = [
    ('organic', 'Organic', 'Brands that want coverage in titles that run editorial content, with nothing labelled sponsored.', (1950, 3375, 5100), lambda r: not r['sponsored']),
    ('musician', 'Musician', 'Artists, producers and labels who want press in music and culture titles ahead of a release or tour.', (1950, 3300, 5500), lambda r: 'music' in r['niche'].lower() or 'entertainment' in r['niche'].lower()),
    ('influencer', 'Influencer', 'Creators who want press about them, for verification, brand deals or a media kit.', (2100, 4300, 8999), lambda r: 'lifestyle' in r['niche'].lower() or 'entertainment' in r['niche'].lower()),
    ('fashion', 'Fashion', 'Designers, labels and beauty brands that want to appear in style and lifestyle titles.', (1950, 3500, 8999), lambda r: 'fashion' in r['niche'].lower() or 'beauty' in r['niche'].lower()),
    ('entrepreneur', 'Entrepreneur', 'Founders who want business press that investors, partners and hires will recognise.', (3999, 7500, 13000), lambda r: 'business' in r['niche'].lower() or 'finance' in r['niche'].lower()),
    ('corporate', 'Corporate', 'Established companies that want steady coverage in business and industry titles.', (1800, 3999, 6999), lambda r: 'business' in r['niche'].lower()),
    ('beginner', 'Beginner', 'Anyone getting press for the first time who wants a sensible mix at a lower spend.', (1500, 3300, 5700), lambda r: r['price'] <= 400),
]
TIERS = [('starter', 'Starter'), ('growth', 'Growth'), ('authority', 'Authority')]


def build():
    made = []
    shop_groups = []

    # outlet placements
    items = []
    for slug, name, sample, catname, kind, blurb in OUTLETS:
        price = outlet_page(f'new-year-offer-{slug}', name, sample, catname, kind, blurb, made, [('Shop', '/shop/')])
        items.append((name, kind, f'/product/new-year-offer-{slug}/', price))
    shop_groups.append(('Single-site placements', 'One article or press release on one named site.', items))

    items = []
    six = 0
    for slug, name, sample, catname, blurb in PR_OFFERS:
        price = outlet_page(slug, name, sample, catname, 'Press release', blurb, made, [('Shop', '/shop/')])
        six += price
        items.append((name, 'Press release', f'/product/{slug}/', price))
    all6 = ours(549)
    desc = f'One press release on all six sites in our press release offer list for {money(all6)}, instead of {money(six)} if ordered one by one.'
    body = order_box('Press release on all six offer sites', money(all6), E(desc)) + section('The six sites', bullets(
        [f'<a href="{h}" {A}>{E(n)}</a>: {money(p)} on its own' for n, k, h, p in items])) + paras('We confirm the final list of sites with you before you pay.')
    made.append(page_ni('product/press-release-offer-all-six-sites', f'Press Release on Six Sites: {money(all6)} | GrokXSEO', desc,
                        'One press release, six sites', 'Send one release and have it published on every site in our press release offer list.', body, (), [('Shop', '/shop/')],
                        product_ld('press-release-offer-all-six-sites', 'Press release on six sites', desc, all6), noindex=True))
    items.insert(0, ('All six sites', 'Press release', '/product/press-release-offer-all-six-sites/', all6))
    shop_groups.append(('Press release offers', 'A press release on one finance or news site, or all six at once.', items))

    # press release packages
    items = []
    for slug, name, sample, text, keys in PACKAGES:
        price = ours(sample)
        rows = package_rows(keys, slug)
        desc = f'{name}: {text.split(". ")[0]}. {money(price)}, written or edited by us and approved by you.'[:300]
        body = order_box(name, money(price), 'One press release. We write it or edit yours, you approve it, and you get the links once it is live.')
        body += section('What this package is', paras(E(text)))
        body += section('Is it right for you?', bullets([
            'Choose a wire package when you want the news itself out quickly in many places.',
            'Choose a <a href="/featured-articles/" ' + A + '>featured article</a> instead when you want one strong story about you on a single respected title.',
            'If you are unsure, send us your news and we will suggest the cheapest option that does the job.']))
        if rows:
            body += section('Related titles in our catalogue', outlets_table(rows, 12, 'You can also book these titles one at a time.'))
        index = bool(rows)
        made.append(page_ni(f'product/{slug}', f'{name} Press Release: {money(price)} | GrokXSEO', desc, name, E(text), body,
                            [('How many links will I get?', 'It depends on the network and on the day. We send you every live link we find, and the package price does not change.'),
                             ('Can you write the release?', 'Yes. Writing is included. Send the facts and any quotes and we draft it for your approval.')],
                            [('Shop', '/shop/')], product_ld(slug, name, desc, price), noindex=not index))
        items.append((name, 'Press release package', f'/product/{slug}/', price))
    shop_groups.append(('Press release packages', 'Wire and network distribution for one release.', items))

    # Google News packages: the indexed pages already exist under /google-news-*-sites/
    items = []
    for n, plain, written in [(3, 597, 657), (10, 1750, 1950), (30, 4500, 5100)]:
        for w, sp in [(False, plain), (True, written)]:
            slug = f'google-news-package-{n}-sites' + ('-writing' if w else '')
            name = f'Google News package, {n} sites' + (' with writing' if w else '')
            price = ours(sp)
            desc = f'Your story on {n} sites that appear in Google News, for {money(price)}.' + (' We write the article for you.' if w else ' You supply the article.')
            body = order_box(name, money(price), E(desc)) + paras(f'Full details are on the <a href="/google-news-{n}-sites/" {A}>{n}-site package page</a>.')
            made.append(page_ni(f'product/{slug}', f'{name}: {money(price)} | GrokXSEO', desc, name, E(desc), body, (), [('Shop', '/shop/')],
                                product_ld(slug, name, desc, price), noindex=True))
            items.append((name, 'Google News', f'/product/{slug}/', price))
    shop_groups.append(('Google News packages', 'One story across sites that appear in Google News.', items))

    # removal: the indexed page is /google-link-removal/
    items = []
    for kind, label, prices in [('full-search-removal', 'Full search removal', (10500, 49875, 94500)), ('google-de-indexing', 'Google de-indexing', (7500, 35625, 67500))]:
        for n, sp in zip((1, 5, 10), prices):
            slug = f'{kind}-{n}-link' + ('s' if n > 1 else '')
            name = f'{label}, {n} link' + ('s' if n > 1 else '')
            price = ours(sp)
            what = ('We work to get the page taken down at the source, and out of Google, Bing and Yahoo results.' if kind == 'full-search-removal'
                    else 'We work to get the page dropped from Google search results.')
            desc = f'{name}: {money(price)}. {what} We review every link first and only take on cases we expect to win.'
            body = order_box(name, money(price), E(what) + ' Every link is reviewed before you pay, and we tell you honestly if it cannot be done.')
            body += section('Before you order', bullets(['Send us the links. We review them and confirm which ones we can take on.',
                                                         'Results depend on the publisher, the content and the law, so no one can promise every removal.',
                                                         f'See how it works on our <a href="/google-link-removal/" {A}>link removal page</a>.']))
            made.append(page_ni(f'product/{slug}', f'{name}: {money(price)} | GrokXSEO', desc, name, E(what), body, (), [('Shop', '/shop/')],
                                product_ld(slug, name, desc, price), noindex=True))
            items.append((name, 'Reputation', f'/product/{slug}/', price))
    shop_groups.append(('Link removal', 'Removal or de-indexing, priced per link.', items))

    # bundles: one indexed hub, tier pages noindexed
    items = []
    hub_body = paras('Each bundle is a set of placements chosen with you from our catalogue. The tier sets the budget. We send you the list of titles to approve before you pay, and the price covers the whole list.')
    for key, label, who, prices, test in BUNDLES:
        ex = [r for r in CAT if test(r) and 'Feature' in r['tags']]
        tier_cards = []
        for (tkey, tlabel), sp in zip(TIERS, prices):
            slug = f'{key}-{tkey}-bundle'
            name = f'{label} {tlabel} bundle'
            price = ours(sp)
            desc = f'{name}: {money(price)}. A set of placements for {who[0].lower() + who[1:]}'
            body = order_box(name, money(price), 'We put together a list of titles for you within this budget. You approve the list before you pay.')
            body += section('Who it is for', paras(E(who)))
            body += paras(f'Compare all tiers on the <a href="/shop/pr-bundles/#{key}" {A}>PR bundles page</a>.')
            made.append(page_ni(f'product/{slug}', f'{name}: {money(price)} | GrokXSEO', desc[:300], name, E(who), body, (), [('Shop', '/shop/'), ('PR bundles', '/shop/pr-bundles/')],
                                product_ld(slug, name, desc[:300], price), noindex=True))
            tier_cards.append((f'{tlabel}: {money(price)}', f'The {tlabel.lower()} budget for {label.lower()} placements.', f'/product/{slug}/', 'View'))
            items.append((name, 'Bundle', f'/product/{slug}/', price))
        hub_body += f'<section class="pg-section" id="{key}"><h2>{E(label)} bundles</h2><p>{E(who)}</p>{cards(tier_cards)}'
        if ex:
            hub_body += outlets_table(ex, 6, f'Examples of titles we often use for {label.lower()} clients, with their single prices.')
        hub_body += '</section>'
    made.append(page_ni('shop/pr-bundles', 'PR Bundles for Musicians, Founders, Fashion and More | GrokXSEO',
                        'Seven PR bundles in three budgets each. We pick the titles with you and you approve the list before you pay.',
                        'PR bundles', 'A bundle saves you choosing titles one by one. Pick your audience and budget, and we suggest the titles.', hub_body,
                        [('Can I swap a title in a bundle?', 'Yes. The list is a proposal. Swap any title for another at a similar price.'),
                         ('Are bundle placements sponsored?', 'Some titles label paid content. If you need editorial-only coverage, choose the Organic bundles.')],
                        [('Shop', '/shop/')]))
    shop_groups.append(('PR bundles', 'Sets of placements for one audience, in three budgets.', items))

    # writing and custom work
    items = []
    for slug, name, sp, text in [('seo-article', 'SEO article', 19, 'A search-friendly article written around the keywords you give us.'),
                                 ('researched-article', 'Researched article', 50, 'A longer article with sources, figures and quotes, for when the piece has to stand up to scrutiny.'),
                                 ('listicle-article', 'Listicle article', 100, 'A ranked or list-style article that can feature your brand among others in your field.')]:
        price = ours(sp)
        desc = f'{name}: {money(price)}. {text}'
        body = order_box(name, money(price), E(text)) + paras(f'More on our <a href="/article-writing-service/" {A}>article writing service</a>.')
        made.append(page_ni(f'product/{slug}', f'{name}: {money(price)} | GrokXSEO', desc, name, E(text), body, (), [('Shop', '/shop/')],
                            product_ld(slug, name, desc, price), noindex=True))
        items.append((name, 'Writing', f'/product/{slug}/', price))
    desc = 'A placement in a title that is not in our list. Tell us the publication and we quote a price.'
    made.append(page_ni('product/media-placement-service', 'Custom Media Placement: Quote on Request | GrokXSEO', desc, 'Custom media placement', E(desc),
                        order_box('Custom media placement', 'Quote on request', 'Tell us the title you want. We check availability and send a fixed price before you pay.'),
                        (), [('Shop', '/shop/')], noindex=True))
    items.append(('Custom media placement', 'Custom', '/product/media-placement-service/', None))
    shop_groups.append(('Writing and custom work', 'Articles written for you, and titles we do not list.', items))

    # shop hub
    total = sum(len(g[2]) for g in shop_groups)
    body = stats([(total, 'products'), (money(min(p for g in shop_groups for *_, p in g[2] if p)), 'lowest price'), ('Yes', 'you approve before it goes live')])
    for title, sub, its in shop_groups:
        trs = ''.join(f'<tr><td><a href="{h}" {A}><strong>{E(n)}</strong></a></td><td>{E(k)}</td><td class="col-highlight"><strong>{money(p) if p else "Quote"}</strong></td></tr>' for n, k, h, p in its)
        body += section(title, f'<p>{E(sub)}</p><div class="pg-table-wrap"><table class="comparison-table pg-table"><thead><tr><th>Product</th><th>Type</th><th class="col-highlight">Price</th></tr></thead><tbody>{trs}</tbody></table></div>')
    body += paras(f'Looking for a single title? Browse all <a href="/#publications" {A}>2,400+ publications</a> with their prices.')
    made.append(page_ni('shop', 'Shop: Fixed-Price Press Releases, Articles and Bundles | GrokXSEO',
                        f'{total} fixed-price products: single-site placements, press release packages, Google News packages, PR bundles and link removal.',
                        'Shop fixed-price products', 'Everything here has a set price. Order on WhatsApp, approve the text, and get the live link.', body,
                        [('How do I pay?', 'By card, PayPal or bank transfer. We send a payment link once you confirm the order.'),
                         ('What if my piece is not published?', 'You get your money back.')], None))
    return made
