# Bitcoin Mining Bitesize #01 — Bitcoin Mining Network

- WordPress ID: 38973
- Title: Bitcoin Mining Bitesize #01: Daily Estimated Network Hashrate Falls 6.9% After November Difficulty Increase
- Status: publish, confirmed by separate WordPress view and edit reads after update.
- URL: https://bitcoinversus.tech/2026/12/01/bitcoin-mining-bitesize-001-network-hashrate-decline-december-2026/
- Publication time (site local): 2026-12-01T21:06:01
- Featured media: 38972; chart: 38970; YouTube: S3U-4Orqq8Y. View response includes chart image markup, four internal links and YouTube iframe markup.
- Editor explicitly authorized publication with the previously disclosed open QA limitations. Original approved watermark not applied/verified; cover dimensions 1200 x 630 per media metadata only; native SmartChart app/catalog review incomplete; full v11.0 specification unavailable; partial LieTracker and duplicate review; originating social post/full social discovery incomplete. Chart and cover pixel inspection, actual player playback, accessibility and mobile/desktop visual checks unverified. Independent signed-out public URL check unsuccessful (web retrieval returned internal error); no public HTTP status or visual verification claimed.
- Independent Bitcoin Mining Bitesize rotation: #01 completed at confirmed WordPress publication; next #02 ASIC Hardware. Other rotations unchanged. This archive is the publication and cursor record; prior draft QA ledger remains historical.

## Published Gutenberg source

<!-- wp:paragraph --><p>Bitcoin’s estimated daily network hashrate declined from 970.9 exahashes per second (EH/s) on November 28 to 903.7 EH/s on December 1, 2026, according to the <a href="https://mempool.space/api/v1/mining/hashrate/1m">mempool.space mining data API</a>. The four UTC-dated observations follow the November 27 retarget at block 977,760, when network difficulty increased 7.61% to approximately 145.09 trillion. Our <a href="https://bitcoinversus.tech/2026/11/28/bitcoin-mining-difficulty-145-09-trillion-7-61-percent-november-27-2026/">previous difficulty report</a> examined the increase itself; the subsequent data reveal how estimated computational throughput can change while the consensus difficulty remains fixed.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":38970,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/bitcoin-mining-bitesize-001-daily-hashrate.png" alt="Daily estimated network hashrate: November 28 970.9 EH/s, November 29 950.9 EH/s, November 30 943.1 EH/s, December 1 903.7 EH/s." class="wp-image-38970" /><figcaption class="wp-element-caption">BitcoinVersus.Tech SmartChart. Source: mempool.space mining API; UTC-dated daily estimates, rounded to one decimal place.</figcaption></figure><!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">Four daily estimates, one difficulty epoch</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The reported daily estimates were 970.9 EH/s on November 28, 950.9 EH/s on November 29, 943.1 EH/s on November 30 and 903.7 EH/s on December 1. Comparing the first and final observations yields a decline of approximately 6.9%. The series does not measure every ASIC or establish that 67.2 EH/s of installed capacity was physically disconnected. Network hashrate is inferred from the rate of successful block production and the work required by the difficulty target. Random variation in block discovery can move daily estimates even when actual computing power remains unchanged.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Longer averaging windows reduce statistical noise, but they respond more slowly to changes in fleet operations. Analysts should therefore compare estimates calculated over equivalent periods, rather than treating a daily estimate and a seven-day moving average as interchangeable. Our <a href="https://bitcoinversus.tech/2026/11/30/bitcoin-blackout-mining-centralization-24-percent-hashrate-research-2026/">regional mining outage analysis</a> illustrates why independent operational evidence is necessary before attributing a network-wide movement to a particular location or event.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Why difficulty does not immediately follow hashrate</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The <a href="https://developer.bitcoin.org/devguide/block_chain.html#proof-of-work">Bitcoin developer guide</a> describes the proof-of-work retarget that occurs every 2,016 blocks. Miners continue searching for qualifying block-header hashes under the same difficulty between scheduled adjustments. When actual computational throughput decreases, blocks are expected to arrive more slowly until throughput recovers or difficulty adjusts. The target interval is approximately ten minutes, not a guarantee for individual blocks.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Andreas M. Antonopoulos explains difficulty targeting in the following historical educational video. The discussion provides protocol context, rather than reporting the December 2026 observations:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=S3U-4Orqq8Y","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=S3U-4Orqq8Y
</div></figure><!-- /wp:embed -->

<!-- wp:paragraph --><p><a href="https://www.youtube.com/watch?v=S3U-4Orqq8Y">Watch the original video on YouTube</a> if the embedded player is unavailable.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">What mining operators should monitor</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>At a fixed difficulty, the expected number of blocks found by a particular miner per unit of time depends on its own hashrate, not directly on the number of competing machines. A slower aggregate block rate therefore does not automatically increase expected Bitcoin subsidy revenue per day for an individual miner before the next retarget. Transaction fees, pool payout rules and Bitcoin’s exchange rate may affect realized revenue separately. Our <a href="https://bitcoinversus.tech/2026/12/01/bitcoin-hashprice-record-low-25-93-breakeven-21-6-jth-november-2026/">November hashprice analysis</a> examines the electricity economics of operating ASIC fleets under revenue pressure.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Mining operators can compare accepted pool shares, equipment telemetry, electrical input and longer-period network estimates. As our <a href="https://bitcoinversus.tech/2026/11/30/power-efficiency-theory-the-quantification-of-power-projection/">power projection analysis</a> explains, computational throughput and input electricity are distinct quantities. The observed daily decline does not identify its cause, establish a permanent reduction in mining capacity or determine the next difficulty adjustment. Featured artwork is conceptual.</p><!-- /wp:paragraph -->
