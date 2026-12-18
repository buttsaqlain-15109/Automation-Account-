import re, json, html
p = 'index.html'
s = open(p, encoding='utf-8').read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, f'{c} != {n} for: {old[:70]!r}'
    s = s.replace(old, new)

def rx(pat, new, n=1, flags=re.S):
    global s
    s, c = re.subn(pat, lambda m: m.group(1) + new + m.group(2) if m.lastindex == 2 else new, s, flags=flags)
    assert c == n, f'{c} != {n} for rx: {pat[:70]!r}'

# ---------- head / meta ----------
rep('<title>Guaranteed Media Placements — Digital PRs</title>',
    '<title>Press Releases &amp; Featured Articles with Guaranteed Placement | GrokXSEO</title>')
rx(r'(<meta name="description" content=")[^"]*(">)',
   'Get a press release or featured article on real news sites, with the price shown before you pay. Press releases from $65, Yahoo Finance for $175. Published, or your money back.')
rx(r'(<meta name="keywords" content=")[^"]*(">)',
   'digital PR agency, press release distribution, featured articles, Yahoo Finance press release, dofollow backlinks, guaranteed media placements, EB-1A O-1 media coverage, AI search citations, GrokXSEO')
rep('<meta property="og:title" content="Guaranteed Media Placements — SMagency">',
    '<meta property="og:title" content="Press Releases &amp; Featured Articles with Guaranteed Placement | GrokXSEO">')
rx(r'(<meta property="og:description" content=")[^"]*(">)',
   'Pick a publication, see the price, approve every word. Press releases from $65 and a Yahoo Finance release for $175. Published, or your money back.')
rep('<meta property="og:type" content="website">',
    '<meta property="og:type" content="website">\n  <meta property="og:site_name" content="GrokXSEO">')

# ---------- header / drawer ----------
rep('aria-label="SMagency Home"', 'aria-label="GrokXSEO Home"')
rep('SMagency<span class="alwayzz-trademark">®</span>', 'GrokXSEO<span class="alwayzz-trademark">®</span>')
rep('<a href="#publications" class="alwayzz-drawer-link">Projects</a>', '<a href="#publications" class="alwayzz-drawer-link">Publications</a>')
rep('<a href="#pricing" class="alwayzz-drawer-link">Plans</a>', '<a href="#pricing" class="alwayzz-drawer-link">Prices</a>')
rep('<a href="#how-it-works" class="alwayzz-drawer-link">Team</a>', '<a href="#how-it-works" class="alwayzz-drawer-link">How It Works</a>')
rep('<a href="#consultationModal" class="alwayzz-drawer-link" data-open-modal>Get in Touch</a>', '<a href="#consultationModal" class="alwayzz-drawer-link" data-open-modal>Talk to Us</a>')
rep('© 2026 Alwayzz Agency. All rights reserved.', '© 2026 GrokXSEO. All rights reserved.')
rep('<!-- Hero Section: Alwayzz Creative Agency Editorial Style -->', '<!-- Hero Section -->')

# ---------- hero ----------
for old, new in [('Brand Identity','Press Releases'),('App Development','Featured Articles'),('Visual Design','Print Magazines'),
                 ('Creative Video','Listicle Articles'),('Iconography','Reputation Clean-up')]:
    s, c = re.subn(r'(<span class="alwayzz-ticker-item">)' + old + r'(</span>)', lambda m: m.group(1) + new + m.group(2), s)
    assert c == 4, (old, c)
rx(r'(<h1 class="alwayzz-title">).*?(</h1>)',
   '\n        Get featured, <span class="alwayzz-title-serif">guaranteed</span><span class="alwayzz-title-trademark">®</span> and priced upfront.\n      ')
rx(r'(<p class="alwayzz-subtitle">).*?(</p>)',
   '\n        Press releases and featured articles on real news sites, with the price shown before you pay. Today\'s offer: a press release on Yahoo Finance for $175.\n      ')
rep('<a href="#pricing" class="alwayzz-btn-primary">\n          View Plans', '<a href="#publications" class="alwayzz-btn-primary">\n          See Prices')
rep('aria-label="Book a 15-minute strategy call"', 'aria-label="Book a free 15-minute call"')
rep('alt="Strategy Advisor"', 'alt="GrokXSEO advisor"')
rep('Chat for 15 minutes', 'Free 15-minute call')

