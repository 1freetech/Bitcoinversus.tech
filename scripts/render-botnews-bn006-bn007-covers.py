"""Render distinct 1200×630 WebP contextual covers for BotNews BN.006–BN.007.
CC0 photos, provenance records and exactly ONE canonical site's watermark.
These are illustrative photos: neither depicts Google's or WitnessAI's products.
"""
import hashlib, html, io, json, pathlib, time, urllib.parse, urllib.request
from PIL import Image, ImageEnhance, ImageOps
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/"qa/assets/botnews-bn006-bn007"; OUT.mkdir(parents=True,exist_ok=True)
UA="BitcoinVersus.tech editorial image QA (https://bitcoinversus.tech/)"
MARK_URL="https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
MARK_SHA="2bcd079133f8132731679e12769a855759e117be268fb8e6153f7ee888827248"
API="https://commons.wikimedia.org/w/api.php"
def get(url):
    last=None
    for i in range(3):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"*/*"})
            with urllib.request.urlopen(req,timeout=35) as r:
                data=r.read(24000001)
            if len(data)>24000000: raise ValueError("source oversized")
            return data
        except Exception as e:
            last=e; time.sleep(2+i*2)
    raise RuntimeError(f"request failed {url}: {last}")
mark_bytes=get(MARK_URL)
assert hashlib.sha256(mark_bytes).hexdigest()==MARK_SHA
mark=Image.open(io.BytesIO(mark_bytes)).convert("RGB")
assert mark.size==(2172,724)
cases=[
  {"id":"BN.006","source":"AI Lab 1.jpg","file":"bn006-google-model-specializer-ai-research.webp",
   "alt":"An actual artificial-intelligence laboratory photographed at Universal AI University, shown as context for AI model-development research."},
  {"id":"BN.007","source":"DLink switches 2016.jpg","file":"bn007-witnessai-intent-agent-security.webp",
   "alt":"Network switch and firewall hardware in a server room, used as context for enterprise AI-agent security controls."}
]
manifest={"series":"BotNews BN.006–BN.007","watermark_source":MARK_URL,"watermark_sha256":MARK_SHA,"covers":[]}
for case in cases:
    args={"action":"query","format":"json","formatversion":"2","titles":"File:"+case["source"],
          "prop":"imageinfo","iiprop":"url|mime|size|extmetadata","iiurlwidth":"1800"}
    payload=json.loads(get(API+"?"+urllib.parse.urlencode(args)))
    p=payload["query"]["pages"][0]
    ii=p.get("imageinfo",[{}])[0]
    assert ii.get("mime")=="image/jpeg"
    assert ii.get("width",0)>=1200 and ii.get("height",0)>=630
    md=ii.get("extmetadata",{})
    lic=html.unescape(md.get("LicenseShortName",{}).get("value",""))
    assert lic in ("CC0","CC0 1.0","Public domain","PDM"),f"{case['source']}: {lic}"
    src_data=get(ii.get("thumburl") or ii["url"])
    src=ImageOps.exif_transpose(Image.open(io.BytesIO(src_data))).convert("RGB")
    assert src.width>=1200 and src.height>=630
    # Crop clean source and composite the unchanged approved mark exactly once.
    im=ImageOps.fit(src,(1200,630),Image.Resampling.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.04)
    wmark=mark.resize((180,60),Image.Resampling.LANCZOS)
    im.paste(wmark,(16,554))
    output=OUT/case["file"]; im.save(output,"WEBP",quality=88,method=6)
    check=Image.open(output)
    assert check.format=="WEBP" and check.size==(1200,630)
    case.update({"license":lic,"source_page":ii["descriptionurl"],
        "creator":html.unescape(md.get("Artist",{}).get("value","")).replace("<p>","").replace("</p>",""),
        "source_sha256":hashlib.sha256(src_data).hexdigest(),
        "sha256":hashlib.sha256(output.read_bytes()).hexdigest(),
        "bytes":output.stat().st_size,"dimensions":[1200,630],
        "single_canonical_watermark_compositing_operations":1,
        "watermark_location":"bottom-left x=16 y=554",
        "image_type":"contextual editorial photo, not direct product evidence"})
    manifest["covers"].append(case)
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps(manifest,indent=2))
