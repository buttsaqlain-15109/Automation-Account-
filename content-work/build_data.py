"""Builds data/publications.csv (trimmed, price = sample x 1.15 -> nearest $5) and updates content-work/price-log.csv.
Run: python3 -I content-work/build_data.py   (needs content-work/inv.json, a copy of the sample endpoint response)"""
import json, csv, math, collections
inv = json.load(open('content-work/inv.json'))['data']
def ours(p): return int(math.floor(p * 1.15 / 5 + 0.5) * 5)
def tat(n):
    n = int(n)
    return ('1 Day' if n <= 1 else '2-3 Days' if n <= 3 else '3-5 Days' if n <= 5 else '1 Week' if n <= 8
            else '1-2 Weeks' if n <= 14 else '2-4 Weeks')
def region(r):
    r = (r or 'Global').split(',')[-1].strip()
    return {'United Kingdom': 'UK'}.get(r, r) or 'Global'
rows = [r for r in inv if r['price'].replace('.', '').isdigit() and r['tat'].isdigit() and r['da'].isdigit() and r['dr'].replace('.','').isdigit()]
must = {'business insider africa', 'ok! magazine', 'hollywood life', 'digital trends', 'mashable (nl)', 'forbes',
        'reuters', 'usa today', 'techcrunch', 'ap news', 'entrepreneur (uk)', 'yahoo finance / ap news / benzinga'}
rows.sort(key=lambda r: (-int(r['da']), -int(float(r['dr'] or 0)), float(r['price'])))
picked, per = [], collections.Counter()
for r in rows:
    k = r['publication'].lower()
    if k in must and per[k] < 2: picked.append(r); per[k] += 1
for r in rows:
    k = r['publication'].lower()
    if r in picked: continue
    if len(picked) >= 380: break
    if per[k] < 2: picked.append(r); per[k] += 1
out = [['Name', 'URL', 'Price', 'DA', 'DR', 'TAT', 'Region', 'Sponsored', 'DoFollow', 'Notes']]
for r in picked:
    note = r['tags'].replace(', Listicle available', '').replace('6 Month Lifespan', '').strip(' ,')
    out.append([r['publication'], r['url'].rstrip('/'), ours(float(r['price'])), r['da'], int(float(r['dr'] or r['da'])), tat(r['tat']),
                region(r['region']), {'Sponsored': 'Yes', 'Discrete': 'Discrete'}.get(r['sponsored'], 'No'),
                'Yes' if r['dofollow'] == 'Dofollow' else 'No', note])
# Home-page offer shown on sample hero (not in the table): Yahoo Finance press release, sample $150
out.insert(1, ['Yahoo Finance', 'finance.yahoo.com', ours(150), 93, 94, '2-3 Days', 'USA', 'Yes', 'No', 'Press Release'])
csv.writer(open('data/publications.csv', 'w', newline='')).writerows(out)
ids = {r['srno'] for r in picked}
log = [['srno', 'publication', 'category', 'sample_price_usd', 'our_price_usd', 'published_on_site']]
for r in inv:
    if r['price'].replace('.', '').isdigit():
        p = float(r['price']); log.append([r['srno'], r['publication'], r['tags'], p, ours(p), 'yes' if r['srno'] in ids else 'no'])
csv.writer(open('content-work/price-log.csv', 'w', newline='')).writerows(log)
log.append(['hero-offer','Yahoo Finance','Press Release',150.0,ours(150),'yes'])
csv.writer(open('content-work/price-log.csv', 'w', newline='')).writerows(log)
print(len(out) - 1, 'rows published;', len(log) - 1, 'in log')
