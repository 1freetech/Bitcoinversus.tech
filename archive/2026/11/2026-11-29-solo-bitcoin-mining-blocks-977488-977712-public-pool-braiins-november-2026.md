---
post_id: 37621
title: "Two Solo Bitcoin Blocks Generate 6.34036 BTC in Gross Rewards on November 25–26"
date: "2026-11-29T18:18:55"
modified: "2026-12-29T15:29:16"
permalink: "https://bitcoinversus.tech/2026/11/29/solo-bitcoin-mining-blocks-977488-977712-public-pool-braiins-november-2026/"
categories: [57414501]
featured_media: 63979
status: publish
public_body_sha256: "30ca8e3831e84ba33b042fcfa5b08845558b7edcf238b0525b86c7c70a72cd73"
---

<p class="wp-block-paragraph">Two Bitcoin blocks attributed to solo-mining services were recorded on November 25 and 26, 2026, according to <a href="https://bennet.org/resources/solo-block-tracker/">Bennet&#8217;s Solo Block Tracker</a> and <a href="https://lnsolo.com/solo/blocks">LN Solo&#8217;s historical block list</a>. Public Pool was credited with block 977,488 and Braiins Solo with block 977,712. Their gross rewards totaled approximately 6.34036 BTC. The records follow our <a href="https://bitcoinversus.tech/2026/11/21/solo-bitcoin-miner-471ths-block-976642-november-2026/">earlier coverage of a separate solo-mined block</a> and demonstrate why an individual block reward is not evidence of predictable mining income.</p>

<h2 class="wp-block-heading">Two blocks, different pool services</h2>

<p class="wp-block-paragraph">The Public Pool block was recorded at 08:57 UTC on November 25 with a gross reward of approximately 3.17831 BTC. The Braiins Solo block followed at 21:28 UTC on November 26 with approximately 3.16205 BTC. Both included the protocol&#8217;s 3.125 BTC subsidy; the balance represented transaction fees. Together, the subsidies accounted for 6.25 BTC and fees accounted for approximately 0.09036 BTC before any pool deductions. The block timestamps are recorded by blockchain explorers, not measurements of how long the miners had operated.</p>

<p class="wp-block-paragraph">Interactive blockchain record, Mempool.space: <a href="https://mempool.space/block/977488">inspect block 977,488, its transactions and coinbase transaction</a>.</p>

<p class="wp-block-paragraph">Interactive blockchain record, Mempool.space: <a href="https://mempool.space/block/977712">inspect block 977,712, its transactions and coinbase transaction</a>.</p>

<h2 class="wp-block-heading">Solo payout does not establish machine ownership</h2>

<p class="wp-block-paragraph">Public Pool&#8217;s <a href="https://github.com/benjamin-wilson/public-pool">open-source Stratum server</a> allows mining clients to receive candidate work through a pool interface. Braiins Solo also supports solo payout arrangements and its operator documents a marketplace for rented hashrate. A payout credited to an address does not reveal whether its operator owns one ASIC, operates a fleet, rents computing power or combines multiple sources. The cited tracker explicitly leaves the hashrate for both winning blocks unknown. The public records therefore cannot substantiate claims about a particular home miner, machine price, electricity bill or profit.</p>

<p class="wp-block-paragraph">Operator dashboard: <a href="https://hashpower.braiins.com/solo/bc1q0n9j06kkljvpnsrdsfxl86n3p0p4uw444h8zu0">Braiins Solo address statistics for the address identified by the tracker</a>. Current statistics may differ from historical mining conditions. See our <a href="https://bitcoinversus.tech/2026/11/22/nicehash-virtual-machine-mining-sha256-usdt-hashrate-rental-2026/">analysis of rentable SHA-256 computing capacity</a> for the distinction between renting and owning equipment.</p>

<h2 class="wp-block-heading">Why expected waiting time matters</h2>

<p class="wp-block-paragraph">A miner&#8217;s expected block production depends on its fraction of network hashrate. For an illustrative constant network of 1,000 EH/s and a miner delivering 100 TH/s continuously, the miner supplies one ten-millionth of network computing power. At the protocol&#8217;s target average of 144 blocks per day, its expected production is 0.0000144 blocks per day, corresponding to a mean waiting time of roughly 190 years. Under a constant-rate Poisson approximation, the probability of finding at least one block in a 365-day year is approximately 0.52%. Actual outcomes depend on changing difficulty, downtime and effective hashrate. The calculation describes a hypothetical miner, not either November winner.</p>

<p class="wp-block-paragraph">The latest <a href="https://bitcoinversus.tech/2026/11/28/bitcoin-mining-difficulty-145-09-trillion-7-61-percent-november-27-2026/">difficulty adjustment</a> also illustrates why a fixed-hashrate example cannot serve as a permanent earnings projection. Difficulty governs the target threshold that determines whether a hash is accepted as proof of work.</p>

<h2 class="wp-block-heading">The infrastructure implications</h2>

<p class="wp-block-paragraph">Solo services remove the frequent proportional payouts associated with conventional pooled mining. They do not necessarily remove dependence on a third-party coordinator for candidate block construction, networking or reward handling. A miner seeking more control must distinguish payout arrangements from block-template selection and node validation. Our <a href="https://bitcoinversus.tech/2026/11/22/datum-gateway-051-foreman-own-block-templates-bitcoin-mining-2026/">DATUM infrastructure analysis</a> examines one approach to miner-controlled templates. The two November blocks establish that solo-service participants obtained gross block rewards, but provide no denominator for estimating the success rate of all participants or the profitability of their hardware.</p>

<p class="wp-block-paragraph">Media note: source-hosted interactive blockchain records and the operator dashboard are linked directly rather than presented as tested in-page embeds. Their browser playback and responsive behavior have not been independently verified.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support our independent research, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>