# ---------- trusted-by (publications, not client logos) ----------
rep('aria-label="Trusted by Global Brands"', 'aria-label="Publications we place in"')
rep('Partnered with top-tier companies globally', 'Place your story in outlets like these')
brands = [('airbnb','Forbes'),('shopify','Yahoo Finance'),('notion','USA Today'),('linear','Business Insider'),('webflow','Entrepreneur'),
          ('figma','Mashable'),('slack','TechCrunch'),('stripe','Reuters'),('vercel','Digital Trends'),('framer','Hollywood Life')]
for cls, nm in brands:
    s, c = re.subn(r'(<span class="alwayzz-brand-item alwayzz-brand-%s">)[^<]*(</span>)' % cls, lambda m: m.group(1) + nm + m.group(2), s)
    assert c == 2, (cls, c)

# ---------- jump bar ----------
rep('Publications (1,700+)', 'Publications (380+)')
rep('<a href="#case-studies" class="jump-pill">Cases</a>', '<a href="#case-studies" class="jump-pill">Results</a>')
rep('<a href="#concierge-section" class="jump-pill">Concierge</a>', '<a href="#concierge-section" class="jump-pill">Unlisted</a>')

# ---------- stats ----------
rx(r'(<div class="stat-number" data-count="1700" data-suffix="\+">)1,700\+(</div>\s*<div class="stat-label">)Vetted Publications(</div>\s*<div class="stat-sub">)From \$20\.70 to global mastheads(</div>)',
   '', n=0) if False else None
rep('data-count="1700" data-suffix="+">1,700+</div>', 'data-count="380" data-suffix="+">380+</div>')
rep('<div class="stat-label">Vetted Publications</div>', '<div class="stat-label">Publications Listed</div>')
rep('From $20.70 to global mastheads', 'From $35, with every price on show')
rep('data-count="8420" data-suffix="+">8,420+</div>', 'data-count="5" data-suffix=" Days">5 Days</div>')
rep('<div class="stat-label">Companies Published</div>', '<div class="stat-label">Press Releases Live In</div>')
rep('Founders, CEOs & Global Brands', 'Typically 1 to 5 days after approval')
rep('<div class="stat-sub">Not published, 100% no fee</div>', '<div class="stat-sub">Not published, you pay nothing</div>')
rep('<div class="stat-label">Editorial Sign-Off</div>', '<div class="stat-label">Your Approval</div>')
rep('Full approval before publication', 'You approve every word first')

# ---------- how it works ----------
rep('Execution Blueprint', 'How It Works')
rep('<p>A streamlined, zero-friction process engineered for speed, editorial compliance, and guaranteed live indexing.</p>',
    '<p>Four plain steps from picking a publication to seeing your story live.</p>')
rep('<h3>Select Outlet</h3>', '<h3>Choose a Publication</h3>')
rx(r'(<h3>Choose a Publication</h3>\s*<p>)[^<]*(</p>)', 'Browse the list, compare traffic metrics, turnaround and sponsored tags, and pick the outlet that suits you. The price is shown next to every listing.')
rep('<h3>Approve Angle</h3>', '<h3>Agree the Angle</h3>')
rx(r'(<h3>Agree the Angle</h3>\s*<p>)[^<]*(</p>)', 'Tell us what you want to say. We suggest a headline and angle that fits the outlet and reads well in search results.')
rep('<h3>Final Sign-Off</h3>', '<h3>Approve the Draft</h3>')
rx(r'(<h3>Approve the Draft</h3>\s*<p>)[^<]*(</p>)', 'We write the piece and send it to you. Nothing goes to the publication until you have signed off on every word.')
rep('<h3>Live in 72h</h3>', '<h3>Go Live</h3>')
rx(r'(<h3>Go Live</h3>\s*<p>)[^<]*(</p>)', 'The piece is published and you get the link. Press releases usually run in 1 to 5 days, features in 3 to 14. If it does not go live, you get your money back.')

