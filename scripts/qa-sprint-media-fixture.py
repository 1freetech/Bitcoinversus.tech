"""CI-only fixture: use review assets inside all 25 draft routes. Never deploy.
Run after qa-sprint-routes.py prepare; only the ephemeral snapshot/public dir change."""
import html, json, pathlib, re, shutil
from PIL import Image

ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
SNAP=ROOT/"src/data/wp-snapshot.json"
INPUT=ROOT/"build/sprint-media-input"
PUBLIC=ROOT/"public/__sprint_review"
OUT=ROOT/"build/sprint-media-qa"
OUT.mkdir(parents=True,exist_ok=True)
PUBLIC.mkdir(parents=True,exist_ok=True)
record=json.loads((D/"photo-retest-final-checkpoint.json").read_text())
media=json.loads((D/"media-recovery-checkpoint.json").read_text())
charts=json.loads((D/"smartchart-release-review.json").read_text())
rows=json.loads((D/"manifest.json").read_text())["slots"]
data=json.loads(SNAP.read_text())
by_id={p["id"]:p for p in data["posts"]}
photo_assets={(a["story"],a["kind"]):a for a in record["assets"] if a["status"]=="review_rendered"}
chart_data={s["number"]:s for s in charts["selections"] if s.get("dataset")}
media_data={s["number"]:s for s in media["stories"]}
credit_data={(a["story"],a["kind"]):a for a in json.loads((D/"publication-photo-attribution.json").read_text())["entries"]}
esc=html.escape

def asset(filename):
    matches=list(INPUT.rglob(filename))
    if len(matches)!=1:raise ValueError(f"{filename}: expected one file, got {len(matches)}")
    f=matches[0]
    with Image.open(f) as im:
        im.load()
        if im.format!="WEBP":raise ValueError(f"Not WebP: {filename}")
        size=list(im.size)
    shutil.copyfile(f,PUBLIC/f.name)
    return "/__sprint_review/"+f.name,size

def safe_link(url,label):
    if not isinstance(url,str) or not url.startswith("https://"):
        return esc(str(label))
    return f'<a href="{esc(url,quote=True)}">{esc(str(label))}</a>'

def credit(a):
    a=credit_data.get((a["story"],a["kind"]),a)
    title=a.get("title",a.get("file_title","")).removeprefix("File:")
    return f'{esc(a.get("caption",a.get("context_caption","Contextual archival photograph.")))} {esc(title)} — {esc(a.get("creator",""))}; {safe_link(a.get("license_url"),a.get("license","source terms"))}; {safe_link(a.get("source_url",a.get("file_page")),"source")}. {esc(a.get("modifications","Resized and watermarked."))} {esc(a.get("adaptation_terms",""))}'

def figure(src,size,caption,kind,alt,srcset=None):
    pic=f'<img src="{esc(src,quote=True)}" width="{size[0]}" height="{size[1]}" alt="{esc(alt,quote=True)}" loading="lazy" decoding="async" style="max-width:100%;height:auto;display:block"/>'
    if srcset:
        pic=f'<picture><source media="(max-width: 600px)" srcset="{esc(srcset,quote=True)}"/>{pic}</picture>'
    return f'<figure data-review-kind="{kind}" style="margin:1rem 0;max-width:100%">{pic}<figcaption><em>{caption}</em></figcaption></figure>'

def insert_sections(body,blocks):
    # Insert adjacent to relevant sections. Never stack blocks at end of an article.
    parts=re.split(r"(?=<h2(?:\s|>))",body)
    if len(parts)<3:raise ValueError("Insufficient narrative sections")
    # Never put a media block in the related reading or source footer.
    eligible=[i for i,x in enumerate(parts) if not re.match(r"<h2[^>]*>Related technical reading",x,re.I)]
    used=set()
    for preferred,kind,block in blocks:
        candidates=[preferred]+[x for x in eligible if x!=preferred]
        valid=[x for x in candidates if x in eligible and x not in used]
        if not valid:raise ValueError("No distinct section for review asset")
        x=valid[0];used.add(x);parts[x]+=block+"\n"
    return "".join(parts),sorted(used)

