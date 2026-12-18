"""Service, solution and company pages. Copy is our own; prices use P() (sample x1.15) or catalogue rows."""
from engine import CAT, page, outlets_table, stats, section, paras, bullets, cards, money, P, E


def niche(*words):
    w = [x.lower() for x in words]
    return lambda: [r for r in CAT if any(x in (r['niche'] + ' ' + r['name']).lower() for x in w)]


def region(*names):
    return lambda: [r for r in CAT if r['region'].split(',')[-1].strip() in names or r['region'].split(',')[0].strip() in names]


def features():
    return [r for r in CAT if 'Feature' in r['tags']]


def releases():
    return [r for r in CAT if 'Press Release' in r['tags']]


def frm(rows):
    return money(min(r['price'] for r in rows)) if rows else ''


def pkg(rows):
    """rows of (name, price_text, detail) -> cards without links"""
    return '<div class="pg-stats">' + ''.join(
        f'<div class="liquid-glass pg-stat"><div class="pg-small">{E(n)}</div><div class="pg-stat-n">{E(p)}</div><div class="pg-small">{E(d)}</div></div>' for n, p, d in rows) + '</div>'


HOW = bullets(['Tell us what you need and which titles you like.', 'We write the piece and send it for your approval.',
               'It goes live within the turnaround shown, and you get the link.', 'Not published? You get your money back.'])

GENERIC_FAQ = [
    ('Do I need to write anything?', 'No. Send a short brief and we write it. Nothing is published until you approve it.'),
    ('What if it does not go live?', 'You get a full refund. You only pay for coverage that is published.'),
    ('How do I pay?', 'By card, PayPal or bank transfer. The price you see is the price you pay.'),
]

S = []  # (slug, title, desc, h1, lead, body_fn, faqs, crumb)


def add(slug, title, desc, h1, lead, body, faqs=GENERIC_FAQ, crumb=('Services', '/services/')):
    S.append((slug, title, desc, h1, lead, body, faqs, crumb))


# ---------- core offers ----------
add('featured-articles', 'Featured Articles From 2,400+ Publications, Every Price Shown | GrokXSEO',
    'Get a featured article about you in a publication your customers read. 2,400+ publications, each with its price, authority and turnaround.',
    'Featured articles, with the price next to every title',
    'A featured article is a story about you or your business, published on a real news or magazine site. Choose the title, see the price, approve the draft, and it goes live.',
    lambda: stats([(len(features()), 'feature listings'), (frm(features()), 'lowest price'), ('Yes', 'you approve the draft')]) +
    section('What makes a good feature', paras('Pick a title your customers already know, with authority high enough to help your search results. Check whether the listing carries a dofollow link if SEO matters to you, and whether it is labelled sponsored if you need editorial-only coverage, for example for verification.')) +
    section('Top titles', outlets_table(features(), 40, 'The 40 highest-authority features we list. See every one in the full publication list.')) +
    section('How it works', HOW))

add('guaranteed-press-release-distribution-premium-media-marketplace', 'Guaranteed Press Release Distribution From ' + frm(releases()) + ' | GrokXSEO',
    'Publish your press release on named news sites such as Yahoo Finance, AP News and Business Insider. Each site priced upfront, published or refunded.',
    'Press releases on named news sites, published or refunded',
    'Most newswires send your release into a feed and hope someone picks it up. We publish it on the specific sites you choose, and you get each live link.',
    lambda: stats([(len(releases()), 'press release listings'), (frm(releases()), 'from'), ('1 to 5 days', 'typical turnaround')]) +
    section('Why named sites beat a wire blast', paras('You know exactly where your release will appear before you pay. That makes it easy to show "As seen on" logos, link to the coverage, and check that it is indexed on Google.')) +
    section('Press release sites and prices', outlets_table(releases(), 50)) + section('How it works', HOW))

