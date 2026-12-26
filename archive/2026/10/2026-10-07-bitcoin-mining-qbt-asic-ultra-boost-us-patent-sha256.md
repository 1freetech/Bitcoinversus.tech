---
post_id: 21618
title: "Bitcoin Mining: New U.S. Patent Targets the SHA-256 Work Inside ASICs"
date: 2026-10-07T17:38:24
modified: 2026-10-07T17:38:24
permalink: https://bitcoinversus.tech/2026/10/07/bitcoin-mining-qbt-asic-ultra-boost-us-patent-sha256/
categories: [57414501]
featured_media: 21617
status: publish
---

<p class="wp-block-paragraph">Quantum Blockchain Technologies has received a U.S. patent for a Bitcoin-mining ASIC technique designed to remove redundant work from the SHA-256 message scheduler. U.S. Patent No. 12,756,574, “Message Scheduling for Cryptographic Hashing,” was issued October 6, 2026, giving QBT an enforceable U.S. right around what it calls ASIC Ultra Boost.</p>



<p class="wp-block-paragraph">This is different from simply shrinking a miner onto a newer process node. As our recent look at <a href="https://bitcoinversus.tech/2026/10/07/bitcoin-mining-bgin-4nm-bt1-asic-first-pass-silicon/">BGIN’s 4 nm BT1 ASIC</a> explained, process technology is only one part of mining-compute performance. QBT is attacking the hashing datapath itself: reuse work that does not change between candidate messages so the circuit can perform fewer operations.</p>



<h2 class="wp-block-heading">What ASIC Ultra Boost Changes</h2>



<p class="wp-block-paragraph">Bitcoin miners repeatedly run SHA-256 while changing portions of candidate block-header data in search of a valid hash. The patented method identifies partially calculated values associated with portions that remain unchanged, stores those values, then reuses them when processing subsequent messages. The <a href="https://patentsgazette.uspto.gov/week40/OG/html/1551-1/US12756574-20261006.html">USPTO patent record</a> lists 18 claims covering this cryptographic-hashing approach.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/0iFN30eYg5c?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>SHA-256 explained visually, including how Bitcoin miners use the hash function.</em></figcaption></figure>



<h2 class="wp-block-heading">The Silicon Savings Are Small—but Real</h2>



<p class="wp-block-paragraph">QBT says post-synthesis analysis on a reference architecture using the open SkyWater 130 nm process reduced silicon area in the SHA-256 message scheduler by 2.42% and register count by 2.82%. Across the complete SHA-256 pipeline, including scheduler and compressor, the reported reductions were 0.81% in area and 1.16% in registers.</p>



<p class="wp-block-paragraph">Those percentages should not be confused with a claim that a finished miner will suddenly improve its wall efficiency by the same amount. Real machine efficiency includes the entire ASIC, voltage regulation, control electronics, fans or pumps and other losses—the same distinction behind why <a href="https://bitcoinversus.tech/2026/10/06/bitcoin-mining-hardware-nameplate-wall-facility-joules-per-terahash/">nameplate, wall and facility J/TH are different measurements</a>.</p>



<h2 class="wp-block-heading">Why the Message Scheduler Matters</h2>



<p class="wp-block-paragraph">A SHA-256 engine is not one giant operation. The message scheduler prepares words that feed the compression rounds, and mining ASICs replicate hashing logic many times to maximize parallel work. Saving circuitry inside a repeatedly instantiated block can therefore matter even when the percentage reduction for one block looks modest.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/95W-aOWvSy0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>A technical walkthrough of Bitcoin mining, SHA-256 hashing and the search for a valid block hash.</em></figcaption></figure>



<p class="wp-block-paragraph">The practical value ultimately depends on the architecture that implements it. QBT says its reference design removes 668 registers per message-scheduler instance, but a commercial ASIC manufacturer would have to integrate the method into its own pipeline, validate timing and physical design, manufacture silicon and prove that the resulting miner produces a worthwhile real-world gain.</p>



<h2 class="wp-block-heading">Patent Granted Does Not Mean Miner Shipping</h2>



<p class="wp-block-paragraph">That distinction is important. <a href="https://news.cision.com/quantum-blockchain-technologies-plc/r/grant-of-us-patent-for-asic-ultra-boost%2Cc4405400">QBT’s October 7 announcement</a> says the company is pursuing licensing and other commercialization arrangements with ASIC manufacturers. It does not announce a mass-produced Ultra Boost miner or independently verified fleet-level efficiency result.</p>



<p class="wp-block-paragraph">For operators, the proof will eventually appear in familiar metrics: stable TH/s, J/TH, accepted-share rate, silicon yield, thermal behavior and uptime. Our explainer on <a href="https://bitcoinversus.tech/2026/10/07/bitcoin-mining-pool-shares-accepted-rejected-stale-vardiff/">accepted, rejected and stale mining shares</a> shows why faster theoretical hashing is only useful when the miner reliably turns that work into valid pool submissions.</p>



<h2 class="wp-block-heading">The Bigger Mining-Compute Race</h2>



<p class="wp-block-paragraph">The patent is another sign that Bitcoin-mining competition is moving deeper into silicon design. Process nodes still matter, but so do scheduler logic, datapath architecture, clocking, voltage, packaging, firmware and system integration. When mature ASICs are already heavily optimized, even relatively small improvements can become interesting if they can be replicated across thousands of hashing engines and millions of machines.</p>



<p class="wp-block-paragraph">For now, ASIC Ultra Boost should be viewed as patented and measured at the synthesized reference-design level—not as a proven commercial-miner efficiency breakthrough. The next meaningful milestone is licensing or silicon implementation that lets miners compare the technique against shipping SHA-256 hardware.</p>



<p class="wp-block-paragraph"><em>Editor’s Note: BitcoinVersus.tech reports on Bitcoin mining hardware from semiconductor design through hashboards, firmware, cooling and fleet operations. This article is informational and is not investment advice.</em></p>
