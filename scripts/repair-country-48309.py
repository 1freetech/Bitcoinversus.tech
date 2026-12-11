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
im,meta=fetch_photo("Dhekelia Power Station.jpg")
size=(1200,630)
pic=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
canvas=Image.new("RGB",size,"black")
canvas.paste(pic,((size[0]-pic.width)//2,(size[1]-pic.height)//2))
rows.append({"id":48309,"kind":"cover","status":"rendered",**meta,**stamp(canvas,out/"48309-cover-repaired.webp")})
(out/"repair-report.json").write_text(json.dumps({"watermark_sha256":hashlib.sha256(mark_bytes).hexdigest(),"assets":rows},indent=2,ensure_ascii=False))
