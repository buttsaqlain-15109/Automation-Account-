"""Guides (insights). Written in our own words; prices from the catalogue or P()."""
import re
from engine import CAT, page, section, paras, bullets, cards, money, P, outlets_table, E


def price_of(rx, kind='Feature'):
    rows = [r for r in CAT if re.search(rx, r['name'], re.I) and kind in r['tags']]
    return money(min(r['price'] for r in rows)) if rows else None


def link(href, text):
    return f'<a href="{href}" style="text-decoration:underline">{text}</a>'


G = []


def guide(slug, title, desc, h1, lead, sections, faqs=(), offer=None):
    G.append((slug, title, desc, h1, lead, sections, faqs, offer))


ROUTES = lambda name: section('The three routes in', bullets([
    f'<strong>Earned coverage:</strong> pitch a journalist at {name} with a genuine story. Free, but slow and never certain.',
    '<strong>Contributor or guest content:</strong> some sections accept outside writers. Standards are high and it takes time.',
    f'<strong>A placed feature:</strong> a fixed price and a known date. This is what we offer, with the price shown upfront.']))

PREP = section('What to prepare', bullets([
    'A clear angle: what is new, and why readers should care now',
    'Two or three facts or figures that back it up',
    'A short bio, a good photo and your website',
    'One link you want included, usually your homepage']))

guide('how-to-get-featured-in-forbes', 'How to Get Featured in Forbes: An Honest Guide | GrokXSEO',
      'The real ways to appear in Forbes: earned coverage, the contributor network, Councils and placed features, with costs.',
      'How to get featured in Forbes',
      'Forbes is one of the most recognised business names in the world, which is exactly why getting in is hard. Here is how it really works.',
      [ROUTES('Forbes'),
       section('Councils and paid memberships', paras('Forbes runs paid membership "Councils" that let members publish articles under the Forbes name. They are vetted and cost a yearly fee, and the articles are clearly labelled as Council posts.')),
       section('A placed feature', paras(f'We list a Forbes feature at {price_of("^forbes") or "a fixed price"}. You approve the draft before it goes live, and if it is not published you get your money back.')),
       PREP],
      [('Is a Forbes contributor article real Forbes coverage?', 'It appears on forbes.com, but it is written by a contributor, not a staff journalist, and is labelled that way.'),
       ('How long does it take?', 'Earned coverage can take months. A placed feature has a turnaround shown on the listing.')])

for slug, name, rx, angle in [
    ('yahoo-finance-feature-article-guide', 'Yahoo Finance', 'yahoo finance', 'Yahoo Finance is where millions check stock prices and company news, so a story there is seen by investors and business readers.'),
    ('usa-today-feature-article-guide', 'USA Today', '^usa today', 'USA Today is one of the most widely recognised news brands in America, so a mention there is instantly understood.'),
    ('miami-herald-feature-article-guide', 'the Miami Herald', 'miami herald', 'The Miami Herald is the leading paper in South Florida and a gateway to Latin American business audiences.'),
    ('conde-nast-traveler-feature-article-guide', 'Condé Nast Traveler', 'cond', 'Condé Nast Traveler shapes where its readers stay, eat and book, which makes it a prize for hotels and travel brands.'),
    ('gulf-business-feature-article-guide', 'Gulf Business', 'gulf business', 'Gulf Business is read by executives and investors across the UAE and the wider Gulf.'),
    ('venturebeat-feature-article-guide', 'VentureBeat', 'venturebeat', 'VentureBeat covers AI, enterprise tech and start-ups, and is followed closely by investors and technical buyers.'),
    ('all-hip-hop-feature-article-guide', 'AllHipHop', 'all ?hip ?hop', 'AllHipHop is a long-standing home of rap news and culture, read by fans and the industry alike.'),
    ('how-to-get-featured-on-entrepreneur-india', 'Entrepreneur India', 'entrepreneur \\(india\\)', 'Entrepreneur India covers the country\'s start-ups, funding rounds and founders, and is widely read in the ecosystem.'),
]:
    p = price_of(rx) or price_of(rx, 'Press Release')
    pub_page = {'yahoo-finance-feature-article-guide': '/yahoo-finance-featured-article/', 'usa-today-feature-article-guide': '/usa-today-feature-article/',
                'miami-herald-feature-article-guide': '/miami-herald-featured-article/', 'conde-nast-traveler-feature-article-guide': '/conde-nast-traveler-featured-article/',
                'gulf-business-feature-article-guide': '/gulf-business-featured-article/', 'venturebeat-feature-article-guide': '/venturebeat-featured-article/',
                'all-hip-hop-feature-article-guide': '/all-hip-hop-featured-article/', 'how-to-get-featured-on-entrepreneur-india': '/entrepreneur-india-editorial-placement/'}[slug]
    if p is None:
        p = {'conde-nast-traveler-feature-article-guide': P(4799), 'venturebeat-feature-article-guide': P(2850), 'yahoo-finance-feature-article-guide': P(370)}.get(slug, 'a fixed price')
    guide(slug, f'How to Get Featured in {name.replace("the ", "")}: A Practical Guide | GrokXSEO',
          f'How to get coverage in {name}: what editors want, the routes in, what to prepare and what it costs.',
          f'How to get featured in {name}', angle,
          [ROUTES(name),
           section('What editors look for', bullets(['News that is genuinely new, not a sales pitch', 'A clear link to what their readers care about', 'Facts, numbers or a strong opinion', 'A person readers can relate to'])),
           section('What it costs', paras(f'Earned coverage costs your time. A placed feature with us is {p}, with your approval before anything is published. {link(pub_page, "See the offer")}.')),
           PREP],
          [(f'Can I guarantee coverage in {name}?', 'Not through pitching alone. A placed feature has a guaranteed outcome or your money back.'),
           ('Will the article stay online?', 'Most features stay live for good. Any time limit is shown on the listing.')])

