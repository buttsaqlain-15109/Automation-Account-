import re, json, sys, urllib.request, concurrent.futures as cf
from html.parser import HTMLParser
OUT=sys.argv[1]
def get(u):
    for _ in range(3):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
            return urllib.request.urlopen(r,timeout=30).read().decode("utf-8","replace")
        except Exception as e: err=str(e)
    return None
def locs(x): return re.findall(r"<loc>([^<]+)</loc>",x)
urls=[]
for s in ["page","product","post","category"]:
    urls+=[(s,u) for u in locs(get(f"https://digital-pr.ai/{s}-sitemap.xml"))]
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.cur=None; s.buf=[]; s.items=[]; s.title=""; s.meta={}; s.skip=0; s.ld=None; s.lds=[]; s.links=set(); s.prices=[]; s.inprice=False
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in("script","style","noscript","svg"):
            s.skip+=1
            if t=="script" and a.get("type")=="application/ld+json": s.ld=[]
        if t=="meta":
            k=a.get("name") or a.get("property")
            if k: s.meta[k]=a.get("content","")
        if t=="a" and a.get("href"): s.links.add(a["href"])
        if t in("h1","h2","h3","h4","title"): s.cur=t; s.buf=[]
        if "woocommerce-Price-amount" in (a.get("class") or ""): s.inprice=True; s.pbuf=[]
    def handle_endtag(s,t):
        if t in("script","style","noscript","svg"):
            s.skip-=1
            if t=="script" and s.ld is not None: s.lds.append("".join(s.ld)); s.ld=None
        if s.cur==t:
            txt=" ".join("".join(s.buf).split())
            if t=="title": s.title=txt
            elif txt: s.items.append((t,txt))
            s.cur=None
        if t=="bdi" and s.inprice: s.prices.append("".join(s.pbuf).strip()); s.inprice=False
    def handle_data(s,d):
        if s.ld is not None: s.ld.append(d)
        if s.skip: return
        if s.cur: s.buf.append(d)
        if s.inprice: s.pbuf.append(d)
def one(t):
    kind,u=t; h=get(u)
    if h is None: return {"url":u,"kind":kind,"error":"fetch failed"}
    p=P(); p.feed(h)
    types=[]
    for l in p.lds:
        try:
            j=json.loads(l)
            def walk(o):
                if isinstance(o,dict):
                    if "@type" in o: types.append(str(o["@type"]))
                    for v in o.values(): walk(v)
                elif isinstance(o,list):
                    for v in o: walk(v)
            walk(j)
        except: pass
    body=re.sub(r"<(script|style)[\s\S]*?</\1>","",h)
    text=" ".join(re.sub(r"<[^>]+>"," ",body).split())
    internal=sorted({l.split("#")[0] for l in p.links if l.startswith("https://digital-pr.ai") or l.startswith("/")})
    return {"url":u,"kind":kind,"title":p.title,"meta_description":p.meta.get("description",""),
      "og":{k:v for k,v in p.meta.items() if k.startswith("og:")},
      "headings":[{"tag":a,"text":b} for a,b in p.items],"prices":p.prices,"schema_types":sorted(set(types)),
      "internal_links":internal,"word_count":len(text.split()),
      "faq_questions":[b for a,b in p.items if b.endswith("?")]}
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(one,urls))
json.dump({"source":"https://digital-pr.ai/","pages":res},open(OUT,"w"),indent=1,ensure_ascii=False)
print(len(res),"pages;",sum(1 for r in res if "error" in r),"errors")
