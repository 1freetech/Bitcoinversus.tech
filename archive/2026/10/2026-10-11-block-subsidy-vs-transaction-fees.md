---
title: "Block Subsidy vs. Transaction Fees"
date: 2026-10-11
published: "2026-10-11T17:41:55"
modified: "2026-10-11T17:41:55"
wordpress_post_id: 23684
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/block-subsidy-vs-transaction-fees/"
featured_media_id: 23682
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Bitcoin miners earn two different types of revenue when they find a valid block: the block subsidy and transaction fees. Together they make up the miner’s block reward, but only one of them creates new bitcoin.</strong></p>



<p class="wp-block-paragraph"><strong>Block subsidy = newly created BTC.</strong><br><strong>Transaction fees = existing BTC transferred from users to the miner.</strong></p>



<p class="wp-block-paragraph">That distinction matters because Bitcoin’s subsidy keeps shrinking through halvings, while transaction fees are expected to become a larger part of miner revenue over the long run.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/-Z-wkRKxSfs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>GoMining’s mining-basics lesson separates the Bitcoin block subsidy from transaction-fee revenue and explains why both matter to miner economics.</em></figcaption></figure>



<h2 class="wp-block-heading">The block subsidy creates new bitcoin</h2>



<p class="wp-block-paragraph">The block subsidy is the protocol-defined amount of new bitcoin a miner may create in the coinbase transaction when it finds a valid block. The subsidy is Bitcoin’s issuance mechanism.</p>



<p class="wp-block-paragraph">Bitcoin’s current subsidy is <strong>3.125 BTC per block</strong>. At the target pace of roughly 144 blocks per day, that works out to about <strong>450 newly issued BTC per day</strong>.</p>



<p class="wp-block-paragraph">Our recent explainer <a href="https://bitcoinversus.tech/2026/10/11/how-many-bitcoin-are-rewarded-every-day/">How Many Bitcoin Are Rewarded Every Day?</a> walks through that math in detail.</p>



<h2 class="wp-block-heading">Transaction fees do not create new bitcoin</h2>



<p class="wp-block-paragraph">Every Bitcoin transaction may include a fee. When a miner includes that transaction in a block, the fee can be collected by the miner through the coinbase transaction.</p>



<p class="wp-block-paragraph">Those fees are not newly issued coins. The bitcoin already existed. It simply moves from the transaction sender to the miner.</p>



<p class="wp-block-paragraph">If a block contains a 3.125 BTC subsidy and 0.25 BTC of transaction fees, the miner receives:</p>



<p class="wp-block-paragraph"><strong>3.125 BTC subsidy + 0.25 BTC fees = 3.375 BTC total block reward.</strong></p>



<p class="wp-block-paragraph">Only the 3.125 BTC increases Bitcoin’s circulating supply.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" data-attachment-id="23683" data-permalink="https://bitcoinversus.tech/bitcoin-mining-hardware-2021/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoin-mining-hardware-2021-rotated-1.jpg?fit=4032%2C3024&amp;ssl=1" data-orig-size="4032,3024" data-comments-opened="1" data-image-meta="{&quot;aperture&quot;:&quot;1.8&quot;,&quot;camera&quot;:&quot;iPhone X&quot;,&quot;created_timestamp&quot;:&quot;1619012944&quot;,&quot;focal_length&quot;:&quot;4&quot;,&quot;iso&quot;:&quot;100&quot;,&quot;shutter_speed&quot;:&quot;0.076923076923077&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="Bitcoin Mining Hardware" data-image-description="&lt;p&gt;Bitcoin mining hardware photographed April 21, 2021 by David290 via Wikimedia Commons under CC BY-SA 4.0.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;Bitcoin miners earn both the block subsidy and transaction fees when they find a valid block. Photo: David290/Wikimedia Commons, CC BY-SA 4.0.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoin-mining-hardware-2021-rotated-1.jpg?fit=1024%2C768&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoin-mining-hardware-2021.jpg?ssl=1" alt="Bitcoin mining hardware operating in a mining setup." class="wp-image-23683" /><figcaption class="wp-element-caption"><em>Bitcoin miners earn both the block subsidy and transaction fees when they find a valid block. Photo: David290/Wikimedia Commons, CC BY-SA 4.0.</em></figcaption></figure>



