---
post_id: 18684
title: "Gaming: AnyPS5 Tries to Run PS5 Games Natively on PC"
published: "2026-09-27T00:09:22"
modified: "2026-09-27T11:09:46"
canonical_url: "https://bitcoinversus.tech/2026/09/27/gaming-anyps5-ps5-games-native-pc/"
status: publish
categories: [1256]
featured_media: 18683
---

<p class="wp-block-paragraph">An open-source project called <strong>AnyPS5</strong> is taking an unusual route toward running PlayStation 5 software on PCs. Instead of building a conventional emulator, the project aims to convert PS5 executables into native Linux or Windows binaries and replace console system libraries with PC-compatible implementations.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ph8LyNIT9sg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">PlayStation lead system architect Mark Cerny&#8217;s official deep dive into the PS5 system architecture relevant to AnyPS5&#8217;s compatibility work.</figcaption></figure>


<h2 class="wp-block-heading">Why AnyPS5 is different</h2>
<p class="wp-block-paragraph">The approach is possible in part because the PlayStation 5 uses an AMD Zen 2-based x86-64 CPU architecture. According to the <a href="https://github.com/boykopovar/AnyPS5">AnyPS5 project repository</a>, its relinker converts executable code to the target operating system&#8217;s native format rather than running a separate emulation process. Graphics work includes translating shaders into SPIR-V for Vulkan.</p>

<p class="wp-block-paragraph">That makes the idea closer to a compatibility and binary-translation layer than traditional full-system console emulation. <a href="https://www.tomshardware.com/video-games/playstation/open-source-anyps5-dumps-emulation-to-run-playstation-5-console-games-natively-on-pc-amd-zen-2-architecture-enables-proton-like-binary-translation-for-windows-and-linux">Tom&#8217;s Hardware reported on the project September 26</a>, highlighting the potential performance advantage of avoiding CPU emulation.</p>

<h2 class="wp-block-heading">It is still experimental</h2>
<p class="wp-block-paragraph">The important limitation is that AnyPS5 is not a finished PS5-to-PC solution. The project&#8217;s own status page says execution can reach a main render loop, while shader recompilation and graphics-resource support remain incomplete. The developer says releases will begin only after the first full successful launch of at least one game. There is currently no official public release.</p>

<p class="wp-block-paragraph">That distinction matters because early compatibility projects can attract headlines long before they become practical for everyday players. For now, AnyPS5 is best viewed as an open-source engineering and game-preservation experiment with an ambitious architecture.</p>

<h2 class="wp-block-heading">Why it matters for gaming</h2>
<p class="wp-block-paragraph">If the technique matures, native relinking could offer another path for long-term software compatibility and preservation on commodity PC hardware. The project is written around C++20, Vulkan and SPIR-V, putting modern PC graphics tooling at the center of the effort.</p>

<p class="wp-block-paragraph">The repository states that the work is intended for interoperability, research, preservation and compatibility and does not distribute copyrighted PlayStation software, firmware, cryptographic keys or proprietary libraries.</p>

<p class="wp-block-paragraph"><strong>Sources:</strong> <a href="https://github.com/boykopovar/AnyPS5">AnyPS5 on GitHub</a> and <a href="https://www.tomshardware.com/video-games/playstation/open-source-anyps5-dumps-emulation-to-run-playstation-5-console-games-natively-on-pc-amd-zen-2-architecture-enables-proton-like-binary-translation-for-windows-and-linux">Tom&#8217;s Hardware</a>.</p>
<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>
<p class="wp-block-paragraph"><strong>Related BitcoinVersus.tech coverage:</strong> <a href="https://bitcoinversus.tech/2026/09/27/gaming-dolphin-netplay-android/">Dolphin Android NetPlay</a> · <a href="https://bitcoinversus.tech/2026/09/27/qualcomms-new-snapdragon-chips-bring-5-ghz-cpus-and-on-device-ai/">Qualcomm Snapdragon chips</a> · <a href="https://bitcoinversus.tech/2026/09/27/python-4-for-loops-range-iteration/">Python loops lesson</a> · <a href="https://bitcoinversus.tech/2026/09/26/local-ai-coming-to-smart-glasses/">Local AI smart glasses</a></p>
<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to help ensure the credibility of information on this platform is verifiably true. BitcoinVersus.tech is not a financial advisor. This article is independent reporting and educational content for informational purposes only.</p>