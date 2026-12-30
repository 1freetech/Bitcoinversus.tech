---
title: "Ethereum Classic Miners Get 12 Months of Client Support as ETC Cooperative Closes"
date: 2026-11-18
published: "2026-11-18T09:32:18"
modified: "2026-11-18T09:32:18"
wordpress_post_id: 33185
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/18/ethereum-classic-classix-four-client-support-gpu-mining-2026/"
featured_media_id: 33186
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Ethereum Classic’s software infrastructure has a new maintenance commitment as a longtime nonprofit supporter prepares to close. The ETC Cooperative announced on November 11, 2026, that it is winding down, with most dissolution work expected before year-end. On November 12, developer group Classix pledged at least twelve more months of maintenance for four Ethereum Classic execution clients. The announcement matters to mining pools and GPU miners because their mining rewards ultimately depend on nodes following valid blockchain rules.</p>

<p class="wp-block-paragraph">The Ethereum Classic network itself is not shutting down. Miners continue performing proof-of-work calculations, while node software verifies blocks, tracks balances and enforces consensus. Closing a funding organization does not switch off those independently operated nodes, although it changes who maintains important software and services.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kork0tvyKeI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Official Classix meetup recording, “Ethereum Classic Clients,” presented by developer Diego López León in Mumbai on November 2, 2026. The talk examines node diversity before the November 12 maintenance pledge.</em></p>

<h2 class="wp-block-heading">Four clients have maintenance support</h2>

<p class="wp-block-paragraph">Classix says Diego López León will continue work on Core-Geth, Go Ethereum Classic (getc), the Besu ETC plugin and the Nethermind ETC plugin for at least a year. Its <a href="https://classix.dev/twelve-more-months-of-etc-clients">November 12 technical statement</a> says Core-Geth is used by approximately 94% of reachable ETC nodes. That is a snapshot of discovered nodes, not a measurement of the percentage of ETC mining hashrate operated by Core-Geth.</p>

<p class="wp-block-paragraph">The concentration creates a correlated software risk: a serious defect in a dominant client may affect many independently operated nodes at once. Supporting alternative clients can help contain certain implementation-specific faults, provided the alternatives are independently tested, maintain protocol compatibility and actually attract operators. Client diversity does not eliminate all consensus or networking risks.</p>

<h2 class="wp-block-heading">Why GPU mining depends on software beyond the graphics card</h2>

<p class="wp-block-paragraph">Ethereum Classic uses Etchash proof of work. A GPU or compatible ASIC performs the hashing calculations, but a pool or mining node constructs candidate blocks and checks consensus rules. GPUs do not individually replace the need for reliable execution clients. An invalid block, faulty transaction state or interrupted node connection can make otherwise productive hashing worthless to the miner.</p>

<p class="wp-block-paragraph">The four maintained implementations share ETC consensus rules but differ in their underlying codebases. Classix favors relatively thin ETC-specific layers on top of upstream Ethereum clients, so security improvements and performance work can be incorporated with fewer custom changes. The Nethermind plugin, for example, supplies ETC-specific functionality without requiring an entirely separate fork of Nethermind.</p>

<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/classix_dev?ref_src=twsrc%5Etfw">Posts by classix_dev</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>


<p class="wp-block-paragraph"><em>Original-source social feed: <a href="https://x.com/classix_dev">Classix on X</a>, including the group’s client maintenance and ecosystem updates. The official account is the source; social posts are not independent audits of node security.</em></p>

<h2 class="wp-block-heading">The Cooperative’s departure has limits</h2>

<p class="wp-block-paragraph">The <a href="https://etccooperative.org/posts/2026-11-11-etc-cooperative-to-wind-down-operations-en">ETC Cooperative</a>, active since 2017, previously funded protocol work, tools and education. Classix’s commitment establishes a defined maintenance period, not a permanent endowment or a promise that every proposed upgrade will reach mainnet. Its prospective Bastion upgrade, ECIP-1130, remains a draft; changes to consensus would require the appropriate development and adoption process.</p>

<p class="wp-block-paragraph">Classix also points to three Core-Geth releases in 2026, including an August update, and continuing work on ETC support in Besu and Nethermind. For operators, release provenance and upgrade guidance are more valuable than assuming the most recently downloaded binary is automatically safe.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/oGrYKD3u83s?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Official Classix recording of Istora Mandiri’s “Ethereum Classic: Past, Present and Future,” Part 1, filmed at the November 2 Mumbai meetup. Historical background on the chain and its governance.</em></p>

<h2 class="wp-block-heading">What miners and pools should monitor next</h2>

<p class="wp-block-paragraph">Pools should review their execution-client versions, trusted release sources, alerting, and recovery plans. Operators relying on Core-Geth can study <a href="https://ethereumclassic.com/core-devs/olympia">current migration guidance</a> before moving to supported releases. Any migration should be tested against the pool’s payout and block-submission systems rather than performed blindly during peak production.</p>

<p class="wp-block-paragraph">BitcoinVersus.Tech’s earlier <a href="https://bitcoinversus.tech/2026/09/06/ethereum-classic-pei-analysis-is-etc-undervalued-in-2026/">Ethereum Classic economic analysis</a> explores network economics; its <a href="https://bitcoinversus.tech/2025/02/03/understanding-mining-algorithms-and-their-role-in-securing-cryptocurrency-networks/">mining-algorithm primer</a> distinguishes proof-of-work systems. Recent reports cover <a href="https://bitcoinversus.tech/2026/11/07/bzminer-10070-moneroocean-gpu-algorithm-profit-switching-november-2026/">GPU miner algorithm switching</a> and <a href="https://bitcoinversus.tech/2026/11/07/quantus-qtc-f2pool-2miners-gpu-mining-poseidon2-postquantum-november-2026/">new GPU mining pools</a>.</p>

<p class="wp-block-paragraph">For ETC, the clearest near-term outcome is continuity: a named maintainer and four supported client paths after the Cooperative winds down. Stronger decentralization requires more operators to deploy and maintain those alternatives, rather than merely having their source code available.</p>

<p class="wp-block-paragraph"><strong>Primary sources:</strong> <a href="https://etccooperative.org/posts/2026-11-11-etc-cooperative-to-wind-down-operations-en">ETC Cooperative, November 11</a>; <a href="https://classix.dev/twelve-more-months-of-etc-clients">Classix, November 12</a>; <a href="https://classix.dev/reflections-on-mumbai">Classix meetup report</a>; <a href="https://ethereumclassic.com/news/etc-cooperative-winds-down">Ethereum Classic network information</a>.</p>