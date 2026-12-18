"""Render Dec 18 2026 covers and SmartCharts for the ASIC break-even and Mistral 5 stories.

Runs in GitHub Actions (network required). Covers use rights-cleared Wikimedia Commons
photographs; every visual gets exactly one canonical BitcoinVersus.tech watermark.
Outputs and provenance land in qa/assets/2026-12-18-asic-mistral/.
"""
import hashlib, html, io, json, pathlib, re, urllib.parse, urllib.request
from PIL import Image, ImageOps
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "qa/assets/2026-12-18-asic-mistral"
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


NAVY, GREEN, GREY, INK = "#0b1220", "#39ff14", "#8a94a6", "#e8edf5"


def chart(name, labels, values, colors, title, subtitle, ylabel, fmt, note, ref=None):
    fig = plt.figure(figsize=(12, 7.5), dpi=100, facecolor=NAVY)
    ax = fig.add_axes([0.08, 0.2, 0.88, 0.6], facecolor=NAVY)
    bars = ax.bar(labels, values, color=colors, width=0.62, zorder=3)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + max(values) * 0.015, fmt(v), ha="center", va="bottom",
                color=INK, fontsize=15, fontweight="bold")
    if ref:
        ax.axhline(ref[0], color="#ff5c5c", lw=2, ls="--", zorder=4)
        ax.text(-0.45, ref[0] + max(values) * 0.03, ref[1], ha="left", va="bottom", color="#ff8a8a", fontsize=12, zorder=5)
    ax.set_ylabel(ylabel, color=INK, fontsize=13)
    ax.tick_params(colors=INK, labelsize=12)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GREY)
    ax.grid(axis="y", color="#26324a", zorder=0)
    ax.set_ylim(0, max(values) * 1.18)
    fig.text(0.08, 0.92, title, color=INK, fontsize=21, fontweight="bold")
    fig.text(0.08, 0.875, subtitle, color=GREY, fontsize=13)
    fig.text(0.25, 0.045, note, color=GREY, fontsize=10.5, wrap=True)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", facecolor=NAVY)
    plt.close(fig)
    im = Image.open(buf).convert("RGB")
    watermark(im)
    path = OUT / f"{name}.webp"
    im.save(path, "WEBP", lossless=True, method=6)
    return {"file": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "bytes": path.stat().st_size, "size": im.size}


# Break-even electricity = hashprice / (J/TH * 24 kWh per PH/s-day). Hashprice $21.12 (Simple Mining/Luxor, Dec 18 10:36 UTC).
HP = 21.12
tiers = [("Antminer S19j Pro\n29.5 J/TH", 29.5), ("Antminer S21 Pro\n15.0 J/TH", 15.0),
         ("Antminer S23 Hyd\n9.5 J/TH", 9.5), ("Antminer S23 XP Hyd\n8.9 J/TH", 8.9)]
be = [round(HP / (j * 24) * 100, 2) for _, j in tiers]
manifest = {"hashprice_usd_per_phs_day": HP, "breakeven_cents_per_kwh": dict(zip([t[0].replace("\n", " ") for t in tiers], be))}
manifest["chart_asic"] = chart(
    "asic-breakeven-power-price-by-efficiency", [t[0] for t in tiers], be,
    ["#5b6b85", GREEN, "#2fb8ff", "#2fb8ff"],
    "Electricity price at which each miner only covers power",
    "Gross hashprice $21.12 per PH/s per day, December 18, 2026 (10:36 UTC)",
    "Break-even power price (cents per kWh)", lambda v: f"{v:.2f}¢",
    "Calculation: hashprice ÷ (J/TH × 24 kWh). Nameplate efficiency; excludes pool fees, cooling, hosting margin and downtime. "
    "Hashprice: Simple Mining (Luxor Hashrate Index) via CryptoSlate.",
    ref=(6.0, "6¢ industrial reference rate"))

aa = [("Mistral 5\nFlash (Max)", 40.4), ("DeepSeek V4.1\nFlash (Max)", 40.6), ("Amazon\nErgo", 38.0),
      ("Mistral 5\nNano (Max)", 35.7), ("GLM-5.3", 31.3), ("Inkling 2\nSmall", 30.7)]
manifest["chart_mistral"] = chart(
    "mistral-5-artificial-analysis-intelligence-index", [a[0] for a in aa], [a[1] for a in aa],
    [GREEN, GREY, GREY, GREEN, GREY, GREY],
    "Mistral 5 previews on the Artificial Analysis Intelligence Index",
    "Scores as listed on Mistral's December 17, 2026 Hugging Face model cards (v5.0.2)",
    "Index score", lambda v: f"{v:.1f}",
    "Source: Mistral 5 Flash and Nano Preview model cards. Vendor-reported; independent replication pending.")

manifest["cover_asic"] = cover("asic-breakeven-cover", ["Antminer", "Bitcoin mining farm", "cryptocurrency mining rigs", "Bitcoin mining"])
manifest["cover_mistral"] = cover("mistral-5-cover", ["File:NVIDIA H100 (极客湾Geekerwan) 024.png", "File:NVIDIA H100 (极客湾Geekerwan) 014.png", "NVIDIA H100 GPU", "NVIDIA H100", "server room"])
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
