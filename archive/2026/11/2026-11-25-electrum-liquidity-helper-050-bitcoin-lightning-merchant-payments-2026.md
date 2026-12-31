---
title: "Electrum Plugin Automates Bitcoin Lightning Liquidity for Merchants"
date: 2026-11-25
published: "2026-11-25T18:04:32"
modified: "2026-12-17T13:37:43"
wordpress_post_id: 35445
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/electrum-liquidity-helper-050-bitcoin-lightning-merchant-payments-2026/"
featured_media_id: 35477
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A merchant can own bitcoin in a Lightning wallet and still be unable to receive the next customer payment. The problem is not necessarily a lack of funds, but the direction in which those funds can move through payment channels. On November 17, 2026, the developer of Electrum Liquidity Helper announced version 0.5.0, an open-source plugin designed to automate incoming payment capacity. The <a href="https://github.com/BareBits/electrum_liquidity/blob/v0.5.0/README.md">tagged project documentation</a> describes improved swap handling and independent settings for multiple wallets.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=nYPA-cnpiWQ">The independent Electrum desktop walkthrough</a> explains Lightning channels and submarine swaps.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/nYPA-cnpiWQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Video: An earlier independent Electrum desktop walkthrough explains Lightning channels and submarine swaps. It predates version 0.5.0 and is not a demonstration of the new plugin.</p>



<h2 class="wp-block-heading">Why receiving bitcoin requires capacity</h2>



<p class="wp-block-paragraph">A Lightning channel locks bitcoin into a funding transaction and allows participants to update the allocation between them without recording every payment on the blockchain. The amount allocated to the remote side constrains how much the local wallet can receive. The local side determines its potential sending balance, subject to reserves and routing constraints. Electrum’s <a href="https://electrum.readthedocs.io/en/latest/merchant.html">merchant documentation</a> explains why a newly self-funded channel may not initially accept incoming payments.</p>



<p class="wp-block-paragraph">Consider a hypothetical channel holding 200,000 satoshis, with 140,000 allocated remotely and 60,000 locally. Receiving 100,000 sats would leave approximately 40,000 on the remote side and 160,000 locally, ignoring reserves and fees. A reverse swap moving 100,000 sats out through that channel could restore approximately the original incoming capacity while transferring value to an on-chain balance. The example illustrates accounting, not guaranteed payment execution.</p>



<h2 class="wp-block-heading">Automation rather than manual rebalancing</h2>



<p class="wp-block-paragraph">The BareBits plugin monitors changes to wallet balances, payment channels and swap providers. Its rules engine evaluates a snapshot of current conditions and proposes actions. When automatic operation is enabled, the plugin can initiate channel openings and reverse swaps without individual approval. It can also direct payments to a configured Lightning address instead of returning funds to the blockchain. Electrum’s <a href="https://electrum.readthedocs.io/en/latest/swapserver.html">swap documentation</a> describes the underlying exchange between on-chain and off-chain balances.</p>



<p class="wp-block-paragraph">The version-tagged documentation lists a default channel limit of two, a maximum new channel size of one million sats, a 100,000-sat liquidity goal and a 0.9% reverse-swap fee ceiling. A 100,000-sat swap at that ceiling would have an illustrative maximum cost of 900 sats under the specified fee calculation. Routing conditions, optional development contributions and other operations can affect overall expenses. Automation is disabled by default, and the settings belong to individual wallets rather than the entire Electrum installation.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=dg1fyd5_foA">The archival Electrum Lightning demonstration</a> provides background on wallet integration.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/dg1fyd5_foA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Video: An archival Electrum Lightning demonstration provides historical context on wallet integration.</p>



<h2 class="wp-block-heading">Open-source software is not a security guarantee</h2>



<p class="wp-block-paragraph">The project publishes its <a href="https://github.com/BareBits/electrum_liquidity/blob/v0.5.0/LICENSE">public-domain license</a> and documents a rules engine designed for unit testing, along with integration and regtest infrastructure. Its developer nevertheless explicitly warns that software defects or provider failures can cause financial loss. The project recommends limiting exposure to funds an operator can afford to lose. No independent audit, production reliability benchmark or live transaction test was verified for the release.</p>



<p class="wp-block-paragraph">The broader technical direction resembles other open-source improvements covered by BitcoinVersus.Tech: <a href="https://bitcoinversus.tech/2026/11/22/bitcoin-spscand-silent-payments-electrum-private-scanner-2026/">Electrum silent-payment scanning</a>, <a href="https://bitcoinversus.tech/2026/11/22/breez-sdk-028-silent-payments-spark-bitcoin-wallet-developers-2026/">Breez wallet development tools</a>, <a href="https://bitcoinversus.tech/2026/11/21/openswap-bitcoin-coinswap-privacy-electrum-lightning-2026/">OpenSwap’s on-chain and Lightning integration</a>, and <a href="https://bitcoinversus.tech/2026/11/22/landfall-ocean-lightning-mining-payout-bolt12-bip322-wallet-2026/">Landfall’s mining payout workflow</a>. Each addresses a different infrastructure problem. Automated liquidity may reduce manual work, but reliable merchant payments still depend on channel availability, routing, wallet security and operating costs.</p>



<p class="wp-block-paragraph">Primary sources: <a href="https://github.com/BareBits/electrum_liquidity/releases/tag/v0.5.0">version 0.5.0 release</a>, <a href="https://www.reddit.com/r/Bitcoin/comments/1xyty1y/electrum_liquidity_helper_v050_released/">November 17 developer announcement</a> and the Electrum documentation linked above.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech research donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