# ---------- goals ----------
rep('Outcome-Driven PR', 'Choose Your Goal')
rx(r'(<h2>What do you want to achieve\?</h2>\s*<p>)[^<]*(</p>)', 'Tap the goal that sounds like yours and we will show only the publications that fit.')
goals = [
 ('I want to be famous', 'I want to be in a big publication.', 'Top Publications', 'Browse well-known titles such as USA Today, Entrepreneur and Forbes, with the price listed beside each one.', 'Browse Top Publications', 'Explore Tier-1 Mastheads', 'Explore Tier-1 Mastheads'),
 ('I want to rank on Google', 'I want to rank on Google.', 'Dofollow Links', 'Featured articles that link back to your website with a dofollow link, so search engines count it.', 'Show Dofollow Outlets', 'Explore High-DA Outlets', 'Explore High-DA Outlets'),
 ('I want AI engines to cite me', 'I want AI assistants to mention me.', 'AI-Cited Sources', 'Get published on sites that AI assistants already read and quote, so your name shows up in their answers.', 'Show AI-Cited Outlets', 'Explore AI-Cited Outlets', 'Explore AI-Cited Outlets'),
 ('I want a Wikipedia page', 'I want to get verified.', 'Editorial Only', 'Real news-style articles with no "sponsored" label, the kind of coverage often used as proof for verification and notability.', 'Show Editorial Outlets', 'Explore Notability Outlets', 'Explore Notability Outlets'),
 ('I want people talking about me', 'I have news to announce.', 'Press Releases', 'Your announcement on news sites such as Yahoo Finance, AP News and Business Insider. The fastest and cheapest route, from $65.', 'See Press Releases', 'Explore Viral Outlets', 'Explore Viral Outlets'),
 ('I want control of my search results', 'I want to clean up my search results.', 'Reputation', 'Fill page one of Google with coverage you are proud of, or tell us about a harmful article and we will say honestly whether it can be dealt with.', 'Protect My Name', 'Explore Reputation Outlets', 'Explore Reputation Outlets'),
]
for old, h3, tag, body, act, oldact, _ in goals:
    # aria-label
    s, c = re.subn(r'aria-label="' + re.escape(old) + r': [^"]*"', 'aria-label="' + h3.rstrip('.') + ': ' + act + '"', s); assert c == 1, old
    oldtag = {'I want to be famous':'Tier-1 Prestige','I want to rank on Google':'High DA / DR Links','I want AI engines to cite me':'AI Overviews & LLMs',
              'I want a Wikipedia page':'Notability Proof','I want people talking about me':'Viral Syndication','I want control of my search results':'Page 1 ORM'}[old]
    rep('<span class="goal-tag">' + oldtag + '</span>', '<span class="goal-tag">' + tag + '</span>')
    s, c = re.subn(r'(<h3>)' + re.escape(old) + r'\.(</h3>\s*<p>)[^<]*(</p>)', lambda m: m.group(1) + h3 + m.group(2) + body + m.group(3), s); assert c == 1, old
    rep('<span>' + oldact + '</span>', '<span>' + act + '</span>')

# ---------- comparison ----------
rep('Transparency First', 'Straight Comparison')
rx(r'(<p>)Why modern founders, agencies, and Fortune 500 executives are leaving legacy PR retainers behind\.(</p>)', 'How buying a placement directly compares with a monthly retainer or a generic newswire.')
rep('<th class="col-highlight">Digital PRs</th>', '<th class="col-highlight">GrokXSEO</th>')
rep('✓ 100% Contractually Guaranteed', '✓ Published, or your money back')
rep('Transparent flat fee from $20.70', 'One flat fee, from $35')
rep('✓ 90-Day 100% Money-Back SLA', '✓ 90-day money-back guarantee')
rep('✓ 100% Client Review & Approval', '✓ You approve the final draft')
rep('✓ Authentic Staff & Contributor Bylines', '✓ Real editorial bylines on real sites')
rep('✓ 48 Hours to 5 Business Days', '✓ 1 to 5 days for press releases')
rep('<td><strong>O-1 / EB-1A Visa Compliance</strong></td>', '<td><strong>Visa Evidence (O-1 / EB-1A)</strong></td>')
rep('✕ Inadmissible by USCIS standards', '✕ Wire pickups are weak evidence')
rep('✓ Attorney-Approved Media Evidence', '✓ Editorial coverage you can cite')
rep('✓ 1,591+ Verified AI-Indexed Outlets', '✓ AI-cited publications are flagged')

