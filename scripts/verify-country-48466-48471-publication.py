import urllib.request,json,pathlib,re
from bs4 import BeautifulSoup
urls={48466:"https://bitcoinversus.tech/2026/12/10/uzbekistan-wind-generation-22-3-gwh-december-2026/",48468:"https://bitcoinversus.tech/2026/12/10/mozambique-investment-map-54-6-billion-energy-infrastructure-december-2026/",48469:"https://bitcoinversus.tech/2026/12/10/timor-leste-bobibos-rice-straw-biofuel-december-2026/",48470:"https://bitcoinversus.tech/2026/12/10/trinidad-tobago-three-desalination-plants-idb-december-2026/",48471:"https://bitcoinversus.tech/2026/12/10/malaysia-data-center-power-allocation-phantom-demand-december-2026/"}
rows=[]
for id,url in urls.items():
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 (compatible; editorial QA)"})
        with urllib.request.urlopen(req,timeout=20) as r:
            status=r.status;final=r.geturl();s=BeautifulSoup(r.read(),"html.parser")
        canonical=s.select_one('link[rel=canonical]')
        title=s.select_one('h1')
        og=s.select_one('meta[property="og:title"]')
        document_title=s.title.get_text(' ',strip=True) if s.title else None
        og_title=og.get('content') if og else None
        article=s.select_one('article') or s
        rows.append({"id":id,"status":status,"url":final,"canonical":canonical.get("href") if canonical else None,"h1":title.get_text(" ",strip=True) if title else None,"og_title":og_title,"document_title":document_title,"video_iframes":len(article.select('iframe[src*="youtube"],iframe[src*="youtu.be"]')),"social_blocks":len(article.select('.is-provider-reddit,.is-provider-bluesky')),"linkedin_blocks":len(article.select('.is-provider-linkedin')),"images":len(article.select('img')),"public_verified":status==200 and final.rstrip("/")==url.rstrip("/") and canonical and canonical.get("href","").rstrip("/")==url.rstrip("/") and bool(og_title or document_title) and len(article.select('iframe[src*="youtube"],iframe[src*="youtu.be"]'))==1})
    except Exception as e: rows.append({"id":id,"error":str(e),"public_verified":False})
p=pathlib.Path("qa/country-media/48466-48471/publication-verification.json");p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(rows,indent=2,ensure_ascii=False)+"\n");print(json.dumps(rows,indent=2,ensure_ascii=False))
