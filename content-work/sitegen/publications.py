"""Single-publication pages. Prices: catalogue rows (sample x1.15) where we list the title; otherwise P(sample page price)."""
import re
from engine import CAT, page, outlets_table, stats, section, paras, bullets, cards, money, P, E

PUBS = [
    # slug, display name, catalogue regex, fallback sample price (when not in catalogue), about, who it suits
    ('business-insider-feature', 'Business Insider', r'^business insider$', None,
     'Business Insider is one of the most-read business sites in the world, covering markets, companies and the people who run them.',
     'Founders, finance brands and B2B companies that want a business-news link they can show investors and customers.', 'Press release'),
    ('yahoo-finance-press-release', 'Yahoo Finance', r'yahoo finance', None,
     'Yahoo Finance is a go-to source for market news and company pages, read by millions of investors every day.',
     'Companies announcing funding, launches, partnerships or results, and anyone who wants a fast, low-cost headline.', 'Press release'),
    ('yahoo-finance-featured-article', 'Yahoo Finance', r'yahoo finance', 370,
     'A featured article on Yahoo Finance sits alongside the site\'s market coverage and stays indexed by Google.',
     'Founders and finance brands who want a story about them rather than a straight announcement.', 'Featured article'),
    ('reuters-feature', 'Reuters', r'^reuters', None,
     'Reuters is one of the oldest international news agencies, and its name carries weight with journalists, investors and regulators.',
     'Companies with news that deserves an international byline, such as funding, expansion or major hires.', 'Press release'),
    ('usa-today-feature-article', 'USA Today', r'^usa today', None,
     'USA Today is one of the largest newspapers in the United States, with a national readership online and in print.',
     'Consumer brands, founders and experts who want a name every American recognises.', 'Featured article'),
    ('msn-feature', 'MSN', r'^msn$', None,
     'MSN brings news from many publishers to the start page of millions of Windows and Edge users.',
     'Brands that want broad consumer reach and a page that ranks well in Bing and Google.', 'Featured article'),
    ('mashable-feature', 'Mashable (Netherlands)', r'mashable', None,
     'Mashable covers technology, culture and digital life, and its Netherlands edition shares the same high domain authority.',
     'Tech, app and lifestyle brands that want a well-known tech masthead at an accessible price.', 'Featured article'),
    ('miami-herald-featured-article', 'Miami Herald', r'miami herald', None,
     'The Miami Herald is South Florida\'s leading newspaper, with a long record of award-winning reporting.',
     'Businesses in Florida and Latin America, and anyone selling to readers in Miami.', 'Featured article'),
    ('all-hip-hop-featured-article', 'AllHipHop', r'all ?hip ?hop', None,
     'AllHipHop has covered rap and hip-hop culture since the early days of music websites.',
     'Artists, labels, producers and music brands releasing new work.', 'Featured article'),
    ('gulf-business-featured-article', 'Gulf Business', r'gulf business', None,
     'Gulf Business is a leading business title across the UAE and the wider Gulf region.',
     'Companies entering or growing in the Gulf, and executives building a regional profile.', 'Featured article'),
    ('conde-nast-traveler-featured-article', 'Condé Nast Traveler', r'cond[eé] nast', 4799,
     'Condé Nast Traveler is a premium travel magazine that shapes where its readers choose to stay and eat.',
     'Hotels, resorts, restaurants and travel brands with a story worth telling.', 'Featured article'),
    ('business-insider-africa-featured-article', 'Business Insider Africa', r'business insider africa', None,
     'Business Insider Africa covers business and tech across the continent under one of the strongest names in business news.',
     'African start-ups, investors and companies doing business in Africa.', 'Featured article'),
    ('venturebeat-featured-article', 'VentureBeat', r'venturebeat', 2850,
     'VentureBeat covers enterprise tech, AI and start-ups, and is widely read by investors and technical buyers.',
     'AI, SaaS and deep-tech companies that want credibility with investors and enterprise buyers.', 'Featured article'),
    ('entrepreneur-editorial-placement', 'Entrepreneur', r'^entrepreneur(\.com)? ?\(', None,
     'Entrepreneur publishes several editions around the world, each read by founders, small-business owners and investors.',
     'Founders and executives who want a respected business masthead. Pick the edition that matches your market.', 'Featured article'),
    ('entrepreneur-uk-editorial-placement', 'Entrepreneur UK', r'entrepreneur \(uk\)', None,
     'Entrepreneur UK is the British edition of the Entrepreneur brand, focused on UK founders and growing businesses.',
     'UK founders and companies entering the UK market.', 'Featured article'),
    ('entrepreneur-india-editorial-placement', 'Entrepreneur India', r'entrepreneur \(india\)', None,
     'Entrepreneur India covers start-ups, funding and leadership across India\'s fast-growing business scene.',
     'Indian start-ups, founders and brands selling into India.', 'Featured article'),
    ('entrepreneur-asia-pacific-editorial-placement', 'Entrepreneur Asia Pacific', r'entrepreneur \(asia pacific\)', None,
     'Entrepreneur Asia Pacific covers founders and businesses across Southeast Asia and the wider region.',
     'Companies growing in Singapore, Southeast Asia and Australia.', 'Featured article'),
    ('entrepreneur-middle-east-editorial-placement', 'Entrepreneur Middle East', r'entrepreneur \(middle east\)', None,
     'Entrepreneur Middle East is the region\'s edition of Entrepreneur, read by founders and investors across the Gulf.',
     'Founders and companies in the UAE, Saudi Arabia and the wider Middle East.', 'Featured article'),
]