# ---------- publications ----------
rep('Live Media Catalog (1,700+ Outlets)', 'Publication Catalog (380+ Listed)')
rx(r'(<h2>Guaranteed Media Publications</h2>\s*<p>)[^<]*(</p>)', 'Search and filter by price, authority, region, turnaround and link type. Every listing shows its price, so there are no surprises at checkout.')
rep('placeholder="Search by name (e.g. Forbes, Reuters)..."', 'placeholder="Search by name (e.g. Forbes, Yahoo)..."')
rep('Showing 24 of 1,764 publications', 'Showing 24 of 380+ publications')
rep('<!-- Interactive Publications Directory Explorer (Live Google Sheet Integration) -->', '<!-- Interactive Publications Directory Explorer -->')

# ---------- calculator ----------
rep('Quantifiable Commercial Impact', 'Estimate The Value')
rx(r'(<h2>Earned Media Value \(EMV\) Calculator</h2>\s*<p>)[^<]*(</p>)', 'Estimate what your coverage is worth compared with buying the same visibility as ads.')
rep('across 8,420+ client campaigns.', 'in typical campaigns. Treat the result as a rough guide, not a promise.')

# ---------- pricing ----------
rx(r'(\n\s+)90-Day Money-Back SLA(\n)', 'Published, or Your Money Back')
rep('<h2>Transparent & Guaranteed Pricing</h2>', '<h2>Prices You See Before You Pay</h2>')
rx(r'(<h2>Prices You See Before You Pay</h2>\s*<p>)[^<]*(</p>)', 'No retainer and no contract. Pick the publication, see the price and the go-live date, then pay. If it is not published, you do not pay.')
rep('>One-Off Placement</span>', '>Entry Picks</span>')
rep('>Growth Retainer</span>', '>Headline Picks</span>')
rep('Save up to 19%', 'Every price shown upfront')
rep('<div class="card-plan-name">Single Placement</div>', '<div class="card-plan-name">Press Release</div>')
rx(r'(<div class="card-plan-name">Press Release</div>\s*<p class="card-plan-desc">)[^<]*(</p>)', 'Your announcement on a news site such as Yahoo Finance. The quickest and cheapest way to get a link and a headline.')
rep('<span id="priceSingle" class="price-amount">990</span>', '<span id="priceSingle" class="price-amount">175</span>')
rep('/ one-off placement</span>', '/ Yahoo Finance release</span>')
rep('<span><strong>1 Tier-1 Editorial Article</strong> (Yahoo Finance or AP)</span>', '<span><strong>1 press release</strong> on a major news site</span>')
rep('<span><strong>Guaranteed Live Link</strong> within 48-72h</span>', '<span><strong>Live in 1 to 5 days</strong> after you approve</span>')
rep('<span><strong>90-Day Money-Back Guarantee</strong> SLA</span>', '<span><strong>90-day money-back</strong> guarantee</span>')
rep('<span>Permanently Indexed on Google Search</span>', '<span>Indexed on Google, with a live link</span>')
rep('<span>Full Masthead "As Seen On" Logo Rights</span>', '<span>Show "As seen on" once it is live</span>')
rep('>Select Single Feature</button>', '>Order a Press Release</button>')
rep('>Most Popular Choice</div>', '>Most Popular</div>')
rep('<div class="card-plan-name">Rankings Retainer</div>', '<div class="card-plan-name">Featured Article</div>')
rx(r'(<div class="card-plan-name">Featured Article</div>\s*<p class="card-plan-desc">)[^<]*(</p>)', 'An article about you in a publication your customers read, with a dofollow link back to your site on most listings.')
rep('<span id="priceRankings" class="price-amount">1,200</span>', '<span id="priceRankings" class="price-amount">920</span>')
rep('/ month (18 Placements/yr)</span>', '/ Business Insider Africa feature</span>')
rep('<span><strong>Minimum 18 Guaranteed Features</strong> / Year</span>', '<span><strong>1 featured article</strong>, written by us</span>')
rep('<span>Business Insider, AP, Yahoo Finance & Wires</span>', '<span>Choose from hundreds of listed publications</span>')
rep('<span><strong>Veteran Journalist-Authored</strong> Copy</span>', '<span><strong>Editorial style</strong>, not an advert</span>')
rep('<span><strong>Google AI Overview</strong> & SEO Backlink Power</span>', '<span><strong>Dofollow link</strong> on most listings, for SEO</span>')
rep('<span>Dedicated Senior Campaign Strategist</span>', '<span>You approve the draft before it runs</span>')
rep('>Start Rankings Plan</button>', '>Order a Featured Article</button>')
rep('<div class="card-plan-name">Logos Retainer</div>', '<div class="card-plan-name">Top-Tier Feature</div>')
rx(r'(<div class="card-plan-name">Top-Tier Feature</div>\s*<p class="card-plan-desc">)[^<]*(</p>)', 'For brands and founders who want a big-name masthead behind them, such as Forbes or Entrepreneur.')
rep('<span id="priceLogos" class="price-amount">3,000</span>', '<span id="priceLogos" class="price-amount">12,420</span>')
rep('/ month (Forbes & Vogue Tier)</span>', '/ Forbes feature</span>')
rep('<span><strong>Global Mastheads:</strong> Forbes, Vogue</span>', '<span><strong>Big-name titles:</strong> Forbes, Entrepreneur</span>')
rep('<span><strong>100% Editorial Control</strong> & Final Sign-Off</span>', '<span><strong>Full say</strong> over the final draft</span>')
rep('<span><strong>O-1 / EB-1A Visa Compliant</strong> Media Evidence</span>', '<span><strong>Visa evidence</strong> for O-1 and EB-1A files</span>')
rep('<span>Social Media Verification (Blue Tick) Dossier</span>', '<span>Supports social media verification requests</span>')
rep('<span>Priority VIP 48h Publishing Expedited Slot</span>', '<span>Turnaround shown on each listing</span>')
rep('>Start Logos Plan</button>', '>Order a Top-Tier Feature</button>')
rep('<h3>Our 90-Day Money-Back Guarantee</h3>', '<h3>Published, or Your Money Back</h3>')
rx(r'(<h3>Published, or Your Money Back</h3>\s*<p>)[^<]*(</p>)', 'If your piece is not published on the publication we agreed, within the time we agreed, you get a full refund. No fee, no credit notes, no argument. The 90-day window and the terms are set out in our guarantee.')
rep('>Review SLA Terms</button>', '>Read the Guarantee</button>')