add('guaranteed-media-placements', 'Guaranteed Media Placements, Every Price Published | GrokXSEO',
    'Guaranteed placements on real publications, with the price, authority and turnaround shown before you pay.',
    'Media placements you can count on',
    'Traditional PR sells effort. We sell the result: a named publication, a fixed price and a go-live date. If it does not go live, you get your money back.',
    lambda: stats([(f'{len(CAT):,}', 'listings'), (frm(CAT), 'from'), ('90 days', 'money-back window')]) +
    section('What "guaranteed" means here', bullets(['You choose the publication before you pay.', 'You approve the article before it is sent.', 'If the publication does not run it, we refund you in full.'])) +
    section('Highest-authority titles', outlets_table(CAT, 30)) + section('How it works', HOW))

add('guaranteed-editorial-media-placements', 'Guaranteed Editorial Placements, Not Sponsored | GrokXSEO',
    'Editorial articles without a sponsored label, for credibility, verification and visa evidence. Every price shown upfront.',
    'Editorial coverage without a "sponsored" label',
    'Some uses need coverage that reads as editorial: profile verification, visa evidence and investor due diligence. These listings carry no sponsored tag.',
    lambda: section('Non-sponsored titles', outlets_table([r for r in CAT if not r['sponsored'] and 'Feature' in r['tags']], 40)) +
    section('Good to know', paras('Whether a site labels an article is the publisher\'s decision. Each listing tells you what to expect before you order, and we never present sponsored content as anything else.')) + section('How it works', HOW))

add('strategic-media-inventory', 'Premium Editorial Inventory: Top-Tier Titles | GrokXSEO',
    'Top-tier editorial placements for founders and brands who need big-name recognition. Prices shown for every title.',
    'Top-tier titles for serious recognition',
    'When a single name on your press page needs to do the heavy lifting, these are the titles to look at. All are high-authority, editorial features.',
    lambda: section('Premium titles', outlets_table([r for r in CAT if r['da'] >= 88 and 'Feature' in r['tags'] and r['price'] >= 1500], 40)) + section('How it works', HOW))

add('ai-cited-publications', 'Publications AI Assistants Cite: ' + f'{sum(r["ai"] for r in CAT):,}' + ' Titles | GrokXSEO',
    'See which publications ChatGPT, Gemini, Perplexity and Google AI Overviews are seen to read and quote, with our price for each.',
    'Publications that AI assistants actually quote',
    'AI assistants answer questions by drawing on sites they trust. Being covered on those sites raises the chance your name comes up in their answers.',
    lambda: stats([(f'{sum(r["ai"] for r in CAT):,}', 'AI-cited listings'), (frm([r for r in CAT if r['ai']]), 'from')]) +
    section('AI-cited titles', outlets_table([r for r in CAT if r['ai']], 50)) +
    section('An honest note', paras('No one can promise that an AI tool will mention you. What we can do is place you on sites these tools are seen to read, which is the strongest signal available today.')))

add('ai-visibility-agency', 'AI Visibility: Get Mentioned by ChatGPT, Gemini and Perplexity | GrokXSEO',
    'Help AI assistants find and recommend you by getting covered on the publications they read. Prices shown upfront.',
    'Be the name AI assistants recommend',
    'More buyers now ask ChatGPT or Perplexity before they search Google. Those tools repeat what trusted publications say. We help you get into those publications.',
    lambda: section('How AI visibility works', paras('AI assistants summarise information from sources they consider reliable. Consistent coverage across several of those sources, with your name, what you do and who you serve, makes it far more likely they describe you accurately.')) +
    section('Where to start', bullets(['One or two high-authority features that explain clearly what you do', 'A few press releases on finance and news sites for consistency', 'Pages that are indexed on Google and Bing, which many AI tools rely on'])) +
    section('AI-cited titles', outlets_table([r for r in CAT if r['ai']], 25)) + section('How it works', HOW))

add('dofollow-backlinks-for-seo', f'Dofollow Links for SEO From {frm([r for r in CAT if r["dofollow"]])} | GrokXSEO',
    'Dofollow links from real, indexed news sites, each with its authority and price. Built for SEO teams and agencies.',
    'Dofollow links your SEO plan can rely on',
    'A dofollow link from an indexed news site is one of the clearest signals of trust a search engine sees. Every listing below carries one.',
    lambda: stats([(f'{sum(r["dofollow"] for r in CAT):,}', 'dofollow listings'), (frm([r for r in CAT if r['dofollow']]), 'from')]) +
    section('Dofollow titles by authority', outlets_table([r for r in CAT if r['dofollow']], 50)) +
    section('Tips', bullets(['Mix a few high-authority links with relevant niche sites.', 'Keep anchor text natural, usually your brand name.', 'Check indexing a week or two after go-live.'])))

