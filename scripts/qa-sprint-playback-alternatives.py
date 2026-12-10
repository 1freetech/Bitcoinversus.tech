"""Read-only ordinary player QA in small batches; no login or restriction bypass."""
import argparse,json,pathlib,re,urllib.parse,urllib.request
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
ap=argparse.ArgumentParser()
ap.add_argument("--batch",type=int,required=True,choices=range(1,6))
batch=ap.parse_args().batch
OUT=ROOT/f"build/sprint-playback-{batch}";OUT.mkdir(parents=True,exist_ok=True)
rows=json.loads((D/"media-recovery-checkpoint.json").read_text())["stories"][(batch-1)*5:batch*5]
def fetch_json(url):
    req=urllib.request.Request(url,headers={"User-Agent":"BitcoinVersus.tech editorial QA"})
    with urllib.request.urlopen(req,timeout=12) as response:
        return response.status,json.loads(response.read(2000000))
def evidence(page):
    try:return {"title":page.title(),"body_sample":page.locator("body").inner_text(timeout=3000)[:500]}
    except Exception:return {}
def play(page,url):
    result={"url":url,"verified":False}
    try:
        resp=page.goto(url,wait_until="domcontentloaded",timeout=15000)
        result["http"]=resp.status if resp else None
        # Ordinary public page playback only. Never circumvent sign-in, region, age, bot or other restrictions.
        player=page.locator("video").first
        player.wait_for(state="attached",timeout=7000)
        if player.evaluate("v=>v.paused"):
            for selector in [".ytp-large-play-button",".ytp-play-button"]:
                loc=page.locator(selector).first
                if loc.is_visible():
                    loc.click(timeout=3000);break
        page.wait_for_function("()=>{let v=document.querySelector('video');return v&&!v.paused&&v.currentTime>0.5}",timeout=10000)
        before=player.evaluate("v=>v.currentTime")
        page.wait_for_function("(t)=>{let v=document.querySelector('video');return v&&!v.paused&&v.currentTime>t+1}",arg=before,timeout=7000)
        result.update(verified=True,before=before,after=player.evaluate("v=>v.currentTime"))
    except Exception as e:
        result["reason"]=str(e)[:240];result.update(evidence(page))
    finally:
        try:page.goto("about:blank",timeout=2000)
        except Exception:pass
    return result
reports=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    context=browser.new_context(viewport={"width":1100,"height":800},locale="en-US")
    page=context.new_page()
    for row in rows:
        n=row["number"];u=row["video"]["url"];vid=re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})",u).group(1)
        v={"story":n,"url":u,"spoken_english":"unverified","ordinary_watch":None,"standard_embed":None}
        try:
            status,meta=fetch_json("https://www.youtube.com/oembed?"+urllib.parse.urlencode({"url":u,"format":"json"}))
            v["oembed"]={"http":status,"title":meta.get("title"),"author_name":meta.get("author_name")}
        except Exception as e:v["oembed_error"]=str(e)[:200]
        v["ordinary_watch"]=play(page,u)
        # Standard provider embed is a different supported surface; watch-page success is not embed success.
        v["standard_embed"]=play(page,"https://www.youtube.com/embed/"+vid)
        s=row["social"];su=s["url"];social={"story":n,"provider":s["provider"],"url":su,"native_render":"unverified"}
        try:
            if s["provider"]=="linkedin":
                ident=re.search(r"-activity-(\d+)-",su).group(1)
                resp=page.goto("https://www.linkedin.com/embed/feed/update/urn:li:activity:"+ident,wait_until="domcontentloaded",timeout=15000)
                social["http"]=resp.status if resp else None
                social.update(evidence(page))
            elif s["provider"]=="reddit":
                status,meta=fetch_json("https://www.reddit.com/oembed?"+urllib.parse.urlencode({"url":su,"format":"json"}))
                social["oembed"]={"http":status,"title":meta.get("title"),"author_name":meta.get("author_name"),"html_present":bool(meta.get("html"))}
                resp=page.goto(su,wait_until="domcontentloaded",timeout=15000)
                social["http"]=resp.status if resp else None
                social.update(evidence(page))
        except Exception as e:social["reason"]=str(e)[:240]
        reports.append({"video":v,"social":social})
    context.close();browser.close()
report={"batch":batch,"stories":reports,"watch_time_advance":sum(x["video"]["ordinary_watch"]["verified"] for x in reports),"embed_time_advance":sum(x["video"]["standard_embed"]["verified"] for x in reports),"spoken_english_certified":0,"publication_ready":False}
(OUT/"report.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
