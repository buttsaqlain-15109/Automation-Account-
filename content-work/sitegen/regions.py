"""Region pages: one per sample region slug, built from the outlets the catalogue lists for that place."""
import statistics
from engine import CAT, page, outlets_table, stats, section, paras, bullets, cards, money, pick, E

STATES = ['California', 'New York', 'Florida', 'Colorado', 'Pennsylvania', 'Arizona', 'Ohio', 'Wisconsin', 'Michigan', 'Illinois',
          'Texas', 'North Carolina', 'Massachusetts', 'Virginia', 'New Jersey', 'Nebraska', 'South Carolina', 'Indiana', 'Iowa',
          'Washington State', 'Tennessee', 'Georgia', 'Louisiana', 'Minnesota', 'Montana', 'Oregon', 'Vermont', 'Oklahoma', 'Alabama',
          'Kansas', 'Idaho', 'Kentucky', 'Missouri', 'Nevada', 'Mississippi', 'New Mexico', 'South Dakota', 'Maryland', 'Washington DC',
          'Delaware', 'Utah', 'Connecticut', 'New Hampshire', 'North Dakota', 'Rhode Island', 'Wyoming']

EUROPE = {'France', 'Spain', 'Italy', 'Germany', 'Netherlands', 'Ireland', 'Bulgaria', 'Austria', 'Ukraine', 'Romania', 'Poland',
          'Switzerland', 'Belgium', 'Greece', 'Europe', 'Portugal', 'Sweden', 'Denmark', 'Norway', 'Finland', 'Czech Republic', 'Hungary',
          'Croatia', 'Serbia', 'Slovakia', 'Slovenia', 'Lithuania', 'Latvia', 'Estonia', 'Cyprus', 'Malta', 'Luxembourg', 'Iceland'}
MIDDLE_EAST = {'UAE', 'United Arab Emirates', 'Saudi Arabia', 'Qatar', 'Kuwait', 'Bahrain', 'Oman', 'Israel', 'Jordan', 'Lebanon', 'Egypt', 'Middle East'}
AFRICA = {'Africa', 'Kenya', 'Nigeria', 'South Africa', 'Ghana', 'Egypt', 'Morocco', 'Uganda', 'Tanzania', 'Rwanda', 'Ethiopia'}


def last(r):
    return r['region'].split(',')[-1].strip()


def first(r):
    return r['region'].split(',')[0].strip()


def state_rows(st):
    names = {st}
    if st == 'Washington State':
        names.add('Washington')
    return [r for r in CAT if ',' in r['region'] and first(r) in names and last(r) in ('United States', 'USA')]


REGIONS = {
    'us-digital-pr': ('the US', 'United States', lambda: [r for r in CAT if last(r) in ('United States', 'USA')]),
    'uk-digital-pr': ('the UK', 'United Kingdom', lambda: [r for r in CAT if last(r) in ('United Kingdom', 'UK')]),
    'australia-digital-pr': ('Australia', 'Australia', lambda: [r for r in CAT if last(r) == 'Australia']),
    'canada-digital-pr': ('Canada', 'Canada', lambda: [r for r in CAT if last(r) == 'Canada']),
    'india-digital-pr': ('India', 'India', lambda: [r for r in CAT if last(r) == 'India']),
    'middle-east-digital-pr': ('the Middle East', 'Middle East', lambda: [r for r in CAT if last(r) in MIDDLE_EAST]),
    'dubai-digital-pr': ('Dubai and the UAE', 'UAE', lambda: [r for r in CAT if last(r) in ('UAE', 'United Arab Emirates')]),
    'europe-digital-pr': ('Europe', 'Europe', lambda: [r for r in CAT if last(r) in EUROPE]),
    'africa-digital-pr': ('Africa', 'Africa', lambda: [r for r in CAT if last(r) in AFRICA]),
    'mexico-digital-pr': ('Mexico', 'Mexico', lambda: [r for r in CAT if last(r) == 'Mexico']),
    'global-digital-pr': ('a global audience', 'Global', lambda: [r for r in CAT if last(r) == 'Global']),
}
NO_LOCAL = {'china': 'China', 'japan': 'Japan', 'hong-kong': 'Hong Kong', 'singapore': 'Singapore', 'philippines': 'the Philippines',
            'new-zealand': 'New Zealand', 'brazil': 'Brazil', 'colombia': 'Colombia'}
for k, v in NO_LOCAL.items():
    REGIONS[f'{k}-digital-pr'] = (v, v, (lambda v=v: [r for r in CAT if v.replace('the ', '') in r['region']]))
for st in STATES:
    slug = st.lower().replace(' ', '-') + '-digital-pr'
    REGIONS[slug] = (st, st, (lambda st=st: state_rows(st)))

GLOBAL_TOP = sorted([r for r in CAT if last(r) == 'Global' or last(r) in ('United States', 'USA')], key=lambda r: (-r['da'], r['price']))


def is_state(slug):
    return slug.replace('-digital-pr', '').replace('-', ' ').title().replace('Dc', 'DC') in STATES