add('press-coverage-in-24-hours', 'Press Coverage in 24 Hours: Live Tomorrow | GrokXSEO',
    'Need coverage fast? These publications go live within about a day of approval. Every price shown.',
    'Coverage that can be live tomorrow',
    'Launch tomorrow, a meeting on Friday, a page that needs proof now. These titles publish within roughly one day of your approval.',
    lambda: section('Fastest titles', outlets_table([r for r in CAT if r['tat_days'] and r['tat_days'] <= 1], 50)) +
    section('How to make it fast', bullets(['Send the brief and any images in one go.', 'Approve the draft quickly; the clock starts at approval.', 'Pick a listing marked 1 day.'])))

add('google-news-indexed-package', 'Google News Packages: 3, 10 or 30 Sites | GrokXSEO',
    f'Fill your branded search with Google News indexed articles. Packages of 3, 10 or 30 sites from {P(597)}.',
    'Fill page one of Google with articles about you',
    'When someone searches your name, the first page decides what they think. These packages place articles on Google News indexed sites so that page shows coverage you control.',
    lambda: pkg([('Starter · 3 sites', P(597), 'Live in about 5 days'), ('Growth · 10 sites', P(1750), 'Live in about 5 days'), ('Authority · 30 sites', P(4500), 'Live in about 5 days')]) +
    section('What is included', bullets(['Placements on Google News indexed sites', 'Your brand and keywords in each headline', 'Every live link plus a short completion report', f'Optional writing at {P(20)} per article if you do not have your own'])) +
    section('Choose a package', cards([('3 sites', 'A quick start for a new brand or founder.', '/google-news-3-sites/', P(597)),
                                        ('10 sites', 'Enough to fill most of page one.', '/google-news-10-sites/', P(1750)),
                                        ('30 sites', 'For brands pushing down old or negative results.', '/google-news-30-sites/', P(4500))])))
for n, sp, who in [(3, 597, 'founders and new brands who need a few credible results quickly'), (10, 1750, 'businesses that want to fill most of page one for their name'),
                   (30, 4500, 'brands that need to push older or unwanted results down')]:
    add(f'google-news-{n}-sites', f'Google News Package, {n} Sites: {P(sp)} | GrokXSEO',
        f'{n} articles on Google News indexed sites for {P(sp)}, with your brand in each headline.',
        f'{n} Google News placements for {P(sp)}',
        f'This package suits {who}. You supply the articles, or we write them for {P(20)} each.',
        (lambda n=n, sp=sp: pkg([(f'{n} sites', P(sp), 'Live in about 5 days')]) +
         section('What you get', bullets([f'{n} placements on Google News indexed sites', 'Your brand and keywords in every headline', 'All live links and a completion report'])) +
         section('Compare packages', paras('See all three sizes on the <a href="/google-news-indexed-package/" style="text-decoration:underline">Google News packages</a> page.'))),
        crumb=('Google News packages', '/google-news-indexed-package/'))

add('fill-googles-front-page', 'Fill Google\'s Front Page With Coverage You Control | GrokXSEO',
    'Take control of what people see when they search your name, using articles on indexed news sites.',
    'Decide what page one says about you',
    'Customers, investors and employers all search your name. Filling those results with accurate, positive coverage is one of the most effective things you can do for your reputation.',
    lambda: section('Who it is for', cards([('Founders', 'Own the results for your own name.', '/fill-googles-front-page/founders/', 'For founders'),
                                            ('Reputation work', 'Push older or unfair results down.', '/fill-googles-front-page/reputation-management/', 'For reputation'),
                                            ('Agencies', 'Deliver page-one coverage for clients, white-label.', '/fill-googles-front-page/agencies/', 'For agencies')])) +
    section('Packages', paras(f'Most clients start with a Google News package: 3 sites for {P(597)}, 10 for {P(1750)} or 30 for {P(4500)}. <a href="/google-news-indexed-package/" style="text-decoration:underline">Compare packages</a>.')))
