"""Render QA-only charts with the original approved watermark, never a substitute.
Outputs are review artifacts, not publication-ready assets."""
import json, pathlib, re, urllib.request, io
from PIL import Image, ImageOps
import cairosvg

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPRINT = ROOT / "editorial/archives/2026-12-10-25-story-sprint/"
OUT = ROOT / "build/sprint-release-qa"
OUT.mkdir(parents=True, exist_ok=True)
URL = "https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
report = {"watermark_url": URL, "watermark_status": "not verified", "charts": [], "publication_ready": False}
try:
    request = urllib.request.Request(URL, headers={"User-Agent": "BitcoinVersus.tech release QA"})
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = response.read(4_000_001)
    if len(raw) > 4_000_000:
        raise ValueError("Watermark unexpectedly large")
    original = Image.open(io.BytesIO(raw))
    if original.format != "PNG" or original.size != (2172, 724):
        raise ValueError("Approved original PNG metadata mismatch")
    original.load()
    mark = original.convert("RGB").resize((180, 60), Image.Resampling.LANCZOS)
    report["watermark_status"] = "Original URL PNG retrieved and dimensions matched; manual pixel confirmation required"
    (OUT / "approved-watermark-original.png").write_bytes(raw)
    for path in sorted(SPRINT.glob("qa-chart-*-UNBRANDED.svg")):
        svg = path.read_text()
        if svg.count("QA PREVIEW — NOT FOR PUBLICATION") != 1:
            raise ValueError(f"Missing or duplicate QA marker: {path.name}")
        svg = re.sub(r"<text[^>]*>QA PREVIEW — NOT FOR PUBLICATION</text>", "", svg)
        if "<image" in svg or "BitcoinVersus.tech" in svg:
            raise ValueError(f"Unexpected existing branding: {path.name}")
        rendered = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=1200, output_height=630)
        base = Image.open(io.BytesIO(rendered)).convert("RGB")
        output = Image.new("RGB", (1200, 700), "#000000")
        output.paste(base, (0, 0))
        output.paste(mark, (12, 635))
        dest = OUT / path.name.replace("-UNBRANDED.svg", "-REVIEW.webp")
        output.save(dest, "WEBP", lossless=True, method=6)
        with Image.open(dest) as verified:
            verified.load()
            if verified.format != "WEBP" or verified.size != (1200, 700):
                raise ValueError(f"WebP readback failed: {dest.name}")
        report["charts"].append({"file": dest.name, "size": [1200, 700], "overlays": 1, "status": "rendered; manual visual QA pending"})
    report["photo_assets"] = []
    # Actual NASA STS-93 photograph and Chandra X-ray observation; no synthetic scene.
    for name, url, dimensions, credit in [
        ("story-01-cover-REVIEW.webp", "https://www.chandra.harvard.edu/graphics/resources/illustrations/deploy/deploy1-300.jpg", (1200, 630), "NASA / STS-93 Cady Coleman, July 23 1999; archival photograph"),
        ("story-01-xray-REVIEW.webp", "https://chandra.si.edu/photo/2026/doubleagn/doubleagn_xray.jpg", (1200, 1040), "NASA/CXC/SAO/D. Schwartz et al.; processing NASA/CXC/SAO/N. Wolk; X-ray observation, not an optical photograph"),
    ]:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "BitcoinVersus.tech release QA"})
            with urllib.request.urlopen(req, timeout=20) as res:
                data = res.read(20_000_001)
            if len(data) > 20_000_000:
                raise ValueError("Source image too large")
            with Image.open(io.BytesIO(data)) as im:
                im.load()
                image = ImageOps.contain(im.convert("RGB"), dimensions, Image.Resampling.LANCZOS)
            canvas = Image.new("RGB", dimensions, "black")
            canvas.paste(image, ((dimensions[0]-image.width)//2, (dimensions[1]-image.height)//2))
            canvas.paste(mark, (12, dimensions[1]-72))
            dest = OUT / name
            canvas.save(dest, "WEBP", quality=90, method=6)
            with Image.open(dest) as verified:
                verified.load()
                if verified.format != "WEBP" or verified.size != dimensions:
                    raise ValueError("WebP readback mismatch")
            report["photo_assets"].append({"file": name, "source": url, "credit": credit, "size": list(dimensions), "overlays": 1, "status": "rendered; manual crop, watermark and rights review pending"})
        except Exception as exc:
            report["photo_assets"].append({"file": name, "source": url, "error": str(exc)})
except Exception as exc:
    report["error"] = str(exc)
finally:
    (OUT / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
