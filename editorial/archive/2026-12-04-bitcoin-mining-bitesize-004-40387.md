# Bitcoin Mining Bitesize #04 — Power Efficiency

- WordPress ID: 40387
- Title: Bitcoin Mining’s Break-Even Ceiling Fell to 15.46 J/TH in November
- Status: PUBLISHED & FULLY VERIFIED.
- Public URL: https://bitcoinversus.tech/2026/12/04/bitcoin-mining-break-even-efficiency-15-46-jth-november-2026/
- Published UTC: 2026-12-05T04:35:29Z.
- Measured comparison: modeled benchmark only, with consistent hosting rates and 1% pool fee; chart and three-rate disclosure verified on desktop and mobile.
- Cover #40652 has approved watermark #34354; SmartChart #10 media #40651. Original applicable multimedia comprises responsive three-rate disclosure and grouped bars; unverified optional video omitted.
- Exact published Gutenberg archive: editorial/archive/2026-12-04-bitcoin-mining-bitesize-004-40387.gutenberg.html, blob 9f0c78b78c5d04d0d56b25ec177b7ae6039b8919, archive commit 3ab5c2f4fec8430f068b38049c626ed526c8360f, independently read back before this cursor record.
- QA record: qa/ledger/2026-12-04-40387-bitcoin-mining-bitesize-004-publication.json
- Independent Bitcoin Mining Bitesize rotation: #04 Power Efficiency completed; next #05 Mining Infrastructure. Prior #03 archive preserved. All unrelated rotations unchanged.

## Exact published Gutenberg source

<!-- wp:paragraph --><p>Bitcoin mining hardware operating at eight cents per kilowatt-hour faced a tighter efficiency threshold in November 2026. In its <a href="https://www.simplemining.io/insights/post/bitcoin-market-report-november-2026">December 1 market report</a>, Simple Mining estimated average November hashprice at $29.98 per PH/s per day, compared with $37.92 in October. The company's modeled Antminer S21+ margin turned negative at an eight-cent hosting rate, while more efficient machines remained above their modeled hosting costs. Our <a href="https://bitcoinversus.tech/2026/11/28/bitcoin-mining-difficulty-145-09-trillion-7-61-percent-november-27-2026/">November difficulty report</a> documented the late-month retarget.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Calculating the efficiency threshold</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Hashprice expresses expected mining revenue per unit of computational throughput over time. At a constant 1 PH/s, a machine efficiency of 16.4 J/TH corresponds to 16.4 kW of electrical input and 393.6 kWh over 24 hours. With a one-percent pool fee, November's average modeled daily revenue becomes $29.68 per PH/s. At eight cents per kilowatt-hour, modeled hosting costs $31.49 per day, producing a $1.81 shortfall before hardware and other expenses.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>For 1 PH/s of constant output, divide daily hashprice after the pool fee by 24 hours and by the hosting rate to obtain the break-even ceiling in J/TH. At $0.08/kWh, November's average supports approximately 15.46 J/TH, down from 19.55 J/TH using October's average under the same assumptions. At $0.065/kWh, November's ceiling rises to approximately 19.03 J/TH. The relationship between electrical input and machine efficiency is explained in our <a href="https://bitcoinversus.tech/2026/10/06/bitcoin-mining-hardware-nameplate-wall-facility-joules-per-terahash/">wall-power analysis</a>.</p><!-- /wp:paragraph -->

<!-- wp:details -->
<details class="wp-block-details"><summary>Compare break-even efficiency at three hosting rates</summary><!-- wp:paragraph -->
<p>At 6.5¢/kWh: 19.03 J/TH. At 8¢/kWh: 15.46 J/TH. At 10¢/kWh: 12.37 J/TH. Each row uses Simple Mining’s November average of $29.98 per PH/s per day, minus a 1% pool fee. Equipment with a lower J/TH value has lower energy cost at the same hashrate.</p>
<!-- /wp:paragraph --></details>
<!-- /wp:details -->

<!-- wp:paragraph --><p>The following comparison normalizes four reported hardware efficiencies to a constant 1 PH/s and assumes uninterrupted operation, a one-percent pool fee and the November average hashprice:</p><!-- /wp:paragraph -->

<!-- wp:image {"id":40651,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/mining-margin-november-benchmark.png" alt="Daily margin at 6.5 and 8 cents per kWh respectively: 9.5 J/TH, $14.86 and $11.44; 12, $10.96 and $6.64; 13.5, $8.62 and $3.76; 16.4, $4.10 and a $1.81 loss." class="wp-image-40651" /><figcaption class="wp-element-caption">Modeled daily revenue less hosting cost at constant output. Negative values do not represent total corporate losses. Source: Simple Mining’s December 1 report.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">Power efficiency and revenue are different measurements</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Reducing energy intensity from 16.4 to 9.5 J/TH reduces electrical input by approximately 42.1% at constant hashrate. At 1 EH/s the modeled load falls from 16.4 MW to 9.5 MW, excluding additional facility overhead. The 6.9 MW difference corresponds to 165.6 MWh over a full day. Actual deployed efficiency varies with operating conditions, board configuration and firmware, as our <a href="https://bitcoinversus.tech/2026/12/04/d-central-mining-facts-canon-asic-voltage-domains-s19-s21-december-2026/">ASIC voltage-domain report</a> explains.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">A moving operational boundary</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>A separate <a href="https://www.viabtc.com/en/blog/Perspectives-viabtc-november-2026-mining-review-falling-prices-outweigh-difficulty-relief-1104?category=0">December 1 ViaBTC review</a> estimated November 30 hashprice at $25.80 per PH/s per day. Applying the same pool fee and eight-cent rate produces a tighter 13.30 J/TH break-even ceiling. That daily snapshot is not interchangeable with the November average or the <a href="https://bitcoinversus.tech/2026/12/01/bitcoin-hashprice-record-low-25-93-breakeven-21-6-jth-november-2026/">earlier daily low</a> under a different power-rate assumption. Simple Mining’s <a href="https://www.simplemining.io/hashprice">separately maintained index</a> puts November at $30.08 using six-hour readings, which would give 15.51 J/TH at the same rate. The chart uses the figures from its dated report throughout. Fleet replacement decisions also involve acquisition prices, uptime, depreciation and available power capacity. Our <a href="https://bitcoinversus.tech/2026/12/03/bitcoin-mining-bitesize-002-cleanspark-asic-inventory-335168-miners-2026/">CleanSpark fleet inventory report</a> distinguishes installed equipment from operating assets. The quoted hosting rates are scenarios, not estimates of what major miners actually pay. Grid-purchased power, behind-the-meter generation at a grid-connected facility, and fully off-grid generation can carry different costs. A mine using stranded gas pays for more than fuel: generator maintenance, downtime and cooling also matter. A bill or measured site cost, rather than a benchmark tariff, is the right input for a site-level model.</p><!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