for sub, h1, lead in [('founders', 'Own what Google says about you', 'As a founder, your name is part of the product. When investors, hires and customers look you up, the results should tell your story.'),
                      ('reputation-management', 'Fill your branded search with coverage you choose', 'Unfair or outdated results lose their power when page one is full of accurate, recent coverage. This is the steady, legal way to change what people see.'),
                      ('agencies', 'White-label page-one coverage for your clients', 'Offer your clients branded-search clean-up without building the publisher network yourself. We deliver, you stay the face of the work.')]:
    add(f'fill-googles-front-page/{sub}', h1 + ' | GrokXSEO', lead[:155], h1, lead,
        lambda: pkg([('3 sites', P(597), 'Starter'), ('10 sites', P(1750), 'Most chosen'), ('30 sites', P(4500), 'Full coverage')]) + section('How it works', HOW),
        crumb=('Fill Google\'s front page', '/fill-googles-front-page/'))

add('article-writing-service', f'Article Writing Service From {P(19)} per Article | GrokXSEO',
    f'SEO articles from {P(19)}, researched features from {P(50)} and listicles from {P(100)}. Written for publication.',
    'Articles written for publication',
    'Have a placement but no article? We write it. Choose the depth that suits the job.',
    lambda: pkg([('SEO article', P(19), 'Clean, keyword-aware, one revision'), ('Researched article', P(50), 'Journalistic feature, two revisions'), ('Listicle', P(100), 'Researched "Top 10" style piece')]) +
    section('What we need from you', bullets(['Your website and what you want readers to do', 'Key facts, quotes or figures', 'Any keywords or links you need included'])))

add('magazine-print', f'Magazine Print: Full Pages From {P(2999)} | GrokXSEO',
    f'Full pages, spreads and front covers in print magazines. Full pages from {P(2999)}, covers from {P(28999)}.',
    'A page people can hold',
    'Print is the placement you can put on a desk in front of an investor or a buyer. We book full pages, spreads and covers in regional, national and Middle East titles.',
    lambda: pkg([('Full pages', 'from ' + P(2999), 'US, Middle East and India titles'), ('Regional luxury titles', 'from ' + P(5999), 'City magazines, runs of 25,000 to 60,000'),
                 ('National titles', 'from ' + P(10999), 'Full pages in well-known mastheads'), ('Front covers', 'from ' + P(28999), 'Including Middle East covers')]) +
    section('Good to know', bullets(['Print pages are advertising: you supply or approve the artwork.', 'We get written confirmation from the publisher before taking any payment.', 'Most titles need one to two months from booking to sale.'])) +
    section('Ask about a title', paras('Tell us the magazine or the market and we will send the format, date and fixed price.')))

# ---------- sectors ----------
for slug, h1, lead, fn, extra in [
    ('music-pr', 'Music PR that makes release day loud', 'A new single deserves more than a post on your own socials. Coverage on music and culture sites gives fans, playlists and bookers something to find.', niche('music', 'hip hop', 'entertainment'), 'Artists, labels, managers and producers.'),
    ('beauty-fashion-pr', 'Beauty and fashion PR, published or free', 'Shoppers judge a brand in seconds. Coverage in the titles they read makes that first impression for you.', niche('fashion', 'beauty'), 'Beauty, fashion and lifestyle brands.'),
    ('health-wellness-pr', 'Health and wellness PR in titles people trust', 'In health, credibility is everything. Editorial coverage on trusted lifestyle and wellness sites helps people believe you are real.', niche('wellness', 'health'), 'Clinics, supplements, fitness and wellbeing brands (no unproven medical claims).'),
    ('crypto-web3-pr', 'Crypto and Web3 PR where the market reads', 'Crypto audiences check everything. Being covered on finance and tech sites they read is how a project earns trust.', niche('crypto', 'finance', 'technology'), 'Tokens, exchanges, wallets and Web3 start-ups.'),
    ('fintech-pr', 'Fintech PR in finance and business titles', 'Fintech buyers and investors look for proof. Coverage in finance and business media gives it to them.', niche('finance', 'business'), 'Payments, lending, banking and crypto companies.'),
    ('litigation-pr', 'Litigation PR: your side of the story, on record', 'When a dispute becomes public, a clear, factual account in respected titles matters. We place it, with your lawyers approving every word.', niche('news', 'business'), 'Companies and individuals in disputes, working alongside their legal team.'),
    ('lawyer-pr', 'PR for lawyers and law firms', 'Clients research a lawyer before they call. A byline or profile in a respected title gives them a reason to call you.', niche('business', 'news'), 'Solicitors, barristers, law firms and legal tech.'),
    ('government-diplomatic-pr', 'Government and diplomatic PR', 'Delegations, officials and partners will read about you before they meet you. Make sure what they find is accurate and current.', niche('news', 'business'), 'Public bodies, trade missions and organisations working with governments.'),
    ('tiktok-verification-press-coverage', 'Press coverage for social media verification', 'Verification teams look for coverage in recognised news sources. We place editorial articles that fit that requirement, with no guarantee of the platform\'s decision.', lambda: [r for r in CAT if not r['sponsored'] and 'Feature' in r['tags']], 'Creators, public figures and brands applying for verification.'),
]:
    rows_fn = fn
    add(slug, h1 + ' | GrokXSEO', lead[:155], h1, lead,
        (lambda rows_fn=rows_fn, extra=extra: stats([(len(rows_fn()), 'relevant listings'), (frm(rows_fn()), 'from')]) +
         section('Who it is for', paras(E(extra))) + section('Relevant titles', outlets_table(rows_fn(), 40)) + section('How it works', HOW)))

