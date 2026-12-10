"""Review-only mobile chart alternatives. Use real staged data, one approved mark.
Never publish; human visual QA and article rendering remain separate gates."""
import hashlib, io, json, pathlib, textwrap, urllib.request
from PIL import Image, ImageDraw, ImageFont

ROOT=pathlib.Path(__file__).resolve().parents[1]
D=ROOT/"editorial/archives/2026-12-10-25-story-sprint"
OUT=ROOT/"build/sprint-release-qa"
OUT.mkdir(parents=True,exist_ok=True)
W=720
GREEN="#39ff14"; ORANGE="#ff941f"; WHITE="#eeeeee"; MUTED="#c4c4c4"
MARK=OUT/"approved-watermark-original.png"
font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(size,bold=False):
    return ImageFont.truetype(bold_path if bold else font_path,size)
def lines(d,text,f,maxwidth):
    acc=[]; row=""
    for word in text.split():
        candidate=(row+" "+word).strip()
        if d.textlength(candidate,font=f)>maxwidth and row:
            acc.append(row);row=word
        else:row=candidate
    if row:acc.append(row)
    return acc
def fmt(x):
    return f"{x:,.1f}".rstrip("0").rstrip(".") if x%1 else f"{x:,.0f}"
titles={3:"Rural microgrid award range",8:"Quobly Series A funding",15:"Galicia initial installation estimate",17:"Current at a fixed 1 MW DC load",18:"PowerCompute monthly production",22:"Marvell active cable reach",23:"Spark P99 streaming latency"}
credits={3:"U.S. DOE · Dec 9, 2026",8:"Quobly · Dec 8, 2026",15:"Solutions30 · Dec 9, 2026",17:"Ideal calculation: 1,000,000 W / V",18:"PowerCompute · Dec 10, 2026",22:"Marvell · Dec 8, 2026",23:"Databricks · Dec 9, 2026"}
def make(s,mark):
    n=s["number"]; ds=s["dataset"]; a=ds["data"]; unit=ds["unit"]
    im=Image.new("RGB",(W,1400),"#080808");d=ImageDraw.Draw(im); y=32
    def write(t,size=30,color=WHITE,bold=False):
        nonlocal y
        f=font(size,bold)
        for l in lines(d,t,f,656):
            if d.textlength(l,font=f)>656:raise ValueError("Unwrapped text")
            d.text((32,y),l,font=f,fill=color);y+=size+9
    write(titles[n],40,WHITE,True);write(unit,28,MUTED);y+=22
    def bar(name,v,maxv,color=GREEN):
        nonlocal y
        write(name,30,WHITE,True);write(fmt(v)+" "+unit,30,color)
        d.rounded_rectangle((32,y,688,y+29),radius=4,fill="#222222")
        d.rounded_rectangle((32,y,32+656*v/maxv,y+29),radius=4,fill=color)
        y+=56
    if n in (3,15,23):
        if n==23:
            low,high=61.3,849
            assert sorted(x["p99"] for x in a)==[low,high]
            write("With async: "+fmt(low)+" ms",30,GREEN,True)
            write("Without async: "+fmt(high)+" ms",30,ORANGE,True)
        else:
            low,high=a[0]["lower"],a[0]["upper"]
            write("Lower bound: "+fmt(low),30,GREEN,True)
            write("Upper bound: "+fmt(high),30,ORANGE,True)
        scale=656/high;x0=32; yy=y+20
        d.line((x0,yy,688,yy),fill="#333333",width=5)
        d.line((x0+low*scale,yy,688,yy),fill=MUTED,width=7)
        for v,col in [(low,GREEN),(high,ORANGE)]:
            x=x0+v*scale
            d.ellipse((x-10,yy-10,x+10,yy+10),fill=col)
        y+=58;write("Scale: 0 to "+fmt(high)+" "+unit,28,MUTED)
    elif n==8:
        prior,addition,total=[x["value"] for x in a]
        assert prior+addition==total
        write("Prior financing (derived): €"+fmt(prior)+"m",30,WHITE,True)
        write("Additional capital: €"+fmt(addition)+"m",30,ORANGE,True)
        write("Expanded total: €"+fmt(total)+"m",30,GREEN,True)
        d.rectangle((32,y,32+656*prior/total,y+38),fill=GREEN)
        d.rectangle((32+656*prior/total,y,688,y+38),fill=ORANGE)
        y+=68
        write("Cumulative funding composition",28,MUTED)
    elif n==17:
        for x in a:bar(x["voltage"],round(x["current"],1),20000)
    elif n==18:
        for x in a:bar(x["period"],x["production"],10)
    elif n==22:
        for x in a:
            write(x["rate"],34,WHITE,True)
            bar("Standard",x["standard"],12)
            bar("Extended",x["extended"],12,ORANGE)
    y+=8;write(ds["note"],28,MUTED);y+=10;write(credits[n],28,MUTED)
    height=y+82
    if height>1400:raise ValueError(f"Layout overflow {n}: {height}")
    im=im.crop((0,0,W,height));im.paste(mark,(12,height-56))
    dest=OUT/f"qa-chart-{n:02}-MOBILE-REVIEW.webp"
    im.save(dest,"WEBP",lossless=True,method=6)
    with Image.open(dest) as v:
        v.load();assert v.format=="WEBP" and v.size==(W,height)
        assert v.crop((12,height-56,162,height-6)).tobytes()==mark.tobytes()
        thumb=v.copy();thumb.thumbnail((360,1000))
        thumb.save(OUT/f"qa-chart-{n:02}-360px-REVIEW.png")
    return {"story":n,"file":dest.name,"dimensions":[W,height],"watermark_pixel_match":True,"min_nominal_font_px_at_360":14,"status":"rendered, preview created; manual visual QA pending"}
raw=MARK.read_bytes()
with Image.open(io.BytesIO(raw)) as original:
    assert original.format=="PNG" and original.size==(2172,724)
    mark=original.convert("RGB").resize((150,50),Image.Resampling.LANCZOS)
data=json.loads((D/"smartchart-release-review.json").read_text())
rows=[make(s,mark) for s in data["selections"] if s.get("dataset")]
assert len(rows)==7
report={"publication_ready":False,"watermark_sha256":hashlib.sha256(raw).hexdigest(),"charts":rows,"selection_change":"Story 08 uses cumulative stacked composition instead of waterfall on the narrow mobile variant; values unchanged."}
(OUT/"mobile-chart-report.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