guide('how-to-remove-a-link-from-google', 'How to Remove a Link From Google: What Works | GrokXSEO',
      'The real options for removing a link from Google: publisher requests, Google\'s tools, legal routes and pushing it down.',
      'How to remove a link from Google',
      'Google does not remove pages just because you dislike them. But there are proper routes, and one of them often works.',
      [section('Your options, in order', bullets([
          '<strong>Ask the site owner.</strong> If the page is outdated or wrong, a polite, specific request often works.',
          '<strong>Use Google\'s own tools.</strong> Google has forms for personal information, outdated content and legal issues.',
          '<strong>Legal routes.</strong> Defamation, privacy and, in some countries, "right to be forgotten" requests.',
          '<strong>Push it down.</strong> Fill page one with accurate coverage so the result loses its prominence.'])),
       section('If you want help', paras(f'We review the link and tell you honestly what is possible. De-indexing work is {P(7500)} per link and full removal {P(10500)}; simpler cases start at {P(1500)}. {link("/google-link-removal/", "See removal")}.'))],
      [('How long does it take?', 'Simple publisher updates can take days. Legal routes can take weeks or months.')])

guide('media-coverage-for-o1-visa', 'Media Coverage for the O-1 Visa: How It Helps | GrokXSEO',
      'How published material about you supports an O-1 petition, what counts, and how to get it.',
      'Media coverage for the O-1 visa',
      'Published material about you in professional or major media is one of the O-1 criteria. Here is what that means in practice.',
      [section('What usually counts', bullets(['Articles mainly about you and your work', 'In publications with a real readership in your field or nationally', 'With the author, date and publication clearly shown'])),
       section('What usually does not', bullets(['Your own blog or press releases you wrote yourself', 'Passing mentions in a long list', 'Pages that are not clearly from a publication'])),
       section('Getting it', paras(f'We place features about you in recognised titles; editorial features start at {money(min(r["price"] for r in CAT if not r["sponsored"] and "Feature" in r["tags"]))}. {link("/eb1a-o1-visa-media-coverage/", "See visa coverage")}. Always check with your attorney.'))],
      [('Do you give legal advice?', 'No. Your immigration attorney decides how coverage is used in your petition.')])

guide('eb1a-published-material-about-you-explained', 'EB-1A "Published Material About You", Explained | GrokXSEO',
      'What the EB-1A published-material criterion asks for, and how to gather evidence that fits it.',
      'EB-1A published material about you, explained',
      'This is one of the ten EB-1A criteria, and one of the most misunderstood. In plain words, it asks for coverage that is about you.',
      [section('The plain-English version', paras('You need articles in professional, trade or major media that focus on you and your work. Each one should show the title, date and author, and you should be able to explain the publication\'s reach.')),
       section('Checklist', bullets(['Is the article mainly about me?', 'Is the publication recognised in my field or nationally?', 'Can I show who wrote it and when?', 'Can I show the publication\'s audience?'])),
       section('Next step', paras(link('/eb1a-o1-visa-media-coverage/', 'See EB-1A and O-1 coverage') + '. Check every plan with your attorney.'))],
      [('Does a press release count?', 'Usually not, because it is written by you rather than about you.')])


def build():
    made = []
    for slug, title, desc, h1, lead, secs, faqs, offer in G:
        made.append(page(slug, title, desc, h1, lead, ''.join(secs), list(faqs), [('Guides', '/insights/')]))
    items = []
    import os
    from engine import OUT
    for slug, title, desc, h1, *_ in G:
        items.append((h1, desc, f'/{slug}/', 'Read the guide'))
    made.append(page('insights', 'Guides: How to Get Featured, Costs and Tips | GrokXSEO',
                     'Practical guides on getting featured in Forbes, Yahoo Finance, USA Today and more, plus visa evidence and link removal.',
                     'Guides', 'Straight answers on getting featured, what it costs and what to prepare.', section('All guides', cards(items))))
    return made


if __name__ == '__main__':
    print(len(build()), 'guides')