add('international-expansion-pr', f'International Expansion PR From {P(950)} | GrokXSEO',
    'Get covered before you enter a new market, so partners and investors find you when they look you up.',
    'They will look you up before they meet you',
    'Entering a new market, meeting a distributor or pitching an investor abroad? Coverage in titles they recognise does the introduction for you.',
    lambda: pkg([('Fast brief · 3 placements', P(950), 'Live in about 5 days'), ('Briefing · 3 features, DA 90+', P(1950), 'Live in about 7 days'),
                 ('Delegation · 5 features, DA 90+', P(4750), 'Live in about 14 days'), ('Market entry · 8 features, two markets', P(11500), 'Live in about 30 days')]) +
    section('How it works', HOW))

add('guaranteed-pr-services-for-startups-founders-vcs', f'PR for Start-ups and Founders From {P(3999)} | GrokXSEO',
    'Bundled features for founders and start-ups who want credibility with investors, hires and customers.',
    'Start-up PR without a retainer',
    'Agencies charge every month to try. These bundles are fixed price, and you only pay for coverage that goes live.',
    lambda: pkg([('Starter bundle', P(3999), 'Business and founder titles'), ('Growth bundle', P(7500), 'Adds national titles'), ('Authority bundle', P(13000), 'Top-tier mastheads')]) +
    section('Build your own', paras('Prefer to pick titles one by one? Every publication has its own price in the <a href="/#publications" style="text-decoration:underline">full list</a>.')) + section('How it works', HOW))

add('haro-pitching', f'Expert Pitching and Ongoing PR From {P(2500)} a Month | GrokXSEO',
    'Ongoing pitching to journalists looking for expert sources, plus guaranteed placements each month.',
    'Get quoted by journalists',
    'Journalists look for experts every day. We monitor requests, pitch you where you fit and add guaranteed placements so there is always something live.',
    lambda: pkg([('Monthly programme', 'from ' + P(2500), 'Pitching, ghostwriting and placements'), ('Managed authority', 'from ' + P(5000), 'Full programme with strategy')]) +
    section('What you get', bullets(['Monitoring of journalist source requests', 'Pitches written in your voice', 'Guaranteed placements alongside earned quotes'])))

# ---------- reputation ----------
add('google-link-removal', f'Remove a Page From Google: From {P(1500)} | GrokXSEO',
    'Have an unwanted article or page removed from Google search results or from the publisher, priced per link.',
    'Remove an unwanted page from Google',
    'Old articles, unfair coverage and leaked pages follow your name. Depending on the case we either get the page de-indexed from Google or removed at the source.',
    lambda: pkg([('Google de-indexing', P(7500), 'Page drops out of Google results'), ('Full removal', P(10500), 'Removed at the source where possible'), ('Smaller cases', 'from ' + P(1500), 'Quoted after review')]) +
    section('How it works', bullets(['Send us the link. We review it and tell you honestly what is possible.', 'You get a fixed quote before any work starts.', 'We work with the publisher, Google or both, and update you as it moves.'])),
    faqs=[('Can every page be removed?', 'No. Removal depends on the publisher, the content and the law. We tell you what is realistic before you pay.'),
          ('Is this legal?', 'Yes. We use publisher requests, legal routes and Google\'s own processes, never hacking or fake claims.')] + GENERIC_FAQ[2:])
