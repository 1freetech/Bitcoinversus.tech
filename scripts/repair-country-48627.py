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
for id,kind,names,size in [(48627,"cover",["A Ghanaian Metal Fabricator using a grinding machine.jpg","A Ghanaian Metal Fabricator works the hydraulic press.jpg"],(1200,630)),(48631,"photo",["Power Transformer.jpg","Transformer at substation.jpg","Substation CCVT.jpg"],(1200,800))]:
    for name in names:
        try:
            im,meta=fetch_photo(name)
            pic=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
            canvas=Image.new("RGB",size,"black");canvas.paste(pic,((size[0]-pic.width)//2,(size[1]-pic.height)//2))
            rows.append({"id":id,"kind":kind,"status":"rendered",**meta,**stamp(canvas,out/f"{id}-{kind}-repaired.webp")})
            break
        except Exception as e: print(name,str(e))
(out/"repair-report.json").write_text(json.dumps({"watermark_sha256":hashlib.sha256(mark_bytes).hexdigest(),"assets":rows},indent=2,ensure_ascii=False))
