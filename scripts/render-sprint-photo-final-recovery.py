"""Four targeted archival-photo replacements; no publishing or approval claims."""
import importlib.util, pathlib, json, hashlib, io
from PIL import Image, ImageOps, ImageDraw
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("photo",ROOT/"scripts/render-sprint-photo-batch.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
OUT=ROOT/"build/sprint-final-photo-review";OUT.mkdir(parents=True,exist_ok=True)
targets=[
(1,["Chandra X-ray Observatory inside the Space Shuttle payload bay.jpg"],"NASA archival image of Chandra in Columbia's payload bay on July 17, 1999; not a photograph of black holes."),
(4,["CD-CX10RFW quadrotor board 3.jpg","MATEKSys F405-WSE FC.jpg"],"Historical quadrotor electronics/flight controller, not ZenaTech's announced AI chip."),
(12,["Emulex OCe14102-NX 10gbe nic.jpg","Qle3442-cu 10gbe nic.jpg"],"Historical dual-port 10 Gigabit Ethernet adapter with SFP+ connectors, not an 800 Gbps AI adapter or a market-revenue measurement."),
(17,["Transformer at substation.jpg","Substation CCVT.jpg"],"Conventional substation electrical transformer; not Enphase's solid-state transformer.")
]
raw=mod.get(mod.MARK,4000000)
with Image.open(io.BytesIO(raw)) as im:
    assert im.format=="PNG" and im.size==(2172,724)
    mark=im.convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
used=set();rows=[];thumbs=[]
for n,names,caption in targets:
    r={"story":n,"kind":"photo","caption":caption,"status":"blocked","attempts":[]}
    for name in names:
        try:
            im,p=mod.choose(name,used);used.add(p["file_title"])
            canvas=Image.new("RGB",(1200,800),"black")
            pic=ImageOps.contain(im,(1200,800),Image.Resampling.LANCZOS)
            canvas.paste(pic,((1200-pic.width)//2,(800-pic.height)//2))
            canvas.paste(mark,(12,728))
            dest=OUT/f"story-{n:02}-photo-FINAL-REVIEW.webp"
            canvas.save(dest,"WEBP",lossless=True,method=6)
            with Image.open(dest) as v:
                v.load();assert v.format=="WEBP" and v.size==(1200,800)
                assert v.crop((12,728,192,788)).tobytes()==mark.tobytes()
                preview=v.copy();preview.thumbnail((580,360));thumbs.append((n,preview))
            r.update(p,filename=dest.name,dimensions=[1200,800],status="review_rendered",watermark_pixel_match=True,overlays_applied=1)
            break
        except Exception as e:r["attempts"].append({"file":name,"error":str(e)})
    rows.append(r)
if thumbs:
    sheet=Image.new("RGB",(1200,395*((len(thumbs)+1)//2)),"#222222");d=ImageDraw.Draw(sheet)
    for i,(n,im) in enumerate(thumbs):
        x=i%2*600;y=i//2*395;sheet.paste(im,(x,y));d.text((x+8,y+365),f"Story {n:02}",fill="white")
    sheet.save(OUT/"contact-sheet.jpg",quality=90)
report={"assets":rows,"watermark_sha256":hashlib.sha256(raw).hexdigest(),"rendered":sum(r["status"]=="review_rendered" for r in rows),"publication_ready":False}
(OUT/"report.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
