import pathlib, urllib.request, urllib.parse, hashlib, io, json, re, html
from PIL import Image, ImageOps, ImageDraw, ImageFont
out=pathlib.Path("qa/country-media/48627-48632");out.mkdir(parents=True,exist_ok=True)
ua="BitcoinVersus.tech editorial QA/1.0 (https://bitcoinversus.tech/)"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":ua})
    with urllib.request.urlopen(req,timeout=25) as r: return r.read(22000000)
mark_bytes=get("https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png")
with Image.open(io.BytesIO(mark_bytes)) as im:
    assert im.size==(2172,724) and im.format=="PNG"
    mark=im.convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
sources=[
(48627,"Variable frequency drive.jpg","Industrial Electric Motor and Drive Mechanism.jpg"),
(48628,"Manama Skyline.jpg","Manama Manama Skyline 01.jpg"),
(48630,"ТЕЦ Осломеј.jpg","An ex-coal mine reworked as North Macedonia’s first large solar plant (9262).jpg"),
(48631,"Power Transformer 01.jpg","Substation Power Transformer 1.jpg"),
(48632,"Powerline Junin - Pasco anchor tower.jpg","Central Hidroeléctrica de Machu Picchu 01.jpg")]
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
            pic=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
            canvas=Image.new("RGB",size,"black")
            canvas.paste(pic,((size[0]-pic.width)//2,(size[1]-pic.height)//2))
            rows.append({"id":id,"kind":kind,"status":"rendered",**meta,**stamp(canvas,out/f"{id}-{kind}.webp")})
        except Exception as e: rows.append({"id":id,"kind":kind,"status":"blocked","title":title,"error":str(e)})
def chart_base(title,subtitle):
    im=Image.new("RGB",(1200,630),"#080b10")
    d=ImageDraw.Draw(im);font=lambda n,b=False:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans"+("-Bold" if b else "")+".ttf",n)
    d.text((45,35),title,font=font(34,True),fill="#f7f7f7")
    d.text((45,90),subtitle,font=font(21),fill="#bac4c9")
    return im,d,font
def add_chart(id,kind,im,source):
    rows.append({"id":id,"kind":"chart","status":"rendered","format":kind,"source":source,**stamp(im,out/f"{id}-chart.webp")})
def comparison(id,title,subtitle,labels,vals,maximum,unit,source,caption):
    im,d,f=chart_base(title,subtitle)
    start,end=350,1030
    for label,v,y in zip(labels,vals,[205,355]):
        x=start+int(v/maximum*(end-start))
        d.text((45,y-17),label,font=f(24),fill="white")
        d.line((start,y,x,y),fill="#39ff14",width=5)
        d.ellipse((x-10,y-10,x+10,y+10),fill="#39ff14")
        d.text((x+15,y-17),f"{v:,} {unit}",font=f(22,True),fill="white")
    d.line((start,455,end,455),fill="#82909a",width=2)
    for v in [0,maximum/4,maximum/2,maximum*3/4,maximum]:
        x=start+int(v/maximum*(end-start)); d.text((x-12,470),f"{v:g}",font=f(18),fill="#bac4c9")
    d.text((245,566),caption,font=f(18),fill="#bac4c9")
    add_chart(id,"13 Lollipop",im,source)
im,d,f=chart_base("Peru: proposed generation portfolio","33 projects | Counts, not capacity or energy")
for i,(label,v) in enumerate([("Hydroelectric",16),("Solar",11),("Wind",5),("Gas",1)]):
    y=170+i*80; x=360+v*40
    d.text((45,y-13),label,font=f(25),fill="white")
    d.line((360,y,x,y),fill="#39ff14",width=5)
    d.ellipse((x-9,y-9,x+9,y+9),fill="#39ff14")
    d.text((x+18,y-15),str(v),font=f(25,True),fill="white")
d.text((245,566),"Source: pv magazine, 9 Dec 2026, citing Peru's energy ministry.",font=f(18),fill="#bac4c9")
add_chart(48632,"13 Lollipop",im,"https://www.pv-magazine.com/2026/12/09/peru-unveils-11-1-billion-power-and-grid-investment-pipeline/")
im,d,f=chart_base("Oslomej battery: nominal discharge duration","50 MW rated output | 200 MWh rated energy")
for i in range(4):
    x=60+i*270
    d.rounded_rectangle((x,220,x+250,340),radius=10,fill="#39ff14")
    d.text((x+40,260),"50 MWh",font=f(28,True),fill="#080b10")
    d.text((x+80,355),f"Hour {i+1}",font=f(21),fill="white")
d.text((60,430),"200 MWh ÷ 50 MW = 4 hours",font=f(30,True),fill="white")
d.text((245,566),"Source: Balkan Green Energy News, 9 Dec 2026. Idealized rated output.",font=f(18),fill="#bac4c9")
add_chart(48630,"12 Stacked bar",im,"https://balkangreenenergynews.com/renalfa-officially-opens-oslomej-solar-bess-plant-in-north-macedonia/")
im,d,f=chart_base("Ghana: prior efficiency network outcomes","Share of participating companies reporting lower energy costs")
d.rounded_rectangle((60,210,1140,340),radius=10,fill="#343c45")
d.rounded_rectangle((60,210,924,340),radius=10,fill="#39ff14")
d.text((95,252),"80% reported lower costs",font=f(30,True),fill="#080b10")
d.text((950,252),"20%",font=f(26,True),fill="white")
d.text((60,410),"Remaining 20%: not identified as reporting lower costs.",font=f(22),fill="white")
d.text((245,566),"Source: GNA, 10 Dec 2026, citing GIZ. Cohort size not stated.",font=f(18),fill="#bac4c9")
add_chart(48627,"12 100% stacked bar",im,"https://gna.org.gh/2026/12/government-commits-to-promoting-energy-efficiency-to-boost-industrial-competitiveness/")
report={"watermark_sha256":hashlib.sha256(mark_bytes).hexdigest(),"assets":rows,"publication_ready":False}
(out/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(report,indent=2,ensure_ascii=False))