# ---------- concierge ----------
rep('Bespoke Enterprise Media', 'Not On The List?')
rep('<h2>Unlisted Media Concierge</h2>', '<h2>Unlisted Publication Desk</h2>')
rx(r'(<h2>Unlisted Publication Desk</h2>\s*<p>)[^<]*(</p>)', 'Need a title, trade journal or country edition that is not in the catalogue above? Tell us where you want to appear and we will come back with the price and the date.')
rep('<h3 style="font-size: 17px; color: var(--color-ink); margin-bottom: 14px;">Request Unlisted Placement</h3>', '<h3 style="font-size: 17px; color: var(--color-ink); margin-bottom: 14px;">Ask About a Publication</h3>')
rep('Custom Volume Pricing', 'Agency and Volume Pricing')
rep('<span>Submit Concierge Request</span>', '<span>Send My Request</span>')
rep('<span>Direct WhatsApp Desk</span>', '<span>Message Us on WhatsApp</span>')
rep('placeholder="Executive Email Address" aria-label="Executive Email Address"', 'placeholder="Your Email Address" aria-label="Your Email Address"')
rep('<label for="conciergeEmail" class="sr-only">Executive Email Address</label>', '<label for="conciergeEmail" class="sr-only">Your Email Address</label>')

# ---------- authority ----------
rep('High-Stakes Strategic Utility', 'Where It Helps Most')
rep('<h2>Engineered for High-Stakes Authority</h2>', '<h2>What Coverage Is Used For</h2>')
rx(r'(<h2>What Coverage Is Used For</h2>\s*<p>)[^<]*(</p>)', 'A published article stays online and keeps working long after launch day. These are the three jobs people hire it for most.')
rep('<h3>US Visa (O-1 / EB-1A / EB-2 NIW) Media Evidence</h3>', '<h3>Visa Evidence (O-1 / EB-1A / EB-2 NIW)</h3>')
rx(r'(<h3>Visa Evidence \(O-1 / EB-1A / EB-2 NIW\)</h3>\s*<p>)[^<]*(</p>)', 'Applicants often need published material about themselves. We place articles in recognised publications that you can hand to your immigration lawyer. Your lawyer decides what to file.')
rep('<h3>Meta & X Verified Blue Checkmark Eligibility</h3>', '<h3>Verification on Social Platforms</h3>')
rx(r'(<h3>Verification on Social Platforms</h3>\s*<p>)[^<]*(</p>)', 'Platforms such as Meta, X and TikTok ask for proof that you are notable. Editorial articles on news sites are the usual kind of proof. We cannot promise approval, which is up to the platform.')
rep('<h3>Google AI Overview Dominance & Organic Backlinks</h3>', '<h3>SEO Links and AI Visibility</h3>')
rx(r'(<h3>SEO Links and AI Visibility</h3>\s*<p>)[^<]*(</p>)', 'Dofollow links from respected news sites help search engines trust you, and articles on AI-cited sites make it more likely that AI assistants mention your name.')

