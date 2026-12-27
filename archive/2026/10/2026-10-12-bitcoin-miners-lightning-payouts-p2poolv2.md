---
title: "Bitcoin Miners Explore Lightning Payouts With P2Poolv2"
date: 2026-10-12
published: "2026-10-12T17:09:11"
modified: "2026-10-12T23:35:36"
wordpress_post_id: 24087
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/12/bitcoin-miners-lightning-payouts-p2poolv2/"
featured_media_id: 24092
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong>A new Bitcoin mining payment design is exploring how decentralized pool participants could receive rewards through Lightning, Ark and Cashu, rather than relying exclusively on conventional on-chain payouts.</strong> The approach was presented at bitcoin++ Berlin on October 3, 2026.</p>

<p class="wp-block-paragraph">The conference program lists a technical session, <a href="https://www.btcplusplus.dev/berlin26">“Payments for Miners With P2Poolv2 Share Chain,”</a> by P2Poolv2 contributor Kulpreet Singh. The talk describes how Bitcoin Script support and a Bitcoin Core-compatible JSON API can enable on-chain and off-chain swaps for miner payments. It is a technical proposal and demonstration topic, not evidence that every P2Poolv2 miner already receives payouts through these systems.</p>

<p class="wp-block-paragraph"><strong>Why payouts matter:</strong> Mining pools typically track shares, calculate rewards, credit balances and send external payments according to thresholds and schedules. Small miners may accumulate balances for days before reaching a withdrawal threshold. A payment channel or swap could change how a reward is delivered, but it also introduces liquidity, routing, fee and trust-model considerations.</p>

<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-lang="en" data-dnt="true" data-partner="jetpack"><p lang="en" dir="ltr">Two big differences from original p2pool:<br><br>1. A sharechain design to reduce the number of orphans. Using advances in our understanding of uncles and DAG based consensus protocols. MVP will be a simple chain with three uncles per block. Then we improve, as required.<br><br>2. Payout…</p>&mdash; jungly (@jungly) <a href="https://x.com/jungly/status/1959882520855535827?ref_src=twsrc%5Etfw">August 25, 2025</a></blockquote></div>
<p class="wp-block-paragraph">An <a href="https://www.viabtc.com/en/blog/Mining-mining-pool-payout-schedules-compared-settlement-thresholds-and-withdrawal-timing-939?category=0">October 8 ViaBTC comparison</a> emphasizes that reward settlement, internal crediting and external payout are different events. Hourly accounting does not necessarily mean an hourly payment to a miner’s wallet. The distinction remains important regardless of whether payouts use Bitcoin’s base layer or Lightning.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/0lRXzaaYrZs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
<p class="wp-block-paragraph">Bitcoin Optech also <a href="https://bitcoinops.org/en/newsletters/2026/09/04/">covered a separate September proposal</a> for mining pools to use silent payments directly in coinbase transactions. That design aims to improve payout address privacy. It is distinct from the P2Poolv2 off-chain swap discussion, but both efforts show continuing experimentation with the payment plumbing behind mining.</p>

<p class="wp-block-paragraph">For operators, the questions are concrete: What is the effective payout fee? How quickly does a balance become spendable? Who holds funds before payout? Can a miner independently verify its share accounting? And what happens if Lightning liquidity is unavailable? No single delivery mechanism answers every question.</p>

<p class="wp-block-paragraph">The practical takeaway is that mining payment infrastructure is evolving beyond a simple “pool sends BTC once per day” model. The engineering work is promising, but production reliability and custody assumptions must be evaluated before a miner changes payout settings.</p>

<hr class="wp-block-separator has-alpha-channel-opacity" />

<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>

<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</p>

<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code for BitcoinVersus.Tech" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>