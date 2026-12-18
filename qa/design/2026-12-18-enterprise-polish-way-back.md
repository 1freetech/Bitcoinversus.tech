# bv-enterprise-polish-v20261218 — change record and way back

Applied 2026-12-18 to global styles (custom CSS), appended after `/* end bv-home-mobile-topic-tabs-v20261218 */`.

Changes (additive CSS only; no templates, theme or content touched):
1. Article pages ≤1100px: header topic tabs become one swipeable row with a fade edge instead of wrapping to 2–3 rows.
2. Article H1: slight negative tracking and balanced line breaks.
3. Card and rail headlines: balanced line breaks.
4. Dates: tabular numerals.
5. Card images: subtle hover/focus opacity cue (disabled for reduced-motion users).

Way back: delete the block between `/* bv-enterprise-polish-v20261218` and `/* end bv-enterprise-polish-v20261218 */`,
or restore global-styles revision 59041, or re-apply `2026-12-18-global-styles-before-enterprise-polish.json`.

Observed, not changed: some covers from other publishing runs carry a burned-in watermark AND get the
CSS watermark overlay (bv-watermark-v20261121), so they show two marks (e.g. Colovore homepage hero).
Files ending `-singlewm.webp` are excluded from the overlay.