# ---------- case studies -> outcomes (no named clients/quotes) ----------
rep('8,420+ Companies Published', 'What You Get')
rep('<h2>Client Breakthroughs & Results</h2>', '<h2>What a Placement Does For You</h2>')
rx(r'(<h2>What a Placement Does For You</h2>\s*<p>)[^<]*(</p>)', 'Three common results, and the kind of publication that tends to deliver each one.')
cases = [('AK','Alexander K.','FinTech Founder & CEO','Search visibility','Business owners and SEO teams','A dofollow article on a high-authority news site gives search engines a strong reason to trust your pages, and it keeps sending that signal long after it goes live.', ['Dofollow Link','High DA','Featured Article']),
         ('SL','Sophia Laurent','Creative Director, Haute Couture','Brand credibility','Founders and brands','Customers look you up before they buy. Seeing your name in a publication they know makes that first look far more convincing.', ['Editorial','Big-Name Titles','As Seen On']),
         ('DR','Dr. Marcus Vance','Biotech Founder & EB-1A Recipient','Proof of recognition','Applicants and professionals','Published material about you is a standard part of visa and verification files. Coverage in recognised outlets gives you something concrete to show.', ['Visa Evidence','Verification','Not Sponsored'])]
for av, nm, role, title, who, quote, badges in cases:
    s, c = re.subn(r'<div class="client-avatar">' + av + '</div>', '<div class="client-avatar">' + {'AK':'SEO','SL':'BR','DR':'PF'}[av] + '</div>', s); assert c == 1
    rep('<h3>' + nm + '</h3>', '<h3>' + title + '</h3>')
    rep('<span>' + role + '</span>', '<span>' + who + '</span>')
old_quotes = re.findall(r'<p class="case-quote">.*?</p>', s, flags=re.S); assert len(old_quotes) == 3
for oq, c in zip(old_quotes, cases): s = s.replace(oq, '<p class="case-quote">' + c[5] + '</p>', 1)
old_badges = re.findall(r'(<div class="case-badges">.*?</div>)', s, flags=re.S)
if len(old_badges) == 3:
    for ob, c in zip(old_badges, cases):
        s = s.replace(ob, '<div class="case-badges">' + ''.join('<span class="case-badge">' + b + '</span>' for b in c[6]) + '</div>', 1)
else:
    # fallback: replace the nine badge spans in order
    flat = [b for c in cases for b in c[6]]
    for ob, nb in zip(re.findall(r'<span class="case-badge">[^<]*</span>', s), flat):
        s = s.replace(ob, '<span class="case-badge">' + nb + '</span>', 1)

