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

# Our own notes per title, so each page says something specific about that publication.
NOTES = {
    'business-insider-feature': ('Before you order', ['The press release option appears in the markets and press release area of the site, next to stock data, not in the main newsroom.', 'It suits funding, product and partnership news more than opinion pieces.', 'If you need a story written about you rather than an announcement, the contributor content listing is the closer fit, at a much higher price.', 'Business Insider has regional editions, such as Africa, Spain and Poland, each priced separately in our catalogue.']),
    'yahoo-finance-press-release': ('Before you order', ['Your release reaches Yahoo Finance through a newswire partner, so it is published as a press release with the wire named.', 'Listed companies may also see the release on their ticker page.', 'It is the quickest way to put dated, citable news on a finance site investors use, and it is often live within days.', 'For a story about you rather than an announcement, see the Yahoo Finance featured article instead.']),
    'yahoo-finance-featured-article': ('Before you order', ['A featured article reads as a story, not a release, which makes it better for profiles, founder stories and explainers.', 'It reaches Yahoo Finance through a partner publication whose articles the site carries, so the partner\'s name appears with it.', 'Allow more time than for a press release, because the piece goes through the partner\'s editors first.', 'We confirm the route and timing with you before you pay.']),
    'reuters-feature': ('Before you order', ['Reuters listings in our catalogue are press release placements carried on Reuters pages, not stories by Reuters journalists.', 'They suit international announcements: funding rounds, expansion into new markets and senior appointments.', 'Keep the release factual and free of marketing language, as heavily promotional copy is often edited or refused.', 'Ask us which listing fits your news, as options differ in format and link type.']),
    'usa-today-feature-article': ('Before you order', ['USA Today options range from a single feature to a place in a ranked "top" list, each priced separately.', 'Features suit consumer brands, founders with a broad story and experts with useful advice for general readers.', 'Ranked list placements are clearly list content, which some buyers prefer to avoid for verification or visa evidence.', 'Turnaround is longer than for press releases, so plan around your launch date.']),
    'msn-feature': ('Before you order', ['MSN mostly republishes articles from partner publishers, so a placement usually appears under a partner\'s name on MSN.', 'It is a good fit for consumer reach, because MSN is the default news feed for many Windows and Edge users.', 'Pages on MSN often rank well in Bing, which also supplies Yahoo search results.', 'We tell you which partner publication your article will come from before you order.']),
    'mashable-feature': ('Before you order', ['The listing is for the Netherlands edition, which publishes in Dutch.', 'We can write in English and have it translated, or you can send Dutch copy.', 'It works well for apps, gadgets, games and digital services with a European audience.', 'There is also a list format option if you want to appear among several products.']),
    'miami-herald-featured-article': ('Before you order', ['The Miami Herald is part of the McClatchy group of US local newspapers.', 'Local angles work best: a business, event, opening or person connected to South Florida.', 'It is also read across Latin America, which helps brands selling into the region.', 'If you only need an announcement, our McClatchy press release package covers several of the group\'s papers at a lower price.']),
    'all-hip-hop-featured-article': ('Before you order', ['Stories should be about music and culture: a release, a tour, a video, a label signing or an artist profile.', 'Send streaming links, a short bio and press photos with your brief.', 'Time it to your release date so readers can listen straight away.', 'Our music PR page lists other music and culture titles if you want to build a wider campaign.']),
    'gulf-business-featured-article': ('Before you order', ['Gulf Business suits companies active in the UAE, Saudi Arabia and the wider Gulf.', 'Regional angles work best: a launch in Dubai, a Saudi partnership or a Gulf expansion plan.', 'Executive profiles and interviews are a natural format for this title.', 'For a wider push, combine it with our Middle East titles.']),
    'conde-nast-traveler-featured-article': ('Before you order', ['This is a premium placement, priced well above most titles, and the editorial bar is high.', 'It suits hotels, resorts, restaurants and travel experiences with strong photography and a real story.', 'Expect a longer lead time and more editorial input on the final piece.', 'We confirm availability and the exact format before you pay.']),
    'business-insider-africa-featured-article': ('Before you order', ['Business Insider Africa covers business, tech and policy across the continent, with a strong following in Nigeria, Kenya, Ghana and South Africa.', 'It suits African start-ups, investors and companies entering African markets.', 'Funding rounds, product launches and founder profiles are the most common angles.', 'It is also a popular choice for visa applicants from Africa who need recognised coverage.']),
    'venturebeat-featured-article': ('Before you order', ['VentureBeat is read by technical buyers and investors in enterprise software and AI.', 'Stories need substance: product details, customer results or a clear point of view on the market.', 'Purely promotional copy is unlikely to be accepted.', 'We confirm availability and timing before you pay, as slots are limited.']),
    'entrepreneur-editorial-placement': ('Choosing an edition', ['Entrepreneur.com is the US edition and the best known.', 'Regional editions for the UK, Middle East, India and Asia Pacific have their own editors and readers.', 'Choose the edition where your customers and investors are. A strong piece in the right regional edition often beats a weaker one in the US edition.', 'Every edition we list is in the table below with its own price.']),
    'entrepreneur-uk-editorial-placement': ('Before you order', ['Entrepreneur UK is read by British founders and small-business owners.', 'Angles that mention UK customers, UK funding or a UK launch fit best.', 'It works well for companies entering the UK that want a recognised local name.', 'See the main Entrepreneur page to compare editions.']),
    'entrepreneur-india-editorial-placement': ('Before you order', ['Entrepreneur India covers one of the largest start-up markets in the world.', 'It suits Indian founders, Indian start-ups raising money and international brands entering India.', 'Funding, growth stories and founder journeys are the usual formats.', 'There are two listings at different prices, which differ in format and placement.']),
    'entrepreneur-asia-pacific-editorial-placement': ('Before you order', ['Entrepreneur Asia Pacific focuses on Singapore, Southeast Asia and the wider region.', 'It suits regional headquarters, start-ups expanding across Southeast Asia and Australian companies with Asian ambitions.', 'Regional angles work better than global announcements.', 'See the main Entrepreneur page to compare editions.']),
    'entrepreneur-middle-east-editorial-placement': ('Before you order', ['Entrepreneur Middle East is read by founders, investors and executives across the Gulf.', 'It suits companies in the UAE and Saudi Arabia, and international brands opening in the region.', 'Executive profiles and growth stories are common formats.', 'We also list Entrepreneur Al Arabiya if you want Arabic-language coverage.']),
}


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
        lead = f'{E(about)} Our writers draft it, you sign it off, and it is published on {E(name)} for <strong>{price_txt}</strong>.'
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
        nh, nb = NOTES[slug]
        body += section(nh, bullets([E(x) for x in nb]))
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
