import urllib.request,json,pathlib,re
from bs4 import BeautifulSoup
urls={48305:"https://bitcoinversus.tech/2026/12/10/eswatini-rstp-data-center-parliament-disruption-december-2026/",48306:"https://bitcoinversus.tech/2026/12/10/morocco-accuray-helix-ct-guided-radiotherapy-december-2026/",48307:"https://bitcoinversus.tech/2026/12/10/poland-pge-656mw-battery-pumped-hydro-eib-december-2026/",48308:"https://bitcoinversus.tech/2026/12/10/estonia-elering-5400-mva-data-center-grid-applications-december-2026/",48309:"https://bitcoinversus.tech/2026/12/10/cyprus-winter-grid-strain-120mw-energy-storage-december-2026/"}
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
p=pathlib.Path("qa/country-media/48305-48309/publication-verification.json");p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(rows,indent=2,ensure_ascii=False)+"\n");print(json.dumps(rows,indent=2,ensure_ascii=False))
