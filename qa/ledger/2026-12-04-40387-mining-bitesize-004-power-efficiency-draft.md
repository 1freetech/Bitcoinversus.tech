# Bitcoin Mining Bitesize #04 — Power Efficiency

- WordPress 40387, draft. Prior #03 published archive confirmed #04 next. {"status":"draft","featured_media":40386,"chart":true,"video":true,"footer":true,"internal_links":4,"words":438,"prohibited":null}.
- Dec 1 Simple Mining report gives November $29.98/PH/s/day versus October $37.92; ViaBTC Dec 1 review gives Nov 30 $25.80/PH/s/day. Modeled threshold at $0.08/kWh and 1% pool fee: 15.4584 J/TH vs 19.5525 in October; daily snapshot 13.3031. At $0.065/kWh November threshold 19.0258. Chart normalized 1 PH/s; no total profitability claim. Four model efficiencies 9.5,12,13.5,16.4 J/TH from Simple Mining. Separate report already used for November pool concentration; current focus distinct. WordPress published keyword screens did not reveal matching efficiency-threshold article; exhaustive draft and archive duplicate search not completed.
- Reviewed all 100 chart names; selected grouped bars #10. Chart 40384 QuickChart-rendered, not native SmartChart app execution. Cover 40386 cropped from 40385, metadata 1200×630, oil painting prompt following colored pencil. Approved watermark not applied; actual media pixels not inspected. Contextual Hashrate Index YouTube PqwbXPoQY0k inserted; original source-specific social post not found in limited searches, comprehensive platform search incomplete. Live playback, browser/desktop/mobile visual QA and original watermark remain unverified. LieTracker first 65 lines reviewed. No explicit publication exception for #04; no publication or rotation mutation.

## Saved Gutenberg draft source

<!-- wp:paragraph --><p>Bitcoin mining hardware operating at eight cents per kilowatt-hour faced a tighter efficiency threshold in November 2026. In its <a href="https://www.simplemining.io/insights/post/bitcoin-market-report-november-2026">December 1 market report</a>, Simple Mining estimated average November hashprice at $29.98 per PH/s per day, compared with $37.92 in October. The company's modeled Antminer S21+ margin turned negative at an eight-cent hosting rate, while more efficient machines remained above their modeled hosting costs. Our <a href="https://bitcoinversus.tech/2026/11/28/bitcoin-mining-difficulty-145-09-trillion-7-61-percent-november-27-2026/">November difficulty report</a> documented the late-month retarget.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Calculating the efficiency threshold</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Hashprice expresses expected mining revenue per unit of computational throughput over time. At a constant 1 PH/s, a machine efficiency of 16.4 J/TH corresponds to 16.4 kW of electrical input and 393.6 kWh over 24 hours. With a one-percent pool fee, November's average modeled daily revenue becomes $29.68 per PH/s. Eight-cent hosting consumes $31.49 per day at that efficiency, producing a $1.81 shortfall before hardware and other expenses.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The maximum break-even energy intensity is calculated by dividing net daily hashprice by 24 times the hosting rate. At $0.08/kWh, November's average supports approximately 15.46 J/TH, down from 19.55 J/TH using October's average under the same assumptions. At $0.065/kWh, November's ceiling rises to approximately 19.03 J/TH. The relationship between electrical input and machine efficiency is explained in our <a href="https://bitcoinversus.tech/2026/10/06/bitcoin-mining-hardware-nameplate-wall-facility-joules-per-terahash/">wall-power analysis</a>.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The following comparison normalizes four reported hardware efficiencies to a constant 1 PH/s and assumes uninterrupted operation, a one-percent pool fee and the November average hashprice:</p><!-- /wp:paragraph -->

<!-- wp:image {"id":40384,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/november-2026-mining-efficiency-hosting-margin-per-ph.png" alt="Daily modeled margin per PH/s at 6.5 and 8 cents per kWh, respectively: 9.5 J/TH $14.86 and $11.44; 12 J/TH $10.96 and $6.64; 13.5 J/TH $8.62 and $3.76; 16.4 J/TH $4.10 and negative $1.81." class="wp-image-40384" /><figcaption class="wp-element-caption">BitcoinVersus.tech calculations using Simple Mining's December 1 report. Negative values indicate revenue below modeled hosting costs, not total corporate losses.</figcaption></figure><!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">Power efficiency and revenue are different measurements</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Reducing energy intensity from 16.4 to 9.5 J/TH reduces electrical input by approximately 42.1% at constant hashrate. At 1 EH/s the modeled load falls from 16.4 MW to 9.5 MW, excluding additional facility overhead. The 6.9 MW difference corresponds to 165.6 MWh over a full day. Actual deployed efficiency varies with operating conditions, board configuration and firmware, as our <a href="https://bitcoinversus.tech/2026/12/04/d-central-mining-facts-canon-asic-voltage-domains-s19-s21-december-2026/">ASIC voltage-domain report</a> explains.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Hashrate Index explains the market mechanics of hashrate and mining revenue in the following earlier educational video:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=PqwbXPoQY0k","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=PqwbXPoQY0k
</div></figure><!-- /wp:embed -->

<!-- wp:paragraph --><p><a href="https://www.youtube.com/watch?v=PqwbXPoQY0k">Watch the original video</a> if the player is unavailable.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">A moving operational boundary</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>A separate <a href="https://www.viabtc.com/en/blog/Perspectives-viabtc-november-2026-mining-review-falling-prices-outweigh-difficulty-relief-1104?category=0">December 1 ViaBTC review</a> estimated November 30 hashprice at $25.80 per PH/s per day. Applying the same pool fee and eight-cent rate produces a tighter 13.30 J/TH break-even ceiling. That daily snapshot is not directly interchangeable with November's monthly average. Fleet replacement decisions also involve acquisition prices, uptime, depreciation and available power capacity. Our <a href="https://bitcoinversus.tech/2026/12/03/bitcoin-mining-bitesize-002-cleanspark-asic-inventory-335168-miners-2026/">CleanSpark fleet inventory report</a> distinguishes installed equipment from operating assets. These calculations isolate operating energy economics, not return on investment or a forecast of December revenue. Featured artwork is conceptual.</p><!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
