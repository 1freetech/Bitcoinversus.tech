"""Read-only external checks for the 25-story sprint. No credentials or posting.
A reachable page or oEmbed response is not playback. Actual time advancement is required."""
import concurrent.futures, json, pathlib, re, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
OUT=ROOT/"build/sprint-external-qa"
OUT.mkdir(parents=True,exist_ok=True)
rows=json.loads((D/"manifest.json").read_text())["slots"]
media=json.loads((D/"media-recovery-checkpoint.json").read_text())["stories"]
urls={}
for r in rows:
    for u in re.findall(r'\]\((https://bitcoinversus\.tech/\d{4}/\d{2}/\d{2}/[^)\s]+)\)',(ROOT/r["path"]).read_text()):
        urls.setdefault(u,[]).append(r["number"])
def probe(item):
    url,stories=item
    result={"url":url,"stories":stories,"status":"unverified"}
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"BitcoinVersus.tech editorial link QA"})
        with urllib.request.urlopen(req,timeout=12) as res:
            final=res.geturl(); status=res.status
            body=res.read(1500000).decode("utf-8",errors="replace")
        result.update(http=status,final_url=final)
        canonical=re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']+)',body,re.I)
        if not canonical:
            canonical=re.search(r'<link\b[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\']canonical["\']',body,re.I)
        result["canonical"]=canonical.group(1) if canonical else None
        if status==200 and final.rstrip("/")==url.rstrip("/") and result["canonical"] and result["canonical"].rstrip("/")==url.rstrip("/"):
            result["status"]="verified"
        else:result["reason"]="final URL or canonical does not match"
    except Exception as e:result["reason"]=str(e)[:240]
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    links=list(ex.map(probe,urls.items()))
videos=[];social=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    context=browser.new_context(viewport={"width":960,"height":720},locale="en-US")
    page=context.new_page()
    for r in media:
        v=r.get("video",{});u=v.get("url","")
        m=re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})",u)
        if not m:continue
        result={"story":r["number"],"url":u,"playback":"unverified","spoken_english":"unverified"}
        try:
            # Check the actual official embed and use its ordinary play control.
            page.goto("https://www.youtube-nocookie.com/embed/"+m.group(1),wait_until="domcontentloaded",timeout=20000)
            page.locator(".ytp-large-play-button").click(timeout=7000)
            page.wait_for_function("() => {const v=document.querySelector('video');return v && !v.paused && v.currentTime>0.5}",timeout=12000)
            before=page.locator("video").evaluate("v=>v.currentTime")
            page.wait_for_function("(t)=>{const v=document.querySelector('video');return v && !v.paused && v.currentTime>t+1}",arg=before,timeout=10000)
            after=page.locator("video").evaluate("v=>v.currentTime")
            result.update(playback="verified_time_advance",before=before,after=after)
        except Exception as e:
            result["reason"]=str(e)[:240]
        finally:
            videos.append(result)
            try:page.goto("about:blank",timeout=3000)
            except Exception:pass
        # Browser timing does not establish English speech.
    for r in media:
        u=(r.get("social") or {}).get("url","");m=re.search(r"-activity-(\d+)-",u)
        if not m:continue
        result={"story":r["number"],"url":u,"native_render":"unverified"}
        try:
            resp=page.goto("https://www.linkedin.com/embed/feed/update/urn:li:activity:"+m.group(1),wait_until="domcontentloaded",timeout=15000)
            result["http"]=resp.status if resp else None
            result["title"]=page.title()
            result["text_sample"]=page.locator("body").inner_text(timeout=5000)[:600]
            # A page body is evidence only; verify the individual post visually before certifying.
        except Exception as e:result["reason"]=str(e)[:240]
        social.append(result)
    context.close();browser.close()
report={"scope":"External link canonical probes, ordinary official embedded video playback attempt, social body evidence; no audio language or final publication certification","unique_urls":len(urls),"link_placements":sum(map(len,urls.values())),"links_verified":sum(x["status"]=="verified" for x in links),"links":links,"videos":videos,"social":social,"publication_ready":False}
(OUT/"report.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
