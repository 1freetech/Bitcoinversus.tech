---
post_id: 19371
title: "NerdOS 1.1.0.1 Expands the Open-Source Bitcoin Mining Stack"
published: "2026-09-29T10:54:34"
modified: "2026-09-29T10:54:34"
canonical_url: "https://bitcoinversus.tech/2026/09/29/nerdos-1-1-0-1-expands-the-open-source-bitcoin-mining-stack/"
status: publish
categories: [57414501]
featured_media: 19368
---

<p class="wp-block-paragraph"><strong>The open-source Bitcoin mining ecosystem has another current firmware branch to watch: NerdOS 1.1.0.1, released September 24 for Nerdaxe, NerdQaxe and related multi-chip home miners.</strong></p>

<p class="wp-block-paragraph">Unlike Bitaxe devices running AxeOS, the Nerd family uses NerdOS, a related open-source firmware maintained for boards ranging from single-chip Nerdaxe hardware to four-chip NerdQaxe and larger NerdOctaxe designs. A <a href="https://bitaxe.de/en/open-source-bitcoin-mining-guide">current open-mining guide</a> lists version 1.1.0.1 as the September 24 release and describes NerdOS as a branch of the same broader ESP-Miner firmware family.</p>

<h2 class="wp-block-heading">NerdOS gives open miners their own control stack</h2>
<p class="wp-block-paragraph">NerdOS provides the browser-based layer between an operator and the ASIC board. The interface exposes mining status, pool configuration, clock settings, fan control, security options, swarm management and system controls without requiring a separate PC to keep the miner running.</p>

<p class="wp-block-paragraph">The distinction is important because open-source mining is no longer a single-board experiment. The <a href="https://nerdminers.org/">Nerd mining ecosystem</a> documents devices ranging from one BM1370 ASIC to four- and eight-chip designs, with supported hardware including Nerdaxe Gamma, NerdQaxe++, NerdQX and NerdOctaxe variants.</p>

<h2 class="wp-block-heading">Four BM1370 chips put NerdQaxe++ near 5 TH/s</h2>
<p class="wp-block-paragraph">One of the better-known NerdOS targets is the NerdQaxe++. It combines four BM1370 ASICs on one open board rather than the single chip used by a Bitaxe Gamma. Published firmware-based configuration data places the board around 4.9 TH/s at roughly 76 watts under its standard settings, although actual performance depends on hardware revision, cooling and tuning.</p>

<p class="wp-block-paragraph">That makes the project an interesting bridge between tiny desktop miners and conventional industrial ASICs. BitcoinVersus.Tech recently covered <a href="https://bitcoinversus.tech/2026/09/27/bitaxe-pool-adds-encrypted-stratum-v2-mining-through-axeos/">Bitaxe adding encrypted Stratum V2 pool connectivity through AxeOS</a>, <a href="https://bitcoinversus.tech/2026/09/27/nmaxe-v3-1-03-adds-nexus-support-and-safer-bitcoin-miner-recovery/">NMAxe&#8217;s latest open-miner firmware work</a>, and <a href="https://bitcoinversus.tech/2026/09/27/bitcoin-solo-mining-lands-three-blocks-in-22-hours/">three solo-mined Bitcoin blocks landing within 22 hours</a>. NerdOS represents another independently developed branch of that home-mining movement.</p>

<h2 class="wp-block-heading">The ASIC remains closed, but the machine around it is open</h2>
<p class="wp-block-paragraph">Open-source Bitcoin miners still rely on proprietary ASIC silicon. BM1370 and related Bitmain chips are not open designs. What projects such as Nerdaxe and Bitaxe expose are the board layouts, controllers, firmware, cooling choices and software surrounding those chips.</p>

<p class="wp-block-paragraph">That difference gives builders room to repair boards, modify firmware, change cooling, inspect pool behavior and build new multi-chip configurations without waiting for a vertically integrated miner manufacturer. NerdOS also supports modern pool features including Stratum V2 on compatible builds, extending open development into the miner-to-pool communication layer.</p>

<p class="wp-block-paragraph">For Bitcoin mining decentralization, the important trend is not whether a desktop miner can economically outperform a warehouse full of industrial ASICs. It is that the engineering stack around Bitcoin mining hardware is becoming accessible enough for independent developers to inspect, modify and manufacture.</p>

<hr class="wp-block-separator has-alpha-channel-opacity" />
<h3 class="wp-block-heading">BitcoinVersus.Tech</h3>
<p class="wp-block-paragraph"><strong>Advertisement:</strong> Follow BitcoinVersus.Tech for independent coverage of Bitcoin, ASIC hardware, open-source mining, semiconductors, artificial intelligence, data centers and energy.</p>

<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Follow BitcoinVersus.Tech for original Bitcoin mining, open-source hardware and technology reporting.</em></figcaption></figure>

<p class="wp-block-paragraph"><strong>Disclaimer:</strong> BitcoinVersus.Tech provides news, analysis and educational information for general informational purposes. Nothing in this article is financial, investment, legal or professional advice. Readers should independently verify information and make their own decisions.</p>