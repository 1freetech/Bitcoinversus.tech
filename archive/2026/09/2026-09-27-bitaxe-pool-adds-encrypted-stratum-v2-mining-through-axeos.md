---
post_id: 19268
title: "Bitaxe Pool Adds Encrypted Stratum V2 Mining Through AxeOS"
published: "2026-09-27T18:57:57"
modified: "2026-09-28T19:48:28"
canonical_url: "https://bitcoinversus.tech/2026/09/27/bitaxe-pool-adds-encrypted-stratum-v2-mining-through-axeos/"
status: publish
categories: [57414501]
featured_media: 19267
---

<p class="wp-block-paragraph"><strong>Open-source Bitaxe miners can now connect directly to a Stratum V2 endpoint operated by Bitaxe Pool, giving AxeOS users an encrypted and authenticated path from a desktop Bitcoin ASIC to a solo-mining pool.</strong></p>

<p class="wp-block-paragraph">The pool added Stratum V2 service on September 8, and a September 13 technical guide documents the configuration for AxeOS 2.14.0 and newer. The change is important because the miner-to-pool connection is part of the mining stack that remains largely invisible after an ASIC begins hashing.</p>

<h2 class="wp-block-heading">AxeOS now speaks the newer mining protocol</h2>
<p class="wp-block-paragraph">Stratum V1 has been the dominant mining-pool protocol for years. Stratum V2 replaces its plaintext JSON transport with a binary protocol and supports encrypted connections. On a Bitaxe, the operator selects Stratum V2 inside AxeOS and supplies the pool host, port, channel type and authority public key.</p>

<p class="wp-block-paragraph">The authority key matters because it lets the miner authenticate the pool during the encrypted handshake rather than simply connecting to whatever server answers at the configured address. Bitaxe Pool says its V2 endpoint uses port 3336 for Bitaxe-class miners.</p>

<p class="wp-block-paragraph">For readers new to the hardware, this Solo Satoshi walkthrough shows a real Bitaxe Touch being configured, including Wi-Fi, pool information and the AxeOS dashboard. The video is embedded here so the miner and its software interface can be viewed directly inside the article.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/WDPz2hwnVjA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Solo Satoshi demonstrates a physical Bitaxe Touch and the AxeOS setup workflow used to connect an open-source miner to a pool.</em></figcaption></figure>


<h2 class="wp-block-heading">Open-source mining is becoming a full stack</h2>
<p class="wp-block-paragraph">Bitaxe is unusual because the hardware design and firmware are both public. The project publishes PCB and design files for multiple miner generations, while ESP-Miner provides the ESP32-based firmware and AxeOS browser interface. That makes the pool protocol another inspectable layer rather than a hidden appliance feature.</p>

<p class="wp-block-paragraph">BitcoinVersus.Tech recently covered <a href="https://bitcoinversus.tech/2026/09/23/bitaxe-esp-miner-2-15-3-firmware-warnings/">AxeOS improving device-specific frequency warnings</a>, while our mining-hardware coverage has also examined <a href="https://bitcoinversus.tech/2026/09/27/auradine-ah3880-600-ths-air-cooled-9-8-j-th/">a 600 TH/s industrial air-cooled miner</a> and <a href="https://bitcoinversus.tech/2026/09/27/bitdeer-mines-288-1-btc-and-sells-288-4-btc/">Bitdeer&#8217;s latest production figures</a>. Bitaxe sits at the opposite end of the scale: low-power hardware intended to let individuals operate and modify a Bitcoin ASIC themselves.</p>

<h2 class="wp-block-heading">Encryption does not change mining odds</h2>
<p class="wp-block-paragraph">Stratum V2 does not make a Bitaxe hash faster or improve the probability attached to a given amount of hashrate. Its value is in the communication layer. The protocol can encrypt miner-to-pool traffic and authenticate the pool, reducing the exposure inherent in a plaintext V1 connection.</p>

<p class="wp-block-paragraph">The <a href="https://github.com/bitaxeorg/ESP-Miner">open-source firmware project</a> added Stratum V2 support in ESP-Miner 2.14.0 in June. The newer September pool endpoint means Bitaxe operators now have another live destination where those AxeOS controls can be used directly.</p>

<p class="wp-block-paragraph">That combination is the larger story: open PCB designs, open firmware, a local web interface and a modern mining protocol are increasingly available in one small home-mining stack.</p>

<hr class="wp-block-separator has-alpha-channel-opacity" />
<h3 class="wp-block-heading">BitcoinVersus.Tech</h3>
<p class="wp-block-paragraph"><strong>Advertisement:</strong> Follow BitcoinVersus.Tech for independent coverage of Bitcoin, ASIC hardware, open-source mining, semiconductors, artificial intelligence, data centers and energy.</p>

<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>

<p class="wp-block-paragraph"><strong>Disclaimer:</strong> BitcoinVersus.Tech provides news, analysis and educational information for general informational purposes. Nothing in this article is financial, investment, legal or professional advice. Readers should independently verify information and make their own decisions.</p>