import pathlib, urllib.request, urllib.parse, hashlib, io, json, re, html
from PIL import Image, ImageOps, ImageDraw, ImageFont
out=pathlib.Path("qa/country-media/48305-48309");out.mkdir(parents=True,exist_ok=True)
ua="BitcoinVersus.tech editorial QA/1.0 (https://bitcoinversus.tech/)"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":ua})
    with urllib.request.urlopen(req,timeout=25) as r: return r.read(22000000)
mark_bytes=get("https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png")
with Image.open(io.BytesIO(mark_bytes)) as im:
    assert im.size==(2172,724) and im.format=="PNG"
    mark=im.convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
sources=[
(48305,"Data Center.jpg","Dcentre racks.jpg"),
(48306,"Radiotherapie.JPG","Linear Accelerator - Elekta Compact model.jpg"),
(48307,"Hydroelectric power plant in Zarnowiec.jpg","Elektrownia Szczytowo-Pompowa Żarnowiec - panoramio.jpg"),
(48308,"Soorebane tuledes.jpg","Soorebane maikuu ööl tuledes.jpg"),
(48309,"Vasilikos power station after refarbish1.jpg","Zypern 1 16 9.jpg")]
def fetch_photo(title):
    name=title.replace(" ","_"); dig=hashlib.md5(name.encode()).hexdigest()
    direct="https://upload.wikimedia.org/wikipedia/commons/"+dig[0]+"/"+dig[:2]+"/"+urllib.parse.quote(name)
    q=urllib.parse.urlencode({"action":"query","titles":"File:"+title,"prop":"imageinfo","iiprop":"url|extmetadata","format":"json"})
    obj=json.loads(get("https://commons.wikimedia.org/w/api.php?"+q))
    info=next(iter(obj["query"]["pages"].values()))["imageinfo"][0]
    md=info["extmetadata"]; clean=lambda key:html.unescape(re.sub(r"<[^>]*>","",md.get(key,{}).get("value",""))).strip()
    license=clean("LicenseShortName")
    assert license.startswith(("CC BY","CC0","Public domain")),license
    author=clean("Artist")
    assert author and clean("LicenseUrl"),"missing attribution"
    data=get(info.get("url",direct));im=Image.open(io.BytesIO(data));im.load()
    return ImageOps.exif_transpose(im).convert("RGB"),{"title":title,"source":info["descriptionurl"],"author":author,"license":license,"license_url":clean("LicenseUrl"),"original_sha256":hashlib.sha256(data).hexdigest()}
def stamp(im,dest):
    y=im.height-72
    im.paste(mark,(12,y))
    im.save(dest,"WEBP",lossless=True,method=6)
    with Image.open(dest) as v:
        v.load();assert v.format=="WEBP" and v.size==im.size
        assert v.convert("RGB").crop((12,y,192,y+60)).tobytes()==mark.tobytes()
    return {"file":dest.name,"size":list(im.size),"bytes":dest.stat().st_size,"sha256":hashlib.sha256(dest.read_bytes()).hexdigest(),"watermark_pixel_match":True,"overlays":1}
rows=[]
for id,body,cover in sources:
    for kind,title,size in [("photo",body,(1200,800)),("cover",cover,(1200,630))]:
        try:
            im,meta=fetch_photo(title)
            # Preserve full composition; black letterbox is preferable to removing factual context.
            pic=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
            canvas=Image.new("RGB",size,"black")
            canvas.paste(pic,((size[0]-pic.width)//2,(size[1]-pic.height)//2))
            rows.append({"id":id,"kind":kind,"status":"rendered",**meta,**stamp(canvas,out/f"{id}-{kind}.webp")})
        except Exception as e: rows.append({"id":id,"kind":kind,"status":"blocked","title":title,"error":str(e)})
# Render two source-backed quantitative comparisons using distinct catalogue formats.
def chart_base(title,subtitle):
    im=Image.new("RGB",(1200,630),"#080b10")
    d=ImageDraw.Draw(im);font=lambda n,b=False:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans"+("-Bold" if b else "")+".ttf",n)
    d.text((45,35),title,font=font(34,True),fill="#f7f7f7")
    d.text((45,90),subtitle,font=font(21),fill="#bac4c9")
    return im,d,font
def add_chart(id,kind,im,source):
    rows.append({"id":id,"kind":"chart","status":"rendered","format":kind,"source":source,**stamp(im,out/f"{id}-chart.webp")})
try:
    im,d,f=chart_base("Estonia: projected annual electricity demand","TWh per year  |  2025 baseline vs 2040 forecast (Elering)")
    x1,x2=260,930; y=lambda v:455-(v-7)*45
    d.line((x1,y(8.3),x2,y(12.7)),fill="#39ff14",width=6)
    for x,v,yr in [(x1,8.3,"2025 baseline"),(x2,12.7,"2040 forecast")]:
        yy=y(v);d.ellipse((x-10,yy-10,x+10,yy+10),fill="#39ff14");d.text((x-55,yy-52),f"{v} TWh",font=f(29,True),fill="white");d.text((x-95,490),yr,font=f(22),fill="#bac4c9")
    d.text((245,566),"Source: Elering, 8 Dec 2026. Forecast, not measured future consumption.",font=f(18),fill="#bac4c9")
    add_chart(48308,"7 Slopegraph",im,"https://www.elering.ee/artikkel/eleringi-varustuskindluse-aruanne-eesti-vajab-2035")
except Exception as e: rows.append({"id":48308,"kind":"chart","status":"blocked","error":str(e)})
try:
    im,d,f=chart_base("Cyprus: conventional generating capacity","Installed rating and December estimated availability | MW")
    for label,val,y in [("Installed",1448,210),("Available (estimate)",1040,355)]:
        x=350+int(val/1600*730);d.text((45,y-17),label,font=f(24),fill="white");d.line((350,y,x,y),fill="#39ff14",width=5);d.ellipse((x-12,y-12,x+12,y+12),fill="#39ff14");d.text((x+18,y-18),str(val),font=f(27,True),fill="white")
    d.line((350,460,1080,460),fill="#82909a",width=2)
    for v in [0,400,800,1200,1600]:
        x=350+int(v/1600*730);d.line((x,455,x,465),fill="#82909a",width=2);d.text((x-20,475),str(v),font=f(18),fill="#bac4c9")
    d.text((245,566),"Source: Philenews, 9 Dec 2026, citing Cyprus TSO estimate.",font=f(18),fill="#bac4c9")
    add_chart(48309,"13 Lollipop",im,"https://en.philenews.com/local/cyprus-faces-renewed-power-cut-risk-cold-snap-grid-strain/")
except Exception as e: rows.append({"id":48309,"kind":"chart","status":"blocked","error":str(e)})
report={"watermark_sha256":hashlib.sha256(mark_bytes).hexdigest(),"watermark_dimensions":[2172,724],"assets":rows,"publication_ready":False}
(out/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(report,indent=2,ensure_ascii=False))
