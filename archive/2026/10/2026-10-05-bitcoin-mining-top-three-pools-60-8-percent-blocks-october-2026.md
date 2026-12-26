---
post_id: 21074
title: "Bitcoin Mining: Top 3 Pools Produced 60.8% of Blocks in 24 Hours"
date: "2026-10-05T19:37:12"
modified: "2026-12-17T07:31:22"
permalink: "https://bitcoinversus.tech/2026/10/05/bitcoin-mining-top-three-pools-60-8-percent-blocks-october-2026/"
categories: [57414501,27318186]
featured_media: 21073
status: "publish"
---

<div class="wp-block-group is-layout-flow wp-block-group-is-layout-flow">

<p class="wp-block-paragraph">Bitcoin’s mining layer entered October with a familiar decentralization question: how much block production is being coordinated through a small number of pools?</p>



<p class="wp-block-paragraph">A live <a href="https://pro.startmining.io/en/pools">StartMining pool-economics snapshot</a> on October 5, 2026, counted 176 blocks over the prior 24 hours. Foundry USA produced 47 of them, or 26.7%, while the three largest pools together accounted for 60.8%. On that window, the pool-level Nakamoto coefficient was three—the minimum number of pools whose combined observed block share exceeded 50%.</p>



<p class="wp-block-paragraph">That does not mean three companies own 60.8% of Bitcoin mining machines. Pools coordinate work for many independent miners, and a one-day window is also exposed to ordinary mining luck. But the concentration is still operationally important because pools can influence block construction, payout mechanics, connectivity, and the way miners route hashrate.</p>



<h2 class="wp-block-heading">The one-day snapshot is not an isolated reading</h2>



<h2 class="wp-block-heading">Post-halving pool standings</h2>



<p class="wp-block-paragraph">Maketo’s October 5 post-halving snapshot covers 129,848 blocks. The three leading pools together accounted for 61.2%; this is not the separate one-day snapshot.</p>



<h2 class="wp-block-heading">1. Foundry USA — 29.5%</h2>



<p class="wp-block-paragraph">Foundry USA led the post-halving count.</p>



<p class="wp-block-paragraph">The <a href="https://www.youtube.com/watch?v=5uojSugO5Us">Foundry pool overview</a> provides additional context.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/5uojSugO5Us?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Bitcoin University discusses Foundry&#8217;s role in pooled mining. The video is contextual, not a measurement of the October share.</em></figcaption></figure>



<h2 class="wp-block-heading">2. AntPool — 19.8%</h2>



<p class="wp-block-paragraph">AntPool ranked second in the post-halving dataset.</p>



<figure class="wp-block-image size-full"><img decoding="async" src="https://raw.githubusercontent.com/mempool/mining-pool-logos/master/antpool.svg" alt="AntPool logo"/><figcaption class="wp-element-caption"><em>The AntPool logo identifies the ranked pool. <a href="https://github.com/mempool/mining-pool-logos/blob/master/antpool.svg">Image source</a>.</em></figcaption></figure>



<h2 class="wp-block-heading">3. ViaBTC — 11.9%</h2>



<p class="wp-block-paragraph">ViaBTC ranked third in the post-halving dataset.</p>



<figure class="wp-block-image size-full"><img decoding="async" src="https://raw.githubusercontent.com/mempool/mining-pool-logos/master/viabtc.svg" alt="ViaBTC logo"/><figcaption class="wp-element-caption"><em>The ViaBTC logo identifies the ranked pool. <a href="https://github.com/mempool/mining-pool-logos/blob/master/viabtc.svg">Image source</a>.</em></figcaption></figure>



<h2 class="wp-block-heading">Why the two time windows matter</h2>



<p class="wp-block-paragraph">Source: <a href="https://maketo.com/bitcoin/mining-pools">Maketo&#8217;s block-by-block count since the 2024 halving</a>.</p>



<p class="wp-block-paragraph">The agreement between the short and long windows is the more meaningful signal. A 24-hour pool table can swing when one operator gets lucky or unlucky. A concentration pattern that remains near the same level across more than 129,000 blocks is harder to dismiss as noise.</p>



