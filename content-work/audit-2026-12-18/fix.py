import re,glob,sys
files=['index.html','404.html','terms.html','privacy.html','sitemap.xml','js/app.js']+glob.glob('pages/**/*.html',recursive=True)
G=[ # global replacements
 ('<span class="alwayzz-trademark">®</span>',''),
 ('<span class="alwayzz-title-trademark">®</span>',''),
 ('2,400+','2,200+'),
 ('data-count="2400"','data-count="2200"'),
 ('You get a full refund. You only pay for coverage that is published.','You get a full refund, so in the end you only pay for coverage that is published.'),
]
H=[ # index.html only
 ('Get featured, <span class="alwayzz-title-serif">guaranteed</span> and priced upfront.','Get featured, <span class="alwayzz-title-serif">priced upfront</span>, or your money back.'),
 ('Not published, you pay nothing','Not published, full refund'),
 ('so your name shows up in their answers.','which makes it more likely your name shows up in their answers. No one can promise it.'),
 ('The price shown is the full price, and you only pay once the article is confirmed.','The price shown is the full price, and you get a full refund if the article is not published.'),
 ('✕ Zero Guarantees ("Best Effort")','✕ Usually best effort, no guarantee'),
 ('✕ No refunds if no coverage landed','✕ Fees usually due whether or not coverage lands'),
 ('<strong>Staff Journalist Bylines</strong>','<strong>Byline and Labels</strong>'),
 ('Varies based on journalist mood','Depends on the journalist'),
 ('Guaranteed Media Publications','Every Publication, With Its Price'),
 ('Target Guaranteed Placements','Number of Placements'),
 ('*Calculations are based on industry standards for equivalent Google Search CPC, earned media visibility metrics, and historical domain authority growth in typical campaigns. Treat the result as a rough guide, not a promise.','*A rough illustration based on typical advertising costs, not a measurement or forecast for your campaign. Treat the result as a guide, not a promise.'),
 ('If it is not published, you do not pay.','If it is not published, you get your money back.'),
 ('<span>Indexed on Google, with a live link</span>','<span>A live link you can share</span>'),
 ('<span><strong>Visa evidence</strong> for O-1 and EB-1A files</span>','<span><strong>Coverage you can give</strong> your immigration lawyer</span>'),
 ('A printed page, spread or cover in titles such as Billboard and Hamptons Magazine. Something you can hand to someone.','A printed page, spread or cover in a magazine. Something you can hand to someone.'),
 ('<span>Full pages from $3,450 · ask us</span>','<span>Priced per title · ask us</span>'),
 ('A real person replies within a few hours','A real person replies within one business day'),
 ('marketwatch.com','entrepreneur.com'),('alt="MarketWatch"','alt="Entrepreneur"'),('<span class="pub-name">MarketWatch</span>','<span class="pub-name">Entrepreneur</span>'),('Card 7: MarketWatch','Card 7: Entrepreneur'),
 ('foxnews.com','digitaltrends.com'),('alt="Fox News"','alt="Digital Trends"'),('<span class="pub-name">Fox News</span>','<span class="pub-name">Digital Trends</span>'),('Card 9: Fox News','Card 9: Digital Trends'),
 ('bloomberg.com','hollywoodlife.com'),('alt="Bloomberg"','alt="Hollywood Life"'),('<span class="pub-name">Bloomberg</span>','<span class="pub-name">Hollywood Life</span>'),('Card 11: Bloomberg','Card 11: Hollywood Life'),
]
JS=[
 ("// Headline count = distinct publications rounded down to the hundred (e.g. 2,442 -> 2,400+), same figure as the rest of the site\n    const pubCountLabel = Math.floor(new Set(allPublications.map(p => String(p.name).trim().toLowerCase())).size / 100) * 100;",
  "// Headline count = distinct publication websites (hostnames) rounded down to the hundred (2,203 -> 2,200+), same figure as the rest of the site\n    const pubCountLabel = Math.floor(new Set(allPublications.map(p => String(p.url || p.name).trim().toLowerCase().replace(/^https?:\\/\\//, '').replace(/^www\\./, '').split('/')[0])).size / 100) * 100;"),
]
P={
'pages/haro-pitching/index.html':[
 ('We monitor requests, pitch you where you fit and add guaranteed placements so there is always something live.','We monitor requests, pitch you where you fit and add paid placements, so you are not relying on pitches alone.'),
 ('plus guaranteed placements each month.','plus paid placements each month, each covered by the money-back guarantee.'),
 ('Guaranteed placements alongside earned quotes','Paid placements (money-back guarantee) alongside earned quotes, which no one can guarantee'),
 ('You get a full refund, so in the end you only pay for coverage that is published.','Any paid placement that is not published is refunded in full. Pitching for earned quotes is effort, and a journalist may or may not use it.'),
],
'pages/magazine-print/index.html':[
 ('Magazine Print: Full Pages From $3,450','Magazine Print: Pages, Spreads and Covers'),
 ('Full pages from $3,450, covers from $33,350.','Each title is priced on request and confirmed in writing before you pay.'),
 ('City magazines, runs of 25,000 to 60,000','City and lifestyle magazines'),
],
'pages/press-coverage-in-24-hours/index.html':[
 ('Press Coverage in 24 Hours: Live Tomorrow','Fast Press Coverage: Live in About a Day'),
],
}
changed={}
for f in files:
  try: s=open(f,encoding='utf-8').read()
  except FileNotFoundError: continue
  o=s
  for a,b in G: s=s.replace(a,b)
  if f=='index.html':
    for a,b in H:
      if a not in s: print('MISSING index',a[:60])
      s=s.replace(a,b)
  if f=='js/app.js':
    for a,b in JS:
      if a not in s: print('MISSING js',a[:60])
      s=s.replace(a,b)
  for a,b in P.get(f,[]):
    if a not in s: print('MISSING',f,a[:60])
    s=s.replace(a,b)
  if s!=o: open(f,'w',encoding='utf-8').write(s); changed[f]=1
print(len(changed),'files changed')