<h2 class="wp-block-heading">The block reward is subsidy plus fees</h2>



<p class="wp-block-paragraph">The phrase <strong>block reward</strong> is often used casually to mean the subsidy alone, but technically the miner’s total block revenue includes both components:</p>



<p class="wp-block-paragraph"><strong>Block reward = block subsidy + transaction fees.</strong></p>



<p class="wp-block-paragraph">That is why two blocks found at the same subsidy can pay miners different amounts. The subsidy is fixed by consensus for the current halving era, while fee revenue changes from block to block.</p>



<h2 class="wp-block-heading">The subsidy is predictable; fees are market-driven</h2>



<p class="wp-block-paragraph">Bitcoin’s subsidy schedule is predetermined. It falls by half every 210,000 blocks. Everyone can calculate the current subsidy from block height.</p>



<p class="wp-block-paragraph">Transaction fees are different. They emerge from demand for limited block space. Users choose fee rates, wallets estimate what may be needed for confirmation, and miners generally prefer transactions that offer higher fee revenue for the available block space.</p>



<p class="wp-block-paragraph">When the mempool is quiet, low-fee transactions may clear quickly. When demand surges, users can compete more aggressively for inclusion and miner fee revenue can rise sharply.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">just a reminder that the bitcoin mempool is empty <a href="https://t.co/FfxYIuN6fk">pic.twitter.com/FfxYIuN6fk</a></p>&mdash; Alex Thorn (@intangiblecoins) <a href="https://x.com/intangiblecoins/status/2043001350628184497?ref_src=twsrc%5Etfw">April 11, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Galaxy Digital research head Alex Thorn highlighted an unusually empty Bitcoin mempool in April 2026—a useful example of a low-demand fee environment where miners cannot rely on large transaction-fee revenue.</em></figcaption></figure>



<h2 class="wp-block-heading">The halving only cuts the subsidy</h2>



<p class="wp-block-paragraph">A Bitcoin halving does not cut transaction fees in half. It cuts only the block subsidy.</p>



<p class="wp-block-paragraph">Before the April 2024 halving, miners could create 6.25 BTC per valid block. After block 840,000, that fell to 3.125 BTC. Transaction fees remained whatever users were willing to pay for block space.</p>



<p class="wp-block-paragraph">BitcoinVersus covered the approaching change in <a href="https://bitcoinversus.tech/2024/02/23/the-bitcoin-halving-is-otw-heres-what-you-need-to-know/">our February 2024 halving explainer</a>, when expected new issuance was still approximately 900 BTC per day. After the halving, expected issuance dropped to roughly 450 BTC per day.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/qoOfikLKbDY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Bitcoin University explains the halving schedule and why a functioning fee market becomes increasingly important as the subsidy declines.</em></figcaption></figure>



<h2 class="wp-block-heading">Fees can temporarily exceed the subsidy</h2>



<p class="wp-block-paragraph">Nothing in Bitcoin requires transaction fees to remain smaller than the subsidy. During periods of intense block-space demand, fee revenue can approach or even exceed the subsidy in individual blocks.</p>



<p class="wp-block-paragraph">That does not mean Bitcoin has permanently transitioned to a fee-funded security model. Fee spikes can be brief, while the subsidy provides a much more predictable baseline during each halving era.</p>



<h2 class="wp-block-heading">Subsidy revenue declines mechanically</h2>



<p class="wp-block-paragraph">The subsidy follows a known path:</p>



<ul class="wp-block-list"><li>2009: 50 BTC per block</li><li>2012: 25 BTC</li><li>2016: 12.5 BTC</li><li>2020: 6.25 BTC</li><li>2024: 3.125 BTC</li><li>Next halving: 1.5625 BTC</li></ul>



