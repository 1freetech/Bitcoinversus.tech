---
post_id: 17795
title: "Bitcoin ASIC Architecture: Bitmain, Canaan, MicroBT &amp; Bitdeer"
published: "2026-08-24T20:20:15"
modified: "2026-12-09T20:33:59"
canonical_url: "https://bitcoinversus.tech/2026/08/24/bitcoin-asic-architecture-bitmain-canaan-microbt-bitdeer/"
status: publish
categories: [57414501,5812,2509703,6,27318186]
featured_media: 17801
---


<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2025/11/30/the-bitcoin-mining-air-coolant-energy-operation-equation/">Bitcoin mining</a> has evolved from general-purpose CPUs and GPUs into one of the most specialized forms of computing in the world. </p>



<p class="wp-block-paragraph">At the center of every modern miner is an <strong>application-specific integrated circuit (ASIC)</strong> engineered almost exclusively to execute Bitcoin’s SHA-256 proof-of-work calculations at enormous scale. </p>



<p class="wp-block-paragraph">Companies such as <strong><a href="https://bitcoinversus.tech/2024/10/19/report-bitmain-leads-bitcoin-mining-asic-market/">Bitmain</a>, <a href="https://bitcoinversus.tech/2025/04/06/canaan-unveils-avalon-q-bitcoin-miner-for-home-use/">Canaan</a>, <a href="https://bitcoinversus.tech/2025/06/19/triple-threat-bitmain-canaan-and-microbt-shift-manufacturing-to-u-s-to-avoid-tariffs/">MicroBT</a>, and <a href="https://bitcoinversus.tech/2025/06/16/bitdeer-technologies-expands-mining-operations-in-ethiopia/">Bitdeer</a></strong> now compete at the semiconductor level, where improvements in process nodes, voltage management, thermal design, hashing density, and joules per terahash directly determine the computational productivity of an entire mining system. </p>



<p class="wp-block-paragraph">Understanding these chips therefore provides a foundation for understanding how Bitcoin mining hardware continues to become faster, denser, and more energy efficient.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<h3 class="wp-block-heading">Bitmain — BM13xx ASIC Architecture</h3>



<p class="wp-block-paragraph">Bitmain’s modern Bitcoin mining architecture is built around its proprietary <strong>BM13xx family of SHA-256 ASICs</strong>, with successive generations such as the BM1366, BM1368, BM1370 and related derivatives powering the Antminer S19 and S21 generations. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/N3jM-yVWC5U?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">At the silicon level, these chips are not general-purpose processors: most of the die is dedicated to highly parallel <strong>SHA-256 hashing pipelines</strong> designed to repeatedly perform Bitcoin’s double-SHA-256 proof-of-work calculation with extremely little overhead. </p>



<p class="wp-block-paragraph">Dozens or hundreds of ASICs are distributed across the miner’s hashboards, receiving work from the control board and processing enormous nonce ranges in parallel. Bitmain’s architectural progression has focused on shrinking switching losses, improving voltage/frequency behavior, increasing hashing density and extracting more hashes from each joule. </p>



<p class="wp-block-paragraph">That progression is visible at the system level: the original S21 delivers about <strong>200 TH/s at 17.5 J/TH</strong>, while the S21 XP reaches approximately <strong>270 TH/s at 13.5 J/TH</strong>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/9UKbuvNINiI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h3 class="wp-block-heading">Canaan — Avalon ASIC Architecture</h3>



<p class="wp-block-paragraph">Canaan, the company behind the <strong>AvalonMiner</strong> platform and one of the earliest commercial Bitcoin ASIC manufacturers, follows essentially the same fundamental computational model but with its own proprietary SHA-256 silicon, hashboard designs and firmware-level tuning. Avalon ASICs contain large arrays of specialized hashing logic rather than CPU-style execution cores; mining jobs are distributed from the miner controller through the hashboards and then divided among many physical ASIC chips operating simultaneously. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/WaDe7CM6RVA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">Canaan has historically emphasized relatively robust thermal and electrical operation, while newer Avalon generations have increasingly targeted Bitmain-class efficiency through improved silicon and operating-point optimization. Its current A16 generation illustrates that progression: the <strong>Avalon A16 produces roughly 282 TH/s at 13.8 J/TH</strong>, while the A16XP reaches approximately <strong>300 TH/s at 12.8 J/TH</strong>. Canaan does not publicly expose enough transistor-level detail to responsibly describe the exact internal hashing-core arrangement, so the safest architectural description is a highly parallel, fixed-function SHA-256 compute array optimized around voltage, frequency and thermal efficiency.</p>



<h3 class="wp-block-heading">MicroBT — WhatsMiner ASIC Architecture</h3>