for slug, h1, lead in [('remove-negative-google-reviews', 'Remove unfair reviews from Google, Trustpilot and Glassdoor', 'Fake, abusive or off-topic reviews break platform rules. We report them through the proper channels and follow up until there is a decision.'),
                       ('remove-defamatory-article-online', 'Remove a defamatory article', 'If an article about you is false and damaging, it can often be corrected or taken down. We assess the case and work with the publisher and, where needed, lawyers.'),
                       ('remove-news-article-from-google', 'Remove a news article from Google', 'An old or inaccurate news story can dominate your search results for years. We look at updating, de-indexing or removing it.'),
                       ('online-reputation-management', 'Online reputation management', 'Reputation work has two halves: dealing with what is wrong, and filling the gap with what is right. We do both.')]:
    add(slug, h1 + ' | GrokXSEO', lead[:155], h1, lead,
        lambda: section('How it works', bullets(['Send us the link and a short explanation.', 'We review it within one business day and tell you honestly what is possible.', 'You get a fixed quote before any work starts.'])) +
        section('Fill the space', paras(f'Removal works best alongside positive coverage. Our <a href="/google-news-indexed-package/" style="text-decoration:underline">Google News packages</a> start at {P(597)}.')),
        faqs=[('Can you guarantee removal?', 'Not every case can be removed, so we only quote once we have reviewed it.'), ('Is it confidential?', 'Yes. We do not publish client names or cases.')])

# ---------- visa ----------
add('eb1a-o1-visa-media-coverage', 'EB-1A and O-1 Visa Media Coverage | GrokXSEO',
    'Published material about you in recognised media, for EB-1A, O-1 and EB-2 NIW evidence. Every title priced upfront.',
    'Media coverage for EB-1A and O-1 evidence',
    'One of the criteria for these visas is published material about you in professional or major media. We place articles about your work in recognised titles.',
    lambda: section('Choose your field', cards([('Researchers and scientists', 'Coverage of your research and its impact.', '/eb1a-o1-visa-media-coverage/researchers-scientists/', 'Read more'),
                                               ('Software engineers', 'Coverage of what you built and who uses it.', '/eb1a-o1-visa-media-coverage/software-engineers/', 'Read more'),
                                               ('Founders and executives', 'Coverage of your company and leadership.', '/eb1a-o1-visa-media-coverage/founders-executives/', 'Read more')])) +
    section('Non-sponsored features', outlets_table([r for r in CAT if not r['sponsored'] and 'Feature' in r['tags']], 30)) +
    section('Important', paras('We are not lawyers and cannot advise on your petition. Share the plan with your immigration attorney before ordering.')),
    faqs=[('Will this get my visa approved?', 'No one can promise that. Coverage is one piece of evidence, and your attorney decides how to use it.'),
          ('Is the coverage about me?', 'Yes. The articles focus on you and your work, which is what this criterion asks for.')] + GENERIC_FAQ[:1])
for sub, who in [('researchers-scientists', 'researchers and scientists'), ('software-engineers', 'software engineers'), ('founders-executives', 'founders and executives')]:
    add(f'eb1a-o1-visa-media-coverage/{sub}', f'EB-1A and O-1 Media Coverage for {who.title()} | GrokXSEO',
        f'Published material about {who}, in recognised titles, for EB-1A and O-1 evidence.',
        f'Visa media coverage for {who}',
        f'We write about your work as {who} and place it in recognised titles, so your attorney has published material to cite.',
        lambda: section('How it works', HOW) + section('Important', paras('We are not lawyers. Please check the plan with your immigration attorney.')),
        crumb=('EB-1A / O-1 coverage', '/eb1a-o1-visa-media-coverage/'))

