# Bitaxe Developers Identify 6,904 Active Hashing Units per BM1373 ASIC

WordPress ID: 38626
Status: publish
Published: 2026-12-01T15:38:32
Canonical: https://bitcoinversus.tech/2026/12/01/bitaxe-bm1373-6904-active-small-cores-naja-duo-telemetry-december-2026/
Featured media: 38622

<!-- wp:paragraph -->
<p>Open-source mining developers closed a technical investigation into the BM1373 Bitcoin mining ASIC on December 1, 2026, after testing a dual-chip Bitaxe Naja Duo. The <a href="https://github.com/bitaxeorg/ESP-Miner/issues/2102">public engineering discussion</a> documents a final result of 6,904 active small hashing cores per chip, compared with an earlier firmware configuration of 6,725. The finding concerns expected-hashrate calibration and telemetry accuracy, rather than a physical increase in silicon throughput. Our <a href="https://bitcoinversus.tech/2026/11/29/nerdqaxe-113-rc1-bitcoin-mining-dual-fan-ethernet-november-2026/">coverage of NerdQAxe firmware</a> examines another example of the importance of reliable miner telemetry.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Counting active cores through returned work</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The developers initially inferred the core count by comparing changes in hardware hash counters over a measured interval against clock frequency. An alternative diagnostic examined identifiers returned with ASIC results, allowing the software to map observed activity to individual hashing units. In a November 30 follow-up using a corrected test build, both chips reported 432 larger core groups and 6,904 active small cores. Two groups on each chip showed 12 active units instead of 16. The contributor reported approximately 230,000 results across the two devices during the final half-hour test.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The earlier probe had produced inconsistent per-chip counts because its interpretation of the result fields was incomplete. Subsequent decoding distinguished which ASIC produced the result. The thread also describes a local Stratum V2 compatibility issue encountered during testing; the final run reported 145 accepted pool shares and no rejected shares. The measurements are contributor-reported observations on the tested hardware, not a manufacturer's die specification or an independent laboratory audit.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following September community post introduces the dual-BM1373 Naja Duo hardware and links to a detailed review. It predates the December telemetry finding:</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://www.reddit.com/r/SoloSatoshi/comments/1w83f0m/bitaxe_naja_duo_full_detailed_video_review_is/[/embed]
<!-- /wp:shortcode -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why expected hashrate can change without faster silicon</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>An expected-hashrate model uses the number of hashing units and their operating frequency. Substituting the experimentally observed 6,904 for the earlier 6,725 increases the nominal model by about 2.66%, assuming the same clock and work per cycle. At an illustrative 327 MHz, the corresponding model estimates are about 2.20 TH/s and 2.26 TH/s per chip. Neither calculation demonstrates additional completed hashes after a firmware update. The measured electrical input and actual useful work remain necessary to establish energy efficiency. Our <a href="https://bitcoinversus.tech/2026/11/29/luxor-intelligent-miner-volume-ii-10mw-s21-pro-11-5-percent-gross-profit-november-2026/">variable-power mining analysis</a> explains why clock settings and electricity consumption must be evaluated together.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Solo Satoshi's earlier video provides a physical walkthrough of the Naja Duo and its cooling and power constraints:</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://www.youtube.com/watch?v=gknNIwWRnR8[/embed]
<!-- /wp:shortcode -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Implications for firmware and diagnostics</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The <a href="https://github.com/bitaxeorg/naja-duo">open hardware repository</a> publishes the two-chip board design. A separate <a href="https://github.com/bitaxeorg/ESP-Miner/issues/2106">November 16 issue</a> documents a reported register-addressing discrepancy on the same platform; the author did not establish a clear error-rate improvement from correcting it. These investigations reinforce the distinction between hardware correctness, reporting accuracy and useful throughput. Operators can compare measured pool shares, hardware error counts and power draw, following the principles in our <a href="https://bitcoinversus.tech/2026/11/26/oshre-012-asic-hashboard-crc-hardware-error-counters/">ASIC hashboard diagnostics lesson</a> and <a href="https://bitcoinversus.tech/2026/11/30/braiins-toolbox-2611-tls-bulk-asic-miner-controls-november-2026/">fleet-management coverage</a>. The December issue closure does not by itself confirm distribution of a new stable firmware binary; consult the project's official releases before updating.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><em><strong>BitcoinVersus.Tech Editor’s Note:</strong> We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support our research initiatives, please scan the QR code below to donate 5,000 sats.</em></p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":24043,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png" alt="Original BitcoinVersus.Tech donation QR code" class="wp-image-24043" /></figure><!-- /wp:image -->
