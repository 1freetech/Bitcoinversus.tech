"""Isolated, nonpublishing photo QA: Commons source candidates, provenance, WebP."""
import argparse, hashlib, html, io, json, pathlib, re, time, urllib.parse, urllib.request
from PIL import Image, ImageOps, ImageDraw
ROOT=pathlib.Path(__file__).resolve().parents[1]
SPRINT=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
API="https://commons.wikimedia.org/w/api.php"
MARK="https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
UA="BitcoinVersus.tech editorial image QA/1.0 (https://bitcoinversus.tech/)"
def get(url,limit=18000000):
    p=urllib.parse.urlparse(url)
    if p.scheme!="https" or p.hostname not in ("commons.wikimedia.org","upload.wikimedia.org","bitcoinversus.tech"):
        raise ValueError("Unexpected download origin")
    req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=20) as response:
        end=urllib.parse.urlparse(response.url)
        if end.scheme!="https" or end.hostname not in ("commons.wikimedia.org","upload.wikimedia.org","bitcoinversus.tech"):
            raise ValueError("Unexpected redirect origin")
        raw=response.read(limit+1)
    if len(raw)>limit: raise ValueError("Oversized response")
    return raw
def clean(x):
    return html.unescape(re.sub(r"<[^>]*>"," ",str(x))).strip()
def meta(i,k):
    return clean(i.get("extmetadata",{}).get(k,{}).get("value",""))
def api(q):
    args={"action":"query","format":"json","formatversion":"2","titles":"File:"+q,
          "prop":"imageinfo","iiprop":"url|mime|size|extmetadata","iiurlwidth":"1280"}
    return json.loads(get(API+"?"+urllib.parse.urlencode(args),5000000)).get("query",{}).get("pages",[])
def license_ok(i):
    name=meta(i,"LicenseShortName"); url=meta(i,"LicenseUrl")
    # Review assets only; any ShareAlike adaptation must preserve the license and attribution.
    if name in ("Public domain","PDM","CC0","CC0 1.0"): return True
    return bool(re.fullmatch(r"CC BY(?:-SA)? (?:2\.0|2\.5|3\.0|4\.0)",name) and re.match(r"https?://creativecommons\.org/licenses/by(?:-sa)?/",url))
def choose(query,used):
    pages=api(query)
    excluded=re.compile(r"\b(?:logo|diagram|illustration|screenshot|rendering|rendered|mockup|ai.generated|map|chart|icon|poster|drawing|flag|painting|collage|simulation|schematic)\b",re.I)
    for p in sorted(pages,key=lambda p:p.get("index",999)):
        title=p.get("title",""); ii=p.get("imageinfo",[])
        if not ii: continue
        i=ii[0]; description=meta(i,"ImageDescription")
        reason=None
        if title in used: reason="already used in this batch"
        elif excluded.search(title) or excluded.search(description[:250]): reason="excluded nonphotographic terms"
        elif i.get("mime")!="image/jpeg" or i.get("width",0)<800 or i.get("height",0)<450: reason="format or size"
        elif not license_ok(i): reason="license not on approved list"
        elif not meta(i,"Artist"): reason="missing creator"
        elif meta(i,"Restrictions").strip().lower() not in ("", "none", "no", "false"): reason="rights restrictions present"
        if reason:
            print("Candidate rejected",title,reason,flush=True); continue
        for url in dict.fromkeys(x for x in (i.get("thumburl"), i.get("url")) if x):
            try:
                raw=get(url)
                with Image.open(io.BytesIO(raw)) as im:
                    if im.format!="JPEG": raise ValueError("Downloaded file is not JPEG")
                    image=ImageOps.exif_transpose(im).convert("RGB")
                return image,{"file_title":title,"file_page":i.get("descriptionurl"),"image_url":url,
                 "original_url":i.get("url"),"creator":meta(i,"Artist"),"license":meta(i,"LicenseShortName"),
                 "license_url":meta(i,"LicenseUrl"),"credit":meta(i,"Credit"),"description":description[:1200],
                 "sha256_source":hashlib.sha256(raw).hexdigest()}
            except Exception as e:
                print("Candidate download skipped",title,str(e),flush=True)
    raise ValueError("No candidate passed preliminary license, format and metadata filters")
def run():
    ap=argparse.ArgumentParser();ap.add_argument("--batch",type=int,required=True,choices=range(1,5));args=ap.parse_args()
    out=ROOT/f"build/sprint-photo-batch-{args.batch}";out.mkdir(parents=True,exist_ok=True)
    rows=json.loads((SPRINT/"photo-candidate-batches.json").read_text())["candidates"]
    selected=rows[(args.batch-1)*6:args.batch*6]
    report={"batch":args.batch,"publication_ready":False,"assets":[]}
    try:
        raw=get(MARK,4000000)
        with Image.open(io.BytesIO(raw)) as orig:
            if orig.format!="PNG" or orig.size!=(2172,724): raise ValueError("Approved watermark metadata mismatch")
            orig.load();mark=orig.convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
        report["watermark_sha256"]=hashlib.sha256(raw).hexdigest()
        used=set(); sheets=[]
        for row in selected:
            for kind in ("cover","photo"):
                item={"story":row["number"],"kind":kind,"query":row[kind+"_query"],"context_caption":row["caption"]}
                try:
                    exacts=row.get(kind+"_files") or [row.get(kind+"_file")]
                    failures=[]
                    for exact in filter(None,exacts):
                        try:
                            image,provenance=choose(exact,used)
                            item["exact_file"]=exact
                            break
                        except Exception as exc:
                            failures.append({"file":exact,"error":str(exc)})
                    else:
                        item["attempts"]=failures
                        raise ValueError("All exact named candidates blocked; no generic fallback")
                    item["attempts"]=failures
                    used.add(provenance["file_title"])
                    # Preserve geometry, no synthetic reconstruction; contain on black.
                    size=(1200,630) if kind=="cover" else (1200,800)
                    im=ImageOps.contain(image,size,Image.Resampling.LANCZOS)
                    canvas=Image.new("RGB",size,"black")
                    canvas.paste(im,((size[0]-im.width)//2,(size[1]-im.height)//2))
                    canvas.paste(mark,(12,size[1]-72))
                    filename=f"story-{row['number']:02}-{kind}-REVIEW.webp"
                    target=out/filename;canvas.save(target,"WEBP",quality=88,method=6)
                    with Image.open(target) as v:
                        v.load()
                        if v.format!="WEBP" or v.size!=size: raise ValueError("WebP readback failed")
                        preview=v.copy();preview.thumbnail((580,360))
                    sheets.append((filename,preview))
                    item.update(provenance,filename=filename,dimensions=list(size),overlays_applied=1,
                                bytes=target.stat().st_size,status="review_rendered",
                                modifications="Fit on black background, one site watermark, WebP compression",
                                approval="Human visual review, exact relevance, pre-existing branding, attribution and rights review required; ShareAlike assets must retain corresponding adaptation license and trademark separation")
                except Exception as e:
                    item.update(status="blocked",error=str(e))
                report["assets"].append(item)
                time.sleep(1)
        if sheets:
            sheet=Image.new("RGB",(1200,395*((len(sheets)+1)//2)),"#222222");d=ImageDraw.Draw(sheet)
            for k,(name,im) in enumerate(sheets):
                x=k%2*600;y=k//2*395;sheet.paste(im,(x,y));d.text((x+8,y+365),name,fill="white")
            sheet.save(out/"contact-sheet.jpg",quality=88)
    except Exception as e: report["fatal_error"]=str(e)
    finally:
        (out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
        print(json.dumps(report,indent=2))
if __name__=="__main__": run()