# ---------- agencies and partners ----------
add('agency-partners', 'White-Label PR for Agencies | GrokXSEO',
    'Resell guaranteed placements under your own brand. Agency pricing on request.',
    'White-label placements for agencies',
    'Your clients ask for coverage. Instead of saying no, deliver it under your own name while we handle the publishers.',
    lambda: section('What you get', bullets(['No GrokXSEO branding on anything your client sees', 'The full catalogue with prices', 'Volume pricing once you order regularly'])) + section('How it works', HOW),
    faqs=[('Is there a minimum order?', 'No. Order one placement or many. Talk to us about volume pricing.')] + GENERIC_FAQ[2:])
add('digital-pr-partner-program', 'Partner Programme: Refer or Resell | GrokXSEO',
    'Refer clients or resell placements and earn on every order.', 'Partner with us',
    'If your clients need coverage, you can refer them to us or resell our placements under your own brand.',
    lambda: section('Two ways to partner', bullets(['<strong>Refer:</strong> send clients our way and we agree a referral fee per order.', '<strong>Resell:</strong> white-label placements under your brand. <a href="/agency-partners/" style="text-decoration:underline">See agency details</a>.'])))
for slug, city, regs in [('digital-pr-agency-usa', 'the USA', ('United States', 'USA')), ('digital-pr-agency-new-york', 'New York', ('New York',)),
                         ('digital-pr-agency-london', 'London', ('United Kingdom', 'London')), ('digital-pr-london', 'London', ('London', 'United Kingdom')),
                         ('digital-pr-agency-dubai', 'Dubai and the UAE', ('UAE', 'United Arab Emirates')), ('digital-pr-agency-singapore', 'Singapore', ('Singapore', 'Asia Pacific', 'Global'))]:
    add(slug, f'Digital PR Agency for {city}: Every Price Published | GrokXSEO',
        f'Guaranteed placements for businesses in {city}, with the publication and price shown before you pay.',
        f'A digital PR agency for {city}, without the retainer',
        f'Choose the title, see the price, approve the article. Coverage for businesses in {city}, published or refunded.',
        (lambda regs=regs: section('Titles to consider', outlets_table(region(*regs)(), 30)) + section('How it works', HOW)))

# ---------- offers ----------
add('new-year-offer', 'Press Release Offers: Low-Cost Placements | GrokXSEO',
    'Our lowest-priced press release and guest article placements, each with its authority and turnaround.',
    'Low-cost placements to start with',
    f'Want to try a placement without a big spend? Start with a Yahoo Finance press release at {P(150)}, or pick from the lowest-priced titles below.',
    lambda: section('Lowest-priced titles', outlets_table(sorted(releases(), key=lambda r: r['price'])[:40], 40)))
add('fintech-digital-pr', 'Fintech Digital PR: Finance Titles, Priced | GrokXSEO',
    'Placements for payments, lending and crypto companies in the finance titles their customers read.',
    'Digital PR for fintech companies',
    'Regulators, partners and customers all check a fintech before they trust it. Coverage in finance media answers that check.',
    lambda: section('Finance and business titles', outlets_table(niche('finance')(), 30)) + section('More detail', paras('See our <a href="/fintech-pr/" style="text-decoration:underline">fintech PR</a> page for sector advice.')))

# ---------- company ----------
add('about', 'About GrokXSEO | Press Coverage, Priced Upfront', 'GrokXSEO places press releases and featured articles on real news sites, with every price shown before you pay.',
    'About GrokXSEO', 'We help founders, brands and agencies get published on real news sites, with the price on the page and a refund if it does not go live.',
    lambda: section('How we work', bullets(['Every publication is listed with its price, authority and turnaround.', 'You approve every word before it is published.', 'If it is not published, you get your money back.'])) +
    section('Talk to us', paras('WhatsApp <a href="https://wa.me/447311127725" style="text-decoration:underline">+44 7311 127725</a> or email <a href="mailto:Infosaqlainseo@gmail.com" style="text-decoration:underline">Infosaqlainseo@gmail.com</a>.')),
    faqs=(), crumb=None)