def build():
    made = []
    for slug, (place, short, fn) in REGIONS.items():
        rows = fn()
        state = is_state(slug)
        n = len(rows)
        u = len({r['name'] for r in rows})  # distinct publications; n counts listings
        if n:
            prices = sorted(r['price'] for r in rows)
            cheapest = min(rows, key=lambda r: r['price'])
            top = max(rows, key=lambda r: (r['da'], -r['price']))
            dof = sum(r['dofollow'] for r in rows)
            days = [r['tat_days'] for r in rows if r['tat_days']]
            med = int(statistics.median(days)) if days else None
            names = ', '.join(list(dict.fromkeys(r['name'] for r in sorted(rows, key=lambda r: -r['da'])))[:4])
            title = f'{short} Digital PR: {u:,} Local Outlet{"s" if u != 1 else ""} From {money(prices[0])} | GrokXSEO'
            desc = f'Get featured in {u:,} publication{"s" if u != 1 else ""} read in {place}, from {money(prices[0])}. Every price shown upfront. Published, or your money back.'
            h1 = pick(slug, [f'Get featured where {place} reads the news', f'Digital PR for {place}, priced outlet by outlet',
                             f'Coverage in {place} without a retainer'])
            lead = pick(slug + 'l', [
                f'We list {u:,} publication{"s" if u != 1 else ""} for {place}, from {E(cheapest["name"])} at {money(cheapest["price"])} up to {E(top["name"])} (DA {top["da"]}). Pick one, see the price, and we handle the rest.',
                f'Choose from {u:,} outlet{"s" if u != 1 else ""} covering {place}. Prices start at {money(prices[0])}, and you only pay for coverage that actually goes live.',
                f'{u:,} news site{"s" if u != 1 else ""} that people in {place} read, each with its price and turnaround on the page. No retainer and no guesswork.'])
            body = stats([(f'{u:,}', 'publications listed'), (money(prices[0]), 'lowest price'), (money(int(statistics.median(prices))), 'typical price'),
                          (f'{med} days' if med else 'Varies', 'typical turnaround'), (f'{round(100 * dof / n)}%', 'carry a dofollow link')])
            body += section(f'Why local coverage in {place} matters', paras(
                pick(slug + 'a', [
                    f'People trust the papers and sites they already read. A story in a title such as {E(names.split(", ")[0])} reaches readers who know the area, and it gives you a page you can link to from your own site and sales material.',
                    f'Local and regional titles carry weight with customers, partners and journalists in {place}. Unlike an advert, an article stays online and keeps turning up when someone searches your name.',
                    f'A national headline is great, but local coverage is what customers in {place} recognise. It also gives search engines a clear signal about where you operate.']),
                f'Titles on this page include {E(names)}. {dof} of the {n:,} listings include a dofollow link, which helps with SEO, and turnaround is shown for each one.'))
            body += section(f'Publications in {place}', outlets_table(rows, 60, f'Showing the {min(n, 60)} highest-authority listings of {n:,}. Prices include writing and publication.'))
            if n < 8:
                body += section('Add international reach', paras(f'With only a few local titles in {place}, most clients pair one of them with an international site. These are the highest-authority options.') + outlets_table(GLOBAL_TOP[:15], 15))
            if n > 60:
                body += paras(f'See all {n:,} listings in the <a href="/#publications" style="text-decoration:underline">full publication list</a> and filter by region.')
        else:
            g = GLOBAL_TOP[:30]
            title = f'{short} Digital PR: Global Titles Your Audience Reads | GrokXSEO'
            desc = f'Reach readers in {place} through international news sites with a fixed price and a money-back guarantee.'
            h1 = f'Reaching readers in {place}'
            lead = (f'We do not list local titles for {place} yet. Most businesses there still get the reach they want from international and US titles '
                    f'that readers in {place} use every day, and we can source local outlets on request.')
            body = section('International titles that reach this audience', paras(
                'Big international sites are read far beyond their home country. A feature on one of them is visible to anyone who searches your name, wherever they are.') +
                outlets_table(g, 30, 'Highest-authority international and US titles, with our price for each.'))
            body += section('Need a local title?', paras(f'Tell us the publication you have in mind for {place}. We will check whether we can place you there and send a fixed price before you commit.'))
        body += section('How it works', bullets([
            'Choose a publication from the list and tell us what the article should say.',
            'We write the draft and send it to you. Nothing goes to the publication until you approve it.',
            'The article goes live within the turnaround shown, and you get the link.',
            'If it is not published, you get your money back.']))
        related = [('PR across the US', 'Every US title we list, sorted by authority.', '/us-digital-pr/', 'See US outlets'),
                   ('All regions', 'Pick another state or country.', '/regions/', 'Browse regions'),
                   ('Press releases', 'The quickest, lowest-cost way to get a headline.', '/guaranteed-press-release-distribution-premium-media-marketplace/', 'See press releases')]
        body += section('Keep exploring', cards(related))
        faqs = [
            ('Do I have to write the article?', 'No. We write it from a short brief, then you review and approve it before anything is sent to the publication.'),
            ('How long does the article stay online?', 'Most listings stay live for good. A few, such as some press releases, are only guaranteed for a set period, and that is shown on the listing.'),
            ('Are the links dofollow?', 'It depends on the publication. Each listing says whether it carries a dofollow link, so you can choose with SEO in mind.'),
            ('Can I appear in more than one publication?', 'Yes. Many clients combine a few titles, for example one local and one national, and we can quote them together.'),
        ]
        crumbs = [('Regions', '/regions/')] + ([('United States', '/us-digital-pr/')] if state else [])
        made.append(page(slug, title, desc, h1, lead, body, faqs, crumbs))
    # hub
    us = sorted([s for s in REGIONS if is_state(s)])
    intl = [s for s in REGIONS if not is_state(s)]
    def lnk(s):
        lab = REGIONS[s][1]
        cnt = len(REGIONS[s][2]())
        return (lab, f'{cnt} outlets listed' if cnt else 'International titles', f'/{s}/', 'See prices')
    body = section('Countries and regions', cards([lnk(s) for s in intl])) + section('US states', cards([lnk(s) for s in us]))
    made.append(page('regions', 'Digital PR by Region: Countries and US States | GrokXSEO',
                     'Find publications by country or US state, each with its price, authority and turnaround.',
                     'Find publications by region', 'Pick a country or a US state to see the outlets we list there and what each one costs.', body))
    return made


if __name__ == '__main__':
    print(len(build()), 'region pages')
