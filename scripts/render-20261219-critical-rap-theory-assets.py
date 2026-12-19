"""Render Critical Rap Theory cover and SmartCharts (Dec 19 2026).

Runs in GitHub Actions (network required). Covers use rights-cleared Wikimedia Commons
photographs; every visual gets exactly one canonical BitcoinVersus.tech watermark.
Outputs and provenance land in qa/assets/2026-12-19-critical-rap-theory/.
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
OUT = ROOT / "qa/assets/2026-12-19-critical-rap-theory"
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
RED = "#ff5c5c"
manifest["chart_homicide_share"] = chart(
    "rapper-deaths-homicide-share-vs-all-musicians", 
    ["All popular\nmusicians\n(Kenny 2015)", "Rap\nmusicians\n(Kenny 2015)", "Hip-hop\nmusicians\n(Kenny 2015)", "U.S. hip-hop & rap\nartists 1987-2014\n(Lawson 2015)"],
    [6.0, 51.0, 51.5, 55.0], [GREY, GREEN, GREEN, GREEN],
    "Homicide's share of deaths: rap vs. all musicians",
    "Percent of recorded deaths caused by homicide",
    "Share of deaths (%)", lambda v: f"{v:g}%",
    "Sources: D. T. Kenny, The Conversation (2015), 13,000+ musician deaths; C. J. Lawson, Medical Problems of Performing Artists (2015), 280 U.S. hip-hop/rap artist deaths.")

import numpy as np
def waffle(name):
    cats = [("Black", 88, GREEN), ("White", 2, "#2fb8ff"), ("Puerto Rican", 1, "#ffb84d"), ("Unclear", 1, GREY)]
    fig = plt.figure(figsize=(12, 7.5), dpi=100, facecolor=NAVY)
    ax = fig.add_axes([0.08, 0.2, 0.55, 0.6], facecolor=NAVY)
    cols = 12; i = 0
    for lab, n, c in cats:
        for _ in range(n):
            r, k = divmod(i, cols)
            ax.add_patch(plt.Rectangle((k, -r), 0.86, 0.86, color=c)); i += 1
    ax.set_xlim(-0.2, cols); ax.set_ylim(-8.2, 1); ax.set_aspect("equal"); ax.axis("off")
    y = 0.74
    for lab, n, c in cats:
        fig.text(0.67, y, "\u25A0", color=c, fontsize=26, va="center")
        fig.text(0.70, y, f"{lab}: {n}", color=INK, fontsize=17, va="center", fontweight="bold" if n > 50 else "normal")
        y -= 0.085
    fig.text(0.67, 0.36, "88 of 92 = 95.7% Black", color=GREEN, fontsize=19, fontweight="bold")
    fig.text(0.67, 0.31, "87 of the 88 were men", color=INK, fontsize=14)
    fig.text(0.67, 0.265, "61 of 92 were under age 30", color=INK, fontsize=14)
    fig.text(0.08, 0.92, "Murdered rappers by race, 1987-2022", color=INK, fontsize=21, fontweight="bold")
    fig.text(0.08, 0.875, "Each square is one documented homicide of a rap artist (92 cases)", color=GREY, fontsize=13)
    fig.text(0.25, 0.045, "Source: XXL magazine's documented list, tallied by DJ Rob (djrobblog.com, Nov. 6, 2022). Notable artists only; not a census of every rapper.", color=GREY, fontsize=10.5, wrap=True)
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor=NAVY); plt.close(fig)
    im = Image.open(buf).convert("RGB"); watermark(im)
    path = OUT / f"{name}.webp"; im.save(path, "WEBP", lossless=True, method=6)
    return {"file": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
manifest["chart_waffle"] = waffle("murdered-rappers-by-race-1987-2022-waffle")

manifest["chart_us_rates"] = chart(
    "us-male-homicide-rate-black-vs-white-2023",
    ["Black males", "White males"], [46.1, 5.7], [GREEN, GREY],
    "U.S. male homicide victimization rate, 2023",
    "Deaths per 100,000, age-adjusted; Black male rate is 8.1x the white male rate",
    "Homicides per 100,000", lambda v: f"{v:g}",
    "Source: Violence Policy Center analysis of CDC WISQARS 2023 mortality data (Black Homicide Victimization in the United States, 2026).")


manifest["chart_war_annual"] = chart(
    "annual-death-risk-iraq-troops-vs-young-black-men",
    ["U.S. troops in Iraq\nSep 2006-Feb 2007\n(all causes)", "U.S. troops in Iraq\n2003-2006\n(all causes)", "U.S. Black males\n15-24\n(homicide)", "U.S. Black males\n25-44\n(homicide)", "U.S. white males\nall ages\n(homicide)"],
    [750, 392, 74.6, 70.0, 5.7], ["#ff8a5c", "#ff8a5c", GREEN, GREEN, GREY],
    "Annual death risk: a war zone vs. young Black men at home",
    "Deaths per 100,000 per year. Infantry-only rates are not published; infantry ran higher than the all-troop average",
    "Deaths per 100,000 per year", lambda v: f"{v:g}",
    "Sources: IJE 2007 (iCasualties/DoD); Buzzell & Preston, Wharton 2006; GBD/JAMA Netw Open 2025 (Black males by age); VPC/CDC 2023 (white males).")
manifest["chart_war_before40"] = chart(
    "cumulative-death-risk-before-40-vs-iraq-tours",
    ["Black man, homicide\nages 15-39\n(25 years)", "One 12-month\nIraq tour\n(2003-06 rate)", "One 12-month\nIraq tour\n(2006-07 rate)", "Two 12-month\nIraq tours\n(2006-07 rate)"],
    [1.81, 0.39, 0.75, 1.50], [GREEN, "#ff8a5c", "#ff8a5c", "#ff8a5c"],
    "Risk of dying before 40: civilian homicide vs. Iraq tours",
    "Bitcoin Versus estimate of cumulative probability, percent",
    "Cumulative probability (%)", lambda v: f"{v:.2f}%",
    "Method: 10 yrs at 74.6/100k (ages 15-24) + 15 yrs at 70.0/100k (25-39); tours at 392 or 750 per 100k per year. Estimates, not a cohort study.")

manifest["chart_decades"] = chart(
    "notable-us-rapper-killings-by-decade-since-tupac",
    ["1990s\n(from Sept. 1996)", "2000s", "2010s", "2020s\n(through 2026)"],
    [4, 8, 13, 18], [GREY, GREY, "#2fb8ff", GREEN],
    "Notable U.S. rappers killed, by decade, since Tupac",
    "The 2020s passed the entire 2010s total in under seven years",
    "Artists killed", lambda v: f"{v:g}",
    "Source: Bitcoin Versus count of U.S. entries on Wikipedia's List of murdered hip-hop musicians, Sept. 13, 1996 to 2026 (43 artists).")

manifest["chart_decade_rate"] = chart(
    "rapper-killings-per-year-by-decade-1990s-2020s",
    ["1990s\n(8 killed)", "2000s\n(8 killed)", "2010s\n(13 killed)", "2020s\n(18 killed, 2020-2026)"],
    [0.8, 0.8, 1.3, 2.57], [GREY, GREY, "#2fb8ff", GREEN],
    "Notable U.S. rappers killed per year, by decade",
    "Annual rate: flat in the 2000s, +63% in the 2010s, +98% in the 2020s; +221% since the 1990s",
    "Killings per year", lambda v: f"{v:.2f}/yr" if v > 2 else f"{v:.1f}/yr",
    "Source: Bitcoin Versus count of U.S. entries on Wikipedia's List of murdered hip-hop musicians; 2020s rate uses Jan. 2020 to Dec. 19, 2026 (7.0 years).")

def title_card(name):
    fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor="#000000")
    for i in range(14):
        fig.add_artist(plt.Rectangle((0.06 + i * 0.065, 0.08), 0.045, 0.06 + (i * 7 % 11) * 0.035, color="#163d0c", transform=fig.transFigure))
    fig.text(0.06, 0.70, "CRITICAL RAP THEORY", color=GREEN, fontsize=58, fontweight="bold")
    fig.text(0.06, 0.56, "Who dies in the rap game, and why the numbers matter", color=INK, fontsize=24)
    fig.text(0.06, 0.47, "55% of U.S. hip-hop and rap artist deaths, 1987-2014, were homicides", color=GREY, fontsize=17)
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="#000000"); plt.close(fig)
    im = Image.open(buf).convert("RGB"); watermark(im)
    path = OUT / f"{name}.webp"; im.save(path, "WEBP", lossless=True, method=6)
    return {"file": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size, "kind": "typographic title card, no photograph"}
manifest["cover"] = title_card("critical-rap-theory-cover")
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