def build():
    made = []
    for slug, name, rx, fallback, about, who, kind in PUBS:
        rows = [r for r in CAT if re.search(rx, r['name'], re.I)]
        if slug == 'yahoo-finance-featured-article':
            rows = []  # the catalogue only lists Yahoo press releases; this page is the feature offer
        if slug == 'yahoo-finance-press-release':
            offer = [('Today\'s offer: Yahoo Finance press release', P(150), 'Live in about 3 days, indexed on Google')]
        else:
            offer = []
        if rows:
            kind_rows = [r for r in rows if ('Press Release' if kind == 'Press release' else 'Feature') in r['tags']] or rows
            low = min(kind_rows, key=lambda r: r['price'])
            price_txt = money(low['price'])
            da, dr, tat = low['da'], low['dr'], low['tat']
        else:
            price_txt = P(fallback)
            da = dr = None
            tat = 'Shown when you enquire'
        if offer:
            price_txt = offer[0][1]
        verb = 'Publish your press release on' if kind == 'Press release' else 'Get featured in'
        many = bool(rows) and not offer and len(kind_rows) > 1
        title = f'{verb} {name}: {"From " if many else ""}{price_txt}, Priced Upfront | GrokXSEO'
        desc = f'{kind} on {name} for {price_txt}. You approve the draft first, and if it is not published you get your money back.'
        h1 = f'{verb} {name}'
        lead = f'{E(about)} We write the piece, you approve it, and it goes live on {E(name)} for <strong>{price_txt}</strong>.'
        st = [(price_txt, 'starting price' if (rows and not offer and len(kind_rows) > 1) else 'price, all in'), (kind, 'what you get')]
        if da: st += [(da, 'domain authority'), (dr, 'domain rating')]
        st.append((tat, 'turnaround'))
        body = stats(st)
        body += section('What you get', bullets([
            f'A {kind.lower()} on {E(name)}, written by our team from your brief',
            'Your approval before anything is sent to the publication',
            'A live link you can share and use as "As seen on" proof',
            'Google indexing on almost every listing, and a dofollow link where the listing says so',
            'Your money back if it is not published']))
        body += section('Who it suits', paras(E(who)))
        if rows:
            body += section(f'{name} options and prices', outlets_table(rows, 20, 'Every option we list for this title, with our price.'))
        body += section('How it works', bullets([
            'Tell us what you want to say and send any links or images.',
            'We draft the piece and send it back to you to approve.',
            f'It goes live on {E(name)} within the turnaround shown, and we send you the link.',
            'If it is not published, we refund you.']))
        body += section('Similar titles', cards([
            ('Featured articles', '2,400+ publications with a price beside each one.', '/featured-articles/', 'Browse features'),
            ('Press releases', 'Fast, low-cost announcements on news sites.', '/guaranteed-press-release-distribution-premium-media-marketplace/', 'See press releases'),
            ('Guides', f'How to get featured, step by step.', '/insights/', 'Read the guides')]))
        faqs = [
            (f'Is this a real article on {name}?', f'Yes. It is published on {name}\'s own site, and you get the live link. Some listings carry a sponsored or partner label, and we tell you before you order.'),
            ('Do I need to write anything?', 'No. Send a short brief and we write it. You can ask for changes before it goes live.'),
            ('What if it is not published?', 'You get your money back. You only pay for coverage that goes live.'),
            ('Can it help with Google and AI search?', 'An indexed article on a well-known site helps search engines and AI assistants find and trust information about you. We cannot promise rankings, but it is a strong signal.'),
        ]
        made.append(page(slug, title, desc, h1, lead, body, faqs, [('Services', '/services/')]))
    return made


if __name__ == '__main__':
    print(len(build()), 'publication pages')
