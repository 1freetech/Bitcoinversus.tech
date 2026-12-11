import json,pathlib,urllib.request,hashlib,concurrent.futures,io
from bs4 import BeautifulSoup
from PIL import Image
root=pathlib.Path("qa/country-media/48627-48632")
data=json.loads((root/"verification-input.json").read_text())
ua="Mozilla/5.0 (compatible; BitcoinVersus editorial QA)"
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":ua}),timeout=18) as r:return r.status,r.geturl(),r.read()
def article(item):
    try:
        status,url,body=fetch(item["url"])
        s=BeautifulSoup(body,"html.parser"); c=s.select_one('link[rel=canonical]'); h=s.select('h1'); og=s.select_one('meta[property="og:title"]')
        title=og.get("content","") if og else ""
        heading=[x.get_text(" ",strip=True) for x in h]
        return {**item,"status":status,"canonical":c.get("href") if c else None,"h1":heading,"title":title,"title_match":any(x==title for x in heading),"public_verified":status==200 and url.rstrip("/")==item["url"].rstrip("/") and c is not None and c.get("href","").rstrip("/")==item["url"].rstrip("/") and bool(title),"youtube_iframes":len(s.select('iframe[src*="youtube"],iframe[src*="youtu.be"]')),"social_blocks":len(s.select('.is-provider-reddit,.is-provider-bluesky')),"linkedin_blocks":len(s.select('.is-provider-linkedin'))}
    except Exception as e:return {**item,"error":str(e),"public_verified":False}
def asset(item):
    try:
        status,url,body=fetch(item["url"]); digest=hashlib.sha256(body).hexdigest()
        im=Image.open(io.BytesIO(body));im.load()
        return {**item,"status":status,"actual_sha256":digest,"exact":digest==item["sha256"],"format":im.format,"size":list(im.size)}
    except Exception as e:return {**item,"error":str(e),"exact":False}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    pages=list(pool.map(article,data["new"]+data["prior"]))
    assets=list(pool.map(asset,data["assets"]))
out={"pages":pages,"assets":assets}
(root/"publication-verification.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(out,indent=2,ensure_ascii=False))
