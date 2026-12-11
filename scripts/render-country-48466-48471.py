import pathlib, urllib.request, urllib.parse, hashlib, io, json, re, html
from PIL import Image, ImageOps, ImageDraw, ImageFont
out=pathlib.Path("qa/country-media/48466-48471");out.mkdir(parents=True,exist_ok=True)
ua="BitcoinVersus.tech editorial QA/1.0 (https://bitcoinversus.tech/)"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":ua})
    with urllib.request.urlopen(req,timeout=25) as r: return r.read(22000000)
mark_bytes=get("https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png")
with Image.open(io.BytesIO(mark_bytes)) as im:
    assert im.size==(2172,724) and im.format=="PNG"
    mark=im.convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
sources=[
(48466,"Paderborn Germany Turbines-of-Paderborn-windfarm-02.jpg","Indiana Wind Farm 01.jpg"),
(48468,"Baia de Maputo.jpg","Maputo-aerial.jpg"),
(48469,"Collecting Straws at paddy field.jpg","Rice fields, Aileu, Timor-Leste.jpg"),
(48470,"Reverse Osmosis Plant.JPG","Reverse osmosis desalination plant.JPG"),
(48471,"Rear of rack at NERSC data center - closeup.jpg","Datacenter Server Racks (22370909788).jpg")]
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
comparison(48466,"Uzbekistan: daily wind generation","8 December | GWh of electricity produced",["2025","2026"],[2.8,22.3],30,"GWh","https://www.uzdaily.uz/en/uzbekistan-generates-2741m-kwh-of-electricity-on-8-december/","Source: UzDaily, 10 Dec 2026. Two daily observations, not annual totals.")
comparison(48471,"Malaysia: data center electricity demand","August 2026 | Contracted capacity vs actual draw",["Contracted","Actual draw"],[2346,1374],3000,"MW","https://www.reuters.com/business/energy/malaysia-targets-phantom-data-centre-demand-ai-boom-strains-power-grid-2026-12-10/","Source: Reuters, 10 Dec 2026, citing deputy prime minister.")
im,d,f=chart_base("Mozambique: investment map coverage","414 recorded investments | 169 have quantified values")
d.rounded_rectangle((60,210,1140,350),radius=10,fill="#343c45")
x=60+int(1080*169/414);d.rounded_rectangle((60,210,x,350),radius=10,fill="#39ff14")
d.text((80,252),"169 quantified",font=f(30,True),fill="#080b10")
d.text((x+30,252),"245 not quantified",font=f(30,True),fill="white")
d.text((60,410),"40.8% of recorded investments have numerical values.",font=f(27),fill="white")
d.text((245,566),"Source: UNDP investment map, 8 Dec 2026. Counts, not capital share.",font=f(18),fill="#bac4c9")
add_chart(48468,"12 100% stacked bars",im,"https://www.undp.org/mozambique/publications/mozambique-investment-map-2026-2030")
report={"watermark_sha256":hashlib.sha256(mark_bytes).hexdigest(),"assets":rows,"publication_ready":False}
(out/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(report,indent=2,ensure_ascii=False))
