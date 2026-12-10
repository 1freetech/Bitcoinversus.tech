"""Verify local isolated media fixture in Chromium, not remote playback or live pages."""
import json,pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/"build/sprint-media-qa"
rows=json.loads((OUT/"expected.json").read_text())
checks=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    for width,height in ((360,900),(1440,1000)):
        context=browser.new_context(viewport={"width":width,"height":height})
        # Do not access external providers, send reader data or claim remote playback.
        context.route("**/*",lambda route: route.continue_() if route.request.url.startswith("http://127.0.0.1:4173/") else route.abort())
        page=context.new_page()
        for row in rows:
            problems=[]
            try:
                response=page.goto("http://127.0.0.1:4173"+row["route"],wait_until="domcontentloaded")
                if not response or response.status!=200:problems.append("non-200 local route")
                images=page.locator("article.article-shell img[src^='/__sprint_review/']")
                if images.count()!=1+sum(x in ("photo","observation","chart") for x in row["media_kinds"]):problems.append("unexpected image count")
                for i in range(images.count()):
                    im=images.nth(i);im.scroll_into_view_if_needed()
                    im.evaluate("img => img.decode()")
                    result=im.evaluate("""img => {const b=img.getBoundingClientRect();return {natural:img.naturalWidth,alt:img.alt,current:img.currentSrc,left:b.left,right:b.right};}""")
                    if not result["natural"] or not result["alt"] or result["left"]< -1 or result["right"]>width+1:problems.append("image decode, alt or width failure")
                    if "-MOBILE-" in result["current"] and width!=360:problems.append("wrong responsive source")
                    if width==360 and "qa-chart-" in result["current"] and "-MOBILE-" not in result["current"]:problems.append("mobile chart source missing")
                if page.locator("figure[data-review-kind]").count()!=len(row["media_kinds"]):problems.append("review media count mismatch")
                if page.locator("figure[data-review-kind] figcaption em").count()!=len(row["media_kinds"]):problems.append("missing italic caption")
                if page.evaluate("document.documentElement.scrollWidth > innerWidth+1"):problems.append("horizontal overflow")
                page.evaluate("window.scrollTo(0,0)")
                if row["number"] in (1,3,8,17,18,22,23,24):
                    page.screenshot(path=str(OUT/f"story-{row['number']:02}-{width}px.png"),full_page=True,timeout=15000)
            except Exception as exc:problems.append(str(exc)[:500])
            checks.append({"story":row["number"],"viewport":width,"passed":not problems,"problems":problems})
        context.close()
    browser.close()
summary={"scope":"isolated fixture with actual local review images; remote iframe requests intentionally blocked; no live, rights, playback or final publication certification","checks":checks,"passed":sum(r["passed"] for r in checks),"expected":50}
(OUT/"browser-report.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
assert summary["passed"]==50,"Fixture browser checks failed"