<p class="wp-block-paragraph">MicroBT’s <strong>WhatsMiner</strong> architecture is the other major mature implementation of industrial Bitcoin SHA-256 computing. </p>



<p class="wp-block-paragraph">Like Bitmain, MicroBT uses proprietary ASIC silicon mounted across high-current hashboards, with a separate controller supplying block-header work, target information and nonce-search assignments to a large population of parallel hashing engines. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kx2XSKsoKK4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Each ASIC repeatedly executes the SHA-256 compression operations required for Bitcoin mining while the board-level architecture concentrates on delivering extremely stable low-voltage power to the chips and removing several kilowatts of resulting heat. </p>



<p class="wp-block-paragraph">MicroBT is particularly notable for treating the ASIC, power supply, firmware and cooling system as one tightly optimized compute platform; its air, hydro and immersion WhatsMiner families therefore represent variations of essentially the same specialized SHA-256 computational architecture operated at different electrical and thermal envelopes. </p>



<p class="wp-block-paragraph">MicroBT publishes miner-level performance much more readily than detailed die-level diagrams, so claims about its exact internal pipeline or core count should be treated cautiously unless supported by semiconductor analysis.</p>



<h3 class="wp-block-heading">Bitdeer — SEAL ASIC Architecture</h3>



<p class="wp-block-paragraph">Bitdeer is the newest major entrant of these four and arguably the most interesting architecturally because it has publicly discussed its silicon roadmap in unusual detail. Its first proprietary chip, <strong>SEAL01</strong>, was manufactured on a <strong>4 nm process</strong> and demonstrated approximately <strong>18.1 J/TH at the chip level</strong> before being integrated into the SEALMINER A1. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/wJFR1fjnlTg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">The subsequent SEAL02 substantially lowered that figure, with early silicon demonstrating approximately <strong>13.5 J/TH under low-voltage operation</strong> and powering the SEALMINER A2 generation. Bitdeer’s longer-term architecture is especially important: the company has described SEAL04 as a <strong>full redesign using new digital circuit architectures</strong>, rather than simply another process shrink, targeting roughly <strong>5 J/TH at the chip level</strong>. </p>



<p class="wp-block-paragraph">That means Bitdeer is explicitly attacking Bitcoin mining efficiency through both semiconductor fabrication and changes to the underlying digital implementation of the SHA-256 compute engine. </p>



<p class="wp-block-paragraph">If successful, this represents the same broader architectural trend visible across Bitcoin ASIC development: increasingly dense parallel hashing engines, reduced switching energy, lower operating voltage and increasingly sophisticated chip-level power optimization.</p>



<h3 class="wp-block-heading">AxeOS, Bitaxe and Proto: Open-Source Bitcoin Mining Hardware</h3>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/yJbalP0R3zE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><strong><a href="https://bitcoinversus.tech/2025/03/31/axeos-2-6-1-brings-new-features-and-controls-to-bitcoin-mining-machine/">AxeOS</a> represents the software side of the Bitaxe open-source mining ecosystem</strong>, but it is important to distinguish open-source system design from open-source ASIC silicon. Bitaxe essentially takes proprietary <strong>Bitmain <a href="https://bitcoinversus.tech/2025/03/16/bitaxe-gamma-601-device-overheat-mode-standard-procedure-for-resolving-bitaxe-miner-overheat-alerts/">BM-series ASIC chips</a></strong>—including the BM1397, BM1366, BM1368 and BM1370 originally developed for Antminer platforms—and builds an independently designed, fully documented miner around them. Its ESP32-based <strong>ESP-Miner firmware includes the AxeOS dashboard</strong>, while the PCB schematics, manufacturing files and supporting hardware are publicly available. </p>



<p class="wp-block-paragraph">In that sense, Bitaxe can be viewed as an open-source branch of the Bitmain hardware ecosystem: the underlying SHA-256 chip remains Bitmain intellectual property, but developers have reverse-engineered enough of its interfaces to place individual Bitmain ASICs into completely new open hardware. </p>



<p class="wp-block-paragraph">The other major movement toward a more open Bitcoin-mining silicon ecosystem is <strong>Block’s Proto</strong>, which has developed its own 3 nm mining ASIC and explicitly plans to sell chips independently to third-party hardware builders while making its mining technology open-source where possible. </p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2024/10/18/proto-releases-updates-from-bitcoin-mining-development-kit/">Proto</a> therefore goes a step beyond Bitaxe: rather than simply opening the board and firmware surrounding somebody else’s ASIC, Block is attempting to open access to the <strong>ASIC supply layer itself</strong>, alongside modular mining hardware, development kits and open-source fleet-management software.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a> <strong><em><sup>Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</sup></em></strong></p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