<p class="wp-block-paragraph">BitcoinVersus has been tracking the other side of this story as well. <a href="https://bitcoinversus.tech/2026/09/30/btrust-stratum-v2-braidpool-bitcoin-core-mining-grants/">Btrust’s funding for Stratum V2 and Braidpool</a> is aimed at giving miners more control over block construction, while the recent <a href="https://bitcoinversus.tech/2026/10/05/bitcoin-mining-ocean-bip-110-rented-hash-fragility/">OCEAN BIP-110 split analysis</a> showed why pool behavior and rented hashrate can matter during contentious network events.</p>



<h2 class="wp-block-heading">Stratum V2 changes what pool concentration means</h2>



<p class="wp-block-paragraph">Pool concentration and miner control are related, but they are not identical. Under the traditional pooled-mining model, a pool server generally constructs the candidate block and participating miners work on the job they are given. Stratum V2’s Job Declaration design can separate those roles by allowing a miner to construct its own block template while still using a pool for share accounting and payouts.</p>



<p class="wp-block-paragraph">That distinction moved from theory to production this year. In June, DMND CEO Alejandro de la Torre <a href="https://twitter.com/bitentrepreneur/status/2070131040992035235">reported the first known mainnet Bitcoin block mined through Stratum V2 Job Declaration</a>, with the miner constructing its own block template rather than accepting transaction selection from the pool.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Our <a href="https://x.com/DMND_Sv2?ref_src=twsrc%5Etfw">@DMND_Sv2</a> pool just mined the first known Bitcoin Stratum V2 block, <br>Block 955,318. Mainnet. <br>A miner built their own block template and mined it through our pool. No pool deciding their transactions for them.</p>&mdash; alejandro de la torre (@bitentrepreneur) <a href="https://x.com/bitentrepreneur/status/2070131040992035235?ref_src=twsrc%5Etfw">June 25, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Alejandro de la Torre describes the first known mainnet Bitcoin block mined through Stratum V2 Job Declaration.</em></figcaption></figure>



<p class="wp-block-paragraph">If miner-selected templates become common, a large pool’s share of block rewards would no longer automatically imply the same share of transaction-selection control. That would not eliminate every centralization concern—payout custody, network connectivity, software concentration and pool policy still matter—but it would narrow one of the most important control points.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_CkS8WyXIQ8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Adopting Bitcoin Cape Town explains how Stratum V2 can move transaction selection from pool operators back toward individual miners.</em></figcaption></figure>



<h2 class="wp-block-heading">Why pool failover still matters for operators</h2>



<p class="wp-block-paragraph">For an individual mining operation, decentralization is not only a protocol debate. It is also a configuration choice. Operators decide which pool receives their primary hashrate, which endpoints sit in failover positions, and how quickly machines can be redirected when performance, policy or connectivity changes.</p>



<p class="wp-block-paragraph">That is why practical pool configuration deserves the same attention as industry-level concentration statistics. The BitcoinVersus <a href="https://bitcoinversus.tech/2026/09/29/axeos-fundamentals-pool-settings-worker-names-failover/">AxeOS guide to pool settings, worker names and failover</a> covers the operational layer miners can control directly.</p>



<h2 class="wp-block-heading">The metric to watch next</h2>



<p class="wp-block-paragraph">The 60.8% figure should not be treated as a permanent market share. Pools gain and lose hashrate, block luck changes, and miners can repoint machines quickly. The more durable question is whether the number of pools needed to exceed half of observed blocks rises over time—and whether miners inside the largest pools increasingly construct their own templates.</p>



<p class="wp-block-paragraph">If those two trends move in opposite directions, Bitcoin could remain concentrated at the payout-pool layer while becoming less concentrated at the block-construction layer. That would be a meaningful structural improvement even before the headline pool percentages change.</p>



<h3 class="wp-block-heading">BitcoinVersus.Tech</h3>



<p class="wp-block-paragraph"><strong>Advertisement</strong></p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech advertisement.</em></figcaption></figure>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

</div>
