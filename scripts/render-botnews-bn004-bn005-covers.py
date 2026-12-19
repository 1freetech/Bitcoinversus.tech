"""Render two BotNews editorial covers using CC0 Wikimedia photographs.
Illustrative context photographs, not documentary images of Mantis or Google hardware.
Final photo + exactly one canonical site watermark, 1200x630 WebP.
"""
import hashlib, html, io, json, pathlib, re, urllib.parse, urllib.request, time
from PIL import Image, ImageOps, ImageEnhance
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/"qa/assets/botnews-bn004-bn005"
OUT.mkdir(parents=True,exist_ok=True)
UA="BitcoinVersus.tech editorial asset QA (https://bitcoinversus.tech/)"
MARK_URL="https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
MARK_SHA="2bcd079133f8132731679e12769a855759e117be268fb8e6153f7ee888827248"
API="https://commons.wikimedia.org/w/api.php"
def get(url):
    err=None
    for i in range(3):
        try:
            r=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"*/*"})
            with urllib.request.urlopen(r,timeout=40) as f:return f.read(23000000)
        except Exception as e:
            err=e
            time.sleep(2+i*3)
    raise RuntimeError(f"Download failed {url}: {err}")
def clean(x): return html.unescape(re.sub(r"<[^>]*>"," ",str(x))).strip()
mark_bytes=get(MARK_URL)
assert hashlib.sha256(mark_bytes).hexdigest()==MARK_SHA,"canonical watermark SHA mismatch"
mark=Image.open(io.BytesIO(mark_bytes)).convert("RGB")
assert mark.size==(2172,724)
def fetch_commons(title):
    args={"action":"query","format":"json","formatversion":"2","titles":"File:"+title,
          "prop":"imageinfo","iiprop":"url|mime|size|extmetadata","iiurlwidth":"1800"}
    payload=json.loads(get(API+"?"+urllib.parse.urlencode(args)))
    p=payload["query"]["pages"][0]
    v=p["imageinfo"][0]
    md=v.get("extmetadata",{})
    lic=clean(md.get("LicenseShortName",{}).get("value",""))
    assert lic in {"CC0","CC0 1.0","Public domain","PDM"},f"unexpected license {lic}"
    assert v["mime"] in ("image/jpeg","image/png")
    data=get(v.get("thumburl") or v["url"])
    img=ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    assert img.width>=1000 and img.height>=630
    return img,{"source_page":v["descriptionurl"],"creator":clean(md.get("Artist",{}).get("value","")),
                "license":lic,"license_url":clean(md.get("LicenseUrl",{}).get("value","")),
                "source_sha256":hashlib.sha256(data).hexdigest(),"source_title":p.get("title")}
cases=[
 ("bn004-mantis-robot-safety-cover",["Lexington Medical, Inc. Manufacturing Robot Arm.jpg","Staeubli Robots line.jpg"],"Representative industrial robot; not Mantis hardware"),
 ("bn005-gemini-helium-ai-workloads-cover",["Front of server racks at NERSC.jpg","Rear of rack at NERSC data center - closeup.jpg"],"Representative datacenter servers; not documented as Google equipment")]
manifest={"series":"BotNews BN.004–BN.005","covers":[],"watermark_source":MARK_URL,"watermark_source_sha256":MARK_SHA}
for stem,options,disclaimer in cases:
    last=None
    for title in options:
        try:
            src,provenance=fetch_commons(title)
            break
        except Exception as e:
            print("Fallback:",title,str(e));last=e;time.sleep(2)
    else:raise RuntimeError(f"No eligible source found for {stem}: {last}")
    im=ImageOps.fit(src,(1200,630),Image.Resampling.LANCZOS,centering=(0.5,0.50))
    im=ImageEnhance.Contrast(im).enhance(1.08)
    # Only a single canonical compositing operation. No duplicate watermark.
    m=mark.resize((180,60),Image.Resampling.LANCZOS)
    im.paste(m,(16,630-60-16))
    file=OUT/(stem+".webp")
    im.save(file,"WEBP",quality=88,method=6)
    check=Image.open(file)
    assert check.size==(1200,630) and check.format=="WEBP"
    provenance.update({"file":str(file.relative_to(ROOT)),"sha256":hashlib.sha256(file.read_bytes()).hexdigest(),
      "bytes":file.stat().st_size,"dimensions":[1200,630],
      "watermark_count_compositing_operations":1,"watermark_anchor":"bottom-left",
      "label":disclaimer})
    manifest["covers"].append(provenance)
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps(manifest,indent=2))