report=[]
for row in rows:
    n=row["number"];p=by_id[90000000+n]
    if n==1:
        cover,size=asset("story-01-cover-REVIEW.webp")
        cover_caption="Archival NASA photograph of Chandra following deployment, July 23, 1999; NASA / STS-93 Cady Coleman. Not a photograph of the black holes."
    else:
        a=photo_assets[(n,"cover")]
        cover,size=asset(a["filename"]);cover_caption=credit(a)
    assert size==[1200,630],(n,size)
    p["_embedded"]["wp:featuredmedia"]=[{"source_url":cover,"alt_text":html.unescape(re.sub(r"<[^>]+>","",cover_caption))}]
    p["featured_media"]=92000000+n
    blocks=[];kinds=[]
    if n==1:
        u,z=asset("story-01-xray-REVIEW.webp")
        blocks.append((2,"observation",figure(u,z,"False-color Chandra X-ray observation of MG B2016+112. NASA/CXC/SAO/D. Schwartz et al.; processing NASA/CXC/SAO/N. Wolk. Scientific image, not an optical photograph.","observation","Chandra X-ray observation")))
        kinds.append("observation")
    a=credit_data[(n,"photo")]
    u,z=asset(a["filename"])
    blocks.append((2,"photo",figure(u,z,credit(a),"photo",a["caption"])))
    kinds.append("photo")
    if n in chart_data:
        s=chart_data[n]
        u,z=asset(f"qa-chart-{n:02}-REVIEW.webp")
        mobile,ms=asset(f"qa-chart-{n:02}-MOBILE-REVIEW.webp")
        note=esc(s["dataset"]["note"])+" "+safe_link(s.get("source"),"Source")+". SmartChart selection; review rendering."
        blocks.append((1,"chart",figure(u,z,note,"chart",s["reason"],mobile)))
        kinds.append("chart")
    # Only exact video candidates are previewed; playback/language remain unverified.
    candidate=media_data.get(n,{}).get("video",{})
    video_url=candidate.get("url","")
    match=re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})",video_url)
    if match:
        src="https://www.youtube-nocookie.com/embed/"+match.group(1)
        cap=esc(candidate.get("caption","Contextual video."))
        frame=f'<figure data-review-kind="video" style="margin:1rem 0;max-width:100%"><iframe src="{src}" title="Contextual video" loading="lazy" style="width:100%;aspect-ratio:16/9;border:0" allowfullscreen></iframe><figcaption><em>{cap} {safe_link(video_url,"Original video")}</em></figcaption></figure>'
        blocks.append((0,"video",frame));kinds.append("video")
    if media_data.get(n,{}).get("social"):
        social=media_data.get(n,{}).get("social",{})
        url=social.get("url","")
        match=re.search(r"-activity-(\d+)-",url)
        if match:
            frame=f'<figure data-review-kind="social" style="margin:1rem 0;max-width:100%"><iframe title="Contextual LinkedIn post" src="https://www.linkedin.com/embed/feed/update/urn:li:activity:{match.group(1)}" loading="lazy" style="width:100%;height:500px;border:0"></iframe><figcaption><em>{esc(social.get("caption",""))} {safe_link(url,"Original post")}</em></figcaption></figure>'
            blocks.append((3,"social",frame));kinds.append("social")
        elif social.get("provider")=="reddit" and re.fullmatch(r"https://www\.reddit\.com/r/[^/]+/comments/[A-Za-z0-9]+/[^/]+/",url):
            frame=f'<figure data-review-kind="social" style="margin:1rem 0;max-width:100%"><blockquote class="reddit-embed-bq" data-embed-height="240"><a href="{esc(url,quote=True)}">View original Reddit discussion</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script><figcaption><em>{esc(social.get("caption",""))} {safe_link(url,"Original post")}</em></figcaption></figure>'
            blocks.append((3,"social",frame));kinds.append("social")
    assert all(k in kinds for k in ("photo","video","social")), (n,kinds)
    body,sections=insert_sections(p["content"]["rendered"],blocks) if blocks else (p["content"]["rendered"],[])
    p["content"]["rendered"]='<p class="review-cover-credit"><em>'+cover_caption+"</em></p>\n"+body
    report.append({"number":n,"route":p["link"].removeprefix("https://bitcoinversus.tech"),"cover":cover,"media_kinds":kinds,"sections":sections})
SNAP.write_text(json.dumps(data,ensure_ascii=False))
(OUT/"expected.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({"covers":len(report),"photos":sum("photo" in x["media_kinds"] for x in report),"observation":sum("observation" in x["media_kinds"] for x in report),"charts":sum("chart" in x["media_kinds"] for x in report),"video_candidates":sum("video" in x["media_kinds"] for x in report),"social_candidates":sum("social" in x["media_kinds"] for x in report),"publication_ready":False},indent=2))