add('contact', 'Contact GrokXSEO: WhatsApp or Email', 'Message GrokXSEO on WhatsApp or by email. A real person replies with titles, prices and dates.',
    'Get in touch', 'Tell us what you want to publish. A real person replies with titles, prices and dates.',
    lambda: section('Fastest: WhatsApp', paras('<a class="btn btn-gold" href="https://wa.me/447311127725" target="_blank" rel="noopener">Message +44 7311 127725</a>')) +
    section('Email', paras('<a href="mailto:Infosaqlainseo@gmail.com" style="text-decoration:underline">Infosaqlainseo@gmail.com</a>')) +
    section('What to include', bullets(['Your website', 'The publications or type of coverage you want', 'When you need it live'])), faqs=(), crumb=None)
add('editorial-guidelines', 'Editorial Guidelines: What Publications Accept | GrokXSEO',
    'What publications will and will not accept, so your article goes live first time.', 'Editorial guidelines',
    'Publishers set their own rules. These are the ones that apply almost everywhere.',
    lambda: section('Usually accepted', bullets(['Company news, launches, funding and hires', 'Founder and expert profiles', 'Thought leadership with a clear point of view'])) +
    section('Not accepted', bullets(['Adult content, gambling and get-rich-quick schemes', 'Unproven medical or financial claims', 'Defamatory, misleading or illegal material'])) +
    section('Style', bullets(['Write for the reader, not the search engine', 'Back up claims with facts or sources', 'Keep links relevant and few'])), faqs=())


def build():
    made = []
    for s in S:
        if s is None:
            continue
        slug, title, desc, h1, lead, body, faqs, crumb = s
        made.append(page(slug, title, desc, h1, lead, body(), list(faqs), [crumb] if crumb else []))
    # services hub
    groups = [('Core services', ['featured-articles', 'guaranteed-press-release-distribution-premium-media-marketplace', 'google-news-indexed-package', 'dofollow-backlinks-for-seo', 'ai-visibility-agency', 'ai-cited-publications', 'press-coverage-in-24-hours', 'article-writing-service', 'magazine-print', 'guaranteed-media-placements', 'guaranteed-editorial-media-placements', 'strategic-media-inventory', 'new-year-offer']),
              ('By sector', ['music-pr', 'beauty-fashion-pr', 'health-wellness-pr', 'crypto-web3-pr', 'fintech-pr', 'litigation-pr', 'lawyer-pr', 'government-diplomatic-pr', 'international-expansion-pr', 'guaranteed-pr-services-for-startups-founders-vcs', 'tiktok-verification-press-coverage', 'eb1a-o1-visa-media-coverage', 'haro-pitching']),
              ('Reputation', ['fill-googles-front-page', 'google-link-removal', 'remove-negative-google-reviews', 'remove-defamatory-article-online', 'remove-news-article-from-google', 'online-reputation-management']),
              ('Publications', ['yahoo-finance-press-release', 'yahoo-finance-featured-article', 'usa-today-feature-article', 'reuters-feature', 'business-insider-feature', 'msn-feature', 'mashable-feature', 'miami-herald-featured-article', 'all-hip-hop-featured-article', 'gulf-business-featured-article', 'conde-nast-traveler-featured-article', 'business-insider-africa-featured-article', 'venturebeat-featured-article', 'entrepreneur-editorial-placement']),
              ('Agencies and locations', ['agency-partners', 'digital-pr-partner-program', 'digital-pr-agency-usa', 'digital-pr-agency-new-york', 'digital-pr-agency-london', 'digital-pr-agency-dubai', 'digital-pr-agency-singapore'])]
    import re, os
    from engine import OUT

    def label(slug):
        t = open(os.path.join(OUT, slug, 'index.html')).read()
        h = re.search(r'<h1>(.*?)</h1>', t).group(1)
        return h
    body = ''.join(section(g, cards([(label(s), '', f'/{s}/', 'Open') for s in sl])) for g, sl in groups)
    made.append(page('services', 'Services: Press Releases, Features, Reputation and More | GrokXSEO',
                     'Every GrokXSEO service: press releases, featured articles, Google News packages, reputation work, visa coverage and more.',
                     'Everything we do', 'Pick a service to see how it works and what it costs.', body))
    return made


if __name__ == '__main__':
    print(len(build()), 'service pages')
