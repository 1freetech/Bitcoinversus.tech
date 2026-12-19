"""Render BotNews BN.001-BN.003 covers from rights-cleared Wikimedia Commons photographs.

Runs in GitHub Actions (network required). Covers use rights-cleared Wikimedia Commons
photographs; every visual gets exactly one canonical BitcoinVersus.tech watermark.
Outputs and provenance land in qa/assets/botnews-bn001-bn003/.
"""
import hashlib, html, io, json, pathlib, re, urllib.parse, urllib.request
from PIL import Image, ImageOps
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "qa/assets/botnews-bn001-bn003"
OUT.mkdir(parents=True, exist_ok=True)
UA = "BitcoinVersus.tech editorial image QA/1.0 (https://bitcoinversus.tech/)"
MARK_URL = "https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
MARK_SHA = "2bcd079133f8132731679e12769a855759e117be268fb8e6153f7ee888827248"
API = "https://commons.wikimedia.org/w/api.php"


def get(url, limit=25_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("oversized")
    return raw


mark_raw = get(MARK_URL)
assert hashlib.sha256(mark_raw).hexdigest() == MARK_SHA, "watermark hash mismatch"
MARK = Image.open(io.BytesIO(mark_raw)).convert("RGB")


def watermark(img):
    w, h = img.size
    scale = w / 1200
    m = MARK.resize((round(180 * scale), round(60 * scale)), Image.Resampling.LANCZOS)
    img.paste(m, (round(16 * scale), h - m.height - round(16 * scale)))
    return img


def clean(x):
    return html.unescape(re.sub(r"<[^>]*>", " ", str(x))).strip()


def meta(i, k):
    return clean(i.get("extmetadata", {}).get(k, {}).get("value", ""))


def license_ok(i):
    name = meta(i, "LicenseShortName")
    if name in ("Public domain", "PDM", "CC0", "CC0 1.0"):
        return True
    return bool(re.fullmatch(r"CC BY(?:-SA)? (?:2\.0|2\.5|3\.0|4\.0)", name))


EXCLUDE = re.compile(r"\b(logo|diagram|illustration|screenshot|render|mockup|map|chart|icon|poster|drawing|flag|collage|schematic)\b", re.I)


def commons_photo(query, minw=1000):
    import time; time.sleep(2)
    args = {"action": "query", "format": "json", "formatversion": "2",
            "prop": "imageinfo", "iiprop": "url|mime|size|extmetadata", "iiurlwidth": "2000"}
    if query.startswith("File:"):
        args["titles"] = query
    else:
        args.update(generator="search", gsrsearch=query, gsrnamespace="6", gsrlimit="25")
    pages = json.loads(get(API + "?" + urllib.parse.urlencode(args))).get("query", {}).get("pages", [])
    log = [["_pages", len(pages)]]
    for p in sorted(pages, key=lambda p: p.get("index", 999)):
        ii = (p.get("imageinfo") or [{}])[0]
        t = p.get("title", "")
        why = None
        if EXCLUDE.search(t) or EXCLUDE.search(meta(ii, "ImageDescription")[:250]):
            why = "nonphotographic"
        elif ii.get("mime") not in ("image/jpeg", "image/png"):
            why = "not jpeg"
        elif ii.get("width", 0) < minw or ii.get("height", 0) < 630:
            why = "too small"
        elif not license_ok(ii):
            why = "license " + meta(ii, "LicenseShortName")
        elif not meta(ii, "Artist"):
            why = "no creator"
        if why:
            log.append([t, why]); continue
        raw = get(ii.get("thumburl") or ii["url"])
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
        return im, {"query": query, "file_title": t, "file_page": ii.get("descriptionurl"),
                    "creator": meta(ii, "Artist"), "license": meta(ii, "LicenseShortName"),
                    "license_url": meta(ii, "LicenseUrl"), "description": meta(ii, "ImageDescription")[:600],
                    "sha256_source": hashlib.sha256(raw).hexdigest(), "rejected": log}
    raise RuntimeError(f"no acceptable photo for {query}: {log}")


def cover(name, queries):
    for q in queries:
        try:
            im, prov = commons_photo(q)
            break
        except RuntimeError as e:
            print(e)
    else:
        print("no cover for " + name)
        return None
    im = ImageOps.fit(im, (1200, 630), Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    watermark(im)
    path = OUT / f"{name}.webp"
    im.save(path, "WEBP", quality=88, method=6)
    prov.update(file=str(path.relative_to(ROOT)), sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                bytes=path.stat().st_size, size=im.size)
    return prov



import json as _j
manifest = _j.loads((OUT / "manifest.json").read_text()) if (OUT / "manifest.json").exists() else {}
manifest["cover_bn001"] = manifest.get("cover_bn001") or cover("bn001-botnews-launch-cover", ["server room racks", "data center server racks", "server room"])
manifest["cover_bn002"] = cover("bn002-machine-commerce-bitcoin-cover", ["Bitcoin ATM", "Bitcoin accepted here", "physical bitcoin coin", "Bitcoin", "cryptocurrency coins"])
manifest["cover_bn003"] = manifest.get("cover_bn003") or cover("bn003-agentic-internet-cover", ["fiber optic cables patch panel", "network switch cables", "Internet exchange point", "patch panel"])
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