# ---------- FAQ ----------
faqs = [
 ('What do I actually get?', 'A live article or press release on a real news site, with a link you can share. Depending on the listing it can also carry a dofollow link for SEO, count as editorial coverage, and be picked up by AI assistants.'),
 ('What happens after I order?', 'You choose the publication and send us a short brief. We write the piece and send it back for your approval. Nothing is sent to the publication until you are happy with every word.'),
 ('Can agencies resell this under their own name?', 'Yes. Agencies can order for their clients with no GrokXSEO branding on the work. Get in touch for agency and volume pricing.'),
 ('What does the AI-cited tag mean?', 'Listings with this tag are on sites that AI assistants such as ChatGPT, Perplexity, Claude and Google AI Overviews are seen to read and quote. It raises the chance that your name appears in their answers, but cannot guarantee it.'),
 ('What if the article is taken down later?', 'If a live placement is removed during the guarantee window, we place an equivalent piece at no extra cost or refund you, following the terms of the guarantee.'),
 ('How fast will it go live?', 'Every listing shows its own turnaround. Press releases on sites such as Yahoo Finance are usually live in 1 to 5 days, and most featured articles take between 3 and 14 days after you approve the draft.'),
 ('How do I pay?', 'We take major credit and debit cards, PayPal and bank transfer. The price you see is the price you pay, and the money-back guarantee applies to every order.'),
 ('Is there anything you will not publish?', 'We do not take adult content, illegal or defamatory material, gambling, get-rich-quick schemes, or unproven medical claims. This protects both you and the publications we work with.'),
]
items = re.findall(r'<div class="faq-item[^"]*">.*?</div>\s*</div>', s, flags=re.S)
assert len(items) == 8, len(items)
for i, (it, (q, a)) in enumerate(zip(items, faqs)):
    new = re.sub(r'(<span>)[^<]*(</span>\s*<svg class="faq-icon")', lambda m: m.group(1) + html.escape(q, quote=False) + m.group(2), it, count=1)
    new = re.sub(r'(<div class="faq-answer">).*?(</div>)', lambda m: m.group(1) + '\n            ' + html.escape(a, quote=False) + '\n          ' + m.group(2), new, count=1, flags=re.S)
    s = s.replace(it, new, 1)
rx(r'(\n\s+)Full Transparency(\n)', 'Plain Answers')
rep('<h2>Questions? We operate on full transparency.</h2>', '<h2>Questions? Here are straight answers.</h2>')
rx(r'(<h2>Questions\? Here are straight answers\.</h2>\s*<p>)[^<]*(</p>)', 'How ordering works, how long it takes, how you pay and what the guarantee covers.')

# ---------- CTA / footer ----------
rx(r'(<h2>Stop Explaining Who You Are\. Get Featured Today\.</h2>\s*<p>)[^<]*(</p>)', 'Tell us what you want to publish. A real person replies within a few hours with titles, prices and dates, and there is no obligation.')
rep('<h2>Stop Explaining Who You Are. Get Featured Today.</h2>', '<h2>Stop Explaining Who You Are. Get Featured.</h2>')
rep('<span>Book Strategy Call Today</span>', '<span>Book a Free Call</span>')
rep('aria-label="Digital PRs Home"', 'aria-label="GrokXSEO Home"')
rep('<div class="logo-symbol">D</div>', '<div class="logo-symbol">G</div>')
rep('<div class="logo-text">Digital <span>PRs</span></div>', '<div class="logo-text">GrokXSEO<span></span></div>')
rx(r'(<div class="footer-col[^"]*">\s*<a href="/" class="footer-logo".*?</a>\s*<p>)[^<]*(</p>)',
   'Press releases and featured articles on real news sites, with the price shown before you pay. Published, or your money back.')