<p class="wp-block-paragraph">That shrinking subsidy is part of why miner economics become tighter over time unless higher Bitcoin prices, stronger fee revenue, better hardware efficiency, or lower operating costs offset the reduction.</p>



<p class="wp-block-paragraph">We were already examining that pressure in <a href="https://bitcoinversus.tech/2024/01/10/a-brief-analysis-on-luxors-hashprice-predictions-for-bitcoins-future/">our January 2024 analysis of Luxor’s hashprice outlook</a>. Hashprice ultimately reflects the revenue pool miners are competing for—including both subsidy and fee income.</p>



<h2 class="wp-block-heading">Fees are Bitcoin’s long-term miner-revenue transition</h2>



<p class="wp-block-paragraph">Bitcoin’s subsidy cannot remain the dominant miner incentive forever because it keeps halving. Far in the future, when subsidy issuance becomes negligible, miners will increasingly depend on transaction fees.</p>



<p class="wp-block-paragraph">That is why Bitcoin’s fee market is more than an inconvenience for users. It is part of the long-term economic design that pays miners for ordering transactions and extending the proof-of-work chain after new-coin issuance becomes very small.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/hrVCd6Pt4l4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Andreas Antonopoulos discusses Bitcoin’s mining fee market and the long-term question of miner incentives as the block subsidy approaches zero.</em></figcaption></figure>



<h2 class="wp-block-heading">Block subsidy vs. transaction fees</h2>



<figure class="wp-block-table"><table><thead><tr><th>Question</th><th>Block subsidy</th><th>Transaction fees</th></tr></thead><tbody><tr><td>Where does the BTC come from?</td><td>Newly issued by Bitcoin consensus rules</td><td>Existing BTC paid by users</td></tr><tr><td>Does it increase supply?</td><td>Yes</td><td>No</td></tr><tr><td>Current amount</td><td>3.125 BTC per block</td><td>Variable</td></tr><tr><td>Who determines it?</td><td>Consensus rules and block height</td><td>Users, wallet fee selection, block-space demand, and miner transaction selection</td></tr><tr><td>Does the halving reduce it?</td><td>Yes, by 50%</td><td>No direct reduction</td></tr><tr><td>Can it vary block to block?</td><td>No during the same subsidy era</td><td>Yes</td></tr><tr><td>Long-term role</td><td>Declines toward zero</td><td>Expected to become a larger share of miner revenue</td></tr></tbody></table></figure>



<h2 class="wp-block-heading">Why this matters to mining profitability</h2>



<p class="wp-block-paragraph">A miner does not care only about the subsidy. What matters operationally is total revenue compared with total cost.</p>



<p class="wp-block-paragraph">When fees are strong, they can soften the impact of high difficulty or a lower subsidy. When fees are weak, miners depend more heavily on Bitcoin price, efficient ASICs, cheap electricity, high uptime, and disciplined site operations.</p>



<p class="wp-block-paragraph">This connects directly to <a href="https://bitcoinversus.tech/2026/10/11/hashrate-vs-hashprice/">Hashrate vs. Hashprice</a>: hashprice rises when the revenue available to miners rises, whether that comes from a higher BTC price, stronger transaction fees, or other favorable changes in the mining economy.</p>



<h2 class="wp-block-heading">The easiest way to remember it</h2>



<p class="wp-block-paragraph"><strong>The subsidy is Bitcoin paying miners with newly issued coins. Transaction fees are users paying miners with bitcoin that already exists.</strong></p>



<p class="wp-block-paragraph">Both can land in the same coinbase transaction. Both contribute to miner revenue. But only the subsidy expands Bitcoin’s supply—and that subsidy is designed to keep shrinking.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> The block subsidy is currently 3.125 BTC per valid block. Transaction-fee revenue is variable and can change substantially from block to block. Total miner profitability also depends on difficulty, Bitcoin price, pool economics, electricity, efficiency, uptime, labor, maintenance, and other operating costs.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for Bitcoin mining, ASIC hardware, mining economics, energy, firmware, networking, and open-source infrastructure coverage.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology reporting:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology news and education for informational purposes only.</em></p>
