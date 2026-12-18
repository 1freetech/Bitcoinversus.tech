"""Render Dec 18 2026 afternoon covers and SmartCharts: TrendForce IC design, Gemini Helium, GCPU.

Runs in GitHub Actions (network required). Covers use rights-cleared Wikimedia Commons
photographs; every visual gets exactly one canonical BitcoinVersus.tech watermark.
Outputs and provenance land in qa/assets/2026-12-18-pm-leading-stories/.
"""
import hashlib, html, io, json, pathlib, re, urllib.parse, urllib.request
from PIL import Image, ImageOps
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["text.usetex"] = False
plt.rcParams["text.parse_math"] = False
from matplotlib.ticker import FuncFormatter

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "qa/assets/2026-12-18-pm-leading-stories"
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
        ax.text(b.get_x() + b.get_width() / 2, (v * 1.1) if (ref and ref[0] == 1.0) else v + max(values) * 0.015, fmt(v), ha="center", va="bottom",
                color=INK, fontsize=15, fontweight="bold")
    if ref:
        ax.axhline(ref[0], color="#ff5c5c", lw=2, ls="--", zorder=4)
        ax.text(len(values) - 0.55 if ref[0] == 1.0 else -0.45, ref[0] * 1.12 if ref[0] == 1.0 else ref[0] + max(values) * 0.03, ref[1], ha="right" if ref[0] == 1.0 else "left", va="bottom", color="#ff8a8a", fontsize=12, zorder=5)
    ax.set_ylabel(ylabel, color=INK, fontsize=13)
    ax.tick_params(colors=INK, labelsize=12)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GREY)
    ax.grid(axis="y", color="#26324a", zorder=0)
    if ref and ref[0] == 1.0:
        ax.set_yscale("log"); ax.set_ylim(0.2, max(values) * 3); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}x"))
    else:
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




def grouped(name, labels, a, b, na, nb, title, subtitle, ylabel, fmt, note, log=False):
    import numpy as np
    fig = plt.figure(figsize=(12, 7.5), dpi=100, facecolor=NAVY)
    ax = fig.add_axes([0.08, 0.2, 0.88, 0.6], facecolor=NAVY)
    x = np.arange(len(labels)); w = 0.38
    b1 = ax.bar(x - w/2, a, w, color=GREY, label=na, zorder=3)
    b2 = ax.bar(x + w/2, b, w, color=GREEN, label=nb, zorder=3)
    top = max(max(a), max(b))
    for bars, vals in ((b1, a), (b2, b)):
        for r, v in zip(bars, vals):
            y = v * (1.08 if log else 1) + (0 if log else top * 0.012)
            ax.text(r.get_x() + r.get_width()/2, y, fmt(v), ha="center", va="bottom", color=INK, fontsize=12, fontweight="bold")
    if log:
        ax.set_yscale("log")
    ax.set_xticks(x, labels)
    ax.set_ylabel(ylabel, color=INK, fontsize=13)
    ax.tick_params(colors=INK, labelsize=11.5)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    for s in ("left", "bottom"): ax.spines[s].set_color(GREY)
    ax.grid(axis="y", color="#26324a", zorder=0)
    if not log: ax.set_ylim(0, top * 1.18)
    leg = ax.legend(frameon=False, loc="upper right", fontsize=12)
    for t in leg.get_texts(): t.set_color(INK)
    fig.text(0.08, 0.92, title, color=INK, fontsize=21, fontweight="bold")
    fig.text(0.08, 0.875, subtitle, color=GREY, fontsize=13)
    fig.text(0.25, 0.045, note, color=GREY, fontsize=10.5, wrap=True)
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor=NAVY); plt.close(fig)
    im = Image.open(buf).convert("RGB"); watermark(im)
    path = OUT / f"{name}.webp"; im.save(path, "WEBP", lossless=True, method=6)
    return {"file": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}


manifest = {}
ic = [("NVIDIA", 109.08), ("Broadcom", 24.6), ("AMD", 13.37), ("Qualcomm\n(QCT)", 9.02), ("MediaTek", 5.25),
      ("Marvell", 3.01), ("MPS", 1.2), ("Realtek", 1.18), ("Novatek", 0.968), ("OmniVision", 0.842)]
manifest["chart_ic"] = chart(
    "trendforce-top10-ic-design-3q26", [c[0] for c in ic], [c[1] for c in ic],
    [GREEN] + ["#2fb8ff"] * 2 + [GREY] * 7,
    "Top 10 fabless IC design houses by revenue, 3Q26",
    "US$ billions; combined $168.57B, up 81% year over year",
    "Revenue (US$ billions)", lambda v: f"${v:.2f}B" if v < 10 else f"${v:.1f}B",
    "Source: TrendForce, December 18, 2026. Broadcom, AMD, Qualcomm and Marvell figures are lower bounds ('more than'); Qualcomm is its QCT chip division.")

hb = ["AA Intelligence\nIndex v5.1", "HLE-Diamond\n(%)", "Agents' Last\nExam (%)", "GraphWalks\n256k-1M (%)", "SWE-sweep\nsubagents (%)"]
manifest["chart_helium"] = grouped(
    "gemini-helium-vs-hydrogen-benchmarks", hb, [50, 58.8, 67.3, 58.5, 13.5], [55, 64.7, 74.3, 86.8, 18.9],
    "Gemini 4 Hydrogen", "Gemini Helium",
    "Gemini Helium vs. Hydrogen on Google's reported benchmarks",
    "December 18, 2026 release; scores at the thinking levels Google reported",
    "Score", lambda v: f"{v:g}",
    "Source: Google figures as reported by 9to5Google. Several results come from Google's internal evaluations; independent replication pending.")

gl = ["Sandbox\ncommand", "100 Python jobs\n(8 parallel)", "Chat time to\nfirst token (16 users)", "100 Python jobs\n(sequential)", "p95 gap between\ntokens (16 users)"]
sp = [round(94/0.72, 1), round(6.11/1.73, 2), round(193/80, 2), round(12/12.8, 2), round(12.6/38.2, 2)]
manifest["gcpu_speedups"] = sp
manifest["chart_gcpu"] = chart(
    "gcpu-relative-speed-vs-cpu-vllm", gl, sp, [GREEN, GREEN, GREEN, "#ff8a5c", "#ff5c5c"],
    "GCPU speed relative to CPU or vLLM baselines",
    "Developer-reported tests on an NVIDIA A100; above 1x is faster, below 1x is slower",
    "Relative speed (x, log scale)", lambda v: f"{v:g}x",
    "Bitcoin Versus ratios from developer timings reported by Tom's Hardware (baseline / GCPU).",
    ref=(1.0, "1x = parity"))

manifest["cover_ic"] = cover("ic-design-3q26-cover", ["File:Wafer 2 Zoll bis 8 Zoll 2.jpg", "silicon wafer", "semiconductor wafer"])
manifest["cover_helium"] = cover("gemini-helium-cover", ["File:Tensor Processing Unit 3.0.jpg", "Google Tensor Processing Unit", "Google data center"])
manifest["cover_gcpu"] = cover("gcpu-gpu-agent-os-cover", ["NVIDIA A100", "Nvidia A100 GPU", "NVIDIA Tesla V100", "graphics card GPU"])
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