rep('<li><a href="#publications">Tier-1 Mastheads</a></li>', '<li><a href="#publications">Press Releases</a></li>')
rep('<li><a href="#goals">AI & LLM Citations</a></li>', '<li><a href="#publications">Featured Articles</a></li>')
rep('<li><a href="#goals">Wikipedia Notability</a></li>', '<li><a href="#goals">Dofollow Backlinks for SEO</a></li>')
rep('<li><a href="#authority">O-1 / EB-1A Visa Media</a></li>', '<li><a href="#authority">EB-1A / O-1 Visa Coverage</a></li>')
rep('<li><a href="#roi-calculator">EMV ROI Calculator</a></li>', '<li><a href="#roi-calculator">Value Calculator</a></li>')
rep('<h3>Assurance & Legal</h3>', '<h3>Guarantee &amp; Legal</h3>')
rep('data-open-modal>90-Day Money-Back SLA</a>', 'data-open-modal>Money-Back Guarantee</a>')
rep('data-open-modal>Editorial Integrity Policy</a>', 'data-open-modal>Editorial Policy</a>')
rep('data-open-modal>White-Label Agency Terms</a>', 'data-open-modal>Agency Terms</a>')
rep('<div>&copy; 2026 Digital PRs. All rights reserved. Guaranteed Media Placements Agency.</div>', '<div>&copy; 2026 GrokXSEO. All rights reserved.</div>')

# ---------- modal ----------
modal = [('I want to be famous (Tier-1 Prestige)','I want to be in a big publication (Top Publications)','I want to be famous.','I want to be in a big publication.'),
         ('I want to rank on Google (High DA/DR Links)','I want to rank on Google (Dofollow Links)','I want to rank on Google.','I want to rank on Google.'),
         ('I want AI engines to cite me (LLM/AEO)','I want AI assistants to mention me (AI-Cited Sources)','I want AI engines to cite me.','I want AI assistants to mention me.'),
         ('I want a Wikipedia page (Notability)','I want to get verified (Editorial Only)','I want a Wikipedia page.','I want to get verified.'),
         ('I want people talking about me (Virality)','I have news to announce (Press Release)','I want people talking about me.','I have news to announce.'),
         ('I want control of my search results (ORM)','I want to clean up my search results (Reputation)','I want control of my search results.','I want to clean up my search results.')]
for oa, na, ot, nt in modal:
    s = s.replace('data-goal="%s"' % oa, 'data-goal="%s"' % na)
    s = s.replace('>%s</div>' % ot, '>%s</div>' % nt) if ot != nt else s
s = s.replace('value="I want to be famous (Tier-1 Prestige)"', 'value="I want to be in a big publication (Top Publications)"')
rep('Select the primary strategic outcome you want to guarantee.', 'Pick the main result you are after.')
rep('Tell us which media outlets or tiers you want to prioritize.', 'Tell us which publications you have in mind.')
rep('e.g. Forbes, Bloomberg, Business Insider, Vogue, AP', 'e.g. Yahoo Finance, Forbes, Entrepreneur')
rep('Immediate (Next 48 - 72 Hours)', 'As soon as possible')
rep('Quarterly / Ongoing Retainer', 'Several placements over time')
rep('Step 3: Executive Contact & Brief', 'Step 3: Your Contact Details')
rep('Where should we send your guaranteed placement proposal?', 'Where should we send your prices and dates?')
rep('Corporate / Executive Email *', 'Email *')
rep('e.g. alexander@enterprise.com', 'e.g. name@yourcompany.com')
rep('e.g. Alexander Vance', 'e.g. Jordan Smith')
rep('<h3>Reserve Your PR Strategy Session</h3>', '<h3>Book a Free Call</h3>')

# ---------- structured data (built from the page's own visible content) ----------
faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
offers = [("Press release on Yahoo Finance", 175), ("Featured article in Business Insider Africa", 920), ("Featured article in Forbes", 12420),
          ("Press release (entry price)", 65), ("Featured article in Mashable (NL)", 345), ("Featured article in Entrepreneur UK", 2875)]
ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "GrokXSEO", "url": "https://us.grokxseo.online/",
       "description": "Press releases and featured articles on real news sites, priced upfront and backed by a money-back guarantee."},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Sample prices",
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Offer", "name": n, "price": str(pr), "priceCurrency": "USD",
                            "seller": {"@type": "Organization", "name": "GrokXSEO"}}} for i, (n, pr) in enumerate(offers)]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_ld}]
rep('  <!-- Favicons -->', '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script>\n\n  <!-- Favicons -->')

open(p, 'w', encoding='utf-8').write(s)
print('index.html updated')
