---
post_id: 19421
title: "Open-Source Audit Exposes 400 GH/s Bitfortun BS-1 Hashrate Offset"
published: "2026-09-29T16:30:44"
modified: "2026-09-29T16:30:44"
canonical_url: "https://bitcoinversus.tech/2026/09/29/open-source-audit-exposes-400-gh-s-bitfortun-bs-1-hashrate-offset/"
status: publish
categories: [2509703]
featured_media: 19420
---


<p class="wp-block-paragraph">A public-code review of the Bitfortun BS-1 has exposed an unusually concrete lesson in Bitcoin-mining telemetry: firmware published for the single-chip BM1373 home miner contained a fixed <strong>+400 GH/s adjustment</strong> in the path used to show hashrate on the device display. A September investigation by <a href="https://www.solosatoshi.com/open-source-bitcoin-mining-firmware/">an independent hardware publication</a> traced the addition in the published source and compared it with the upstream NerdQAxe+ code, where the offset was absent.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="576" data-attachment-id="19420" data-permalink="https://bitcoinversus.tech/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?fit=1672%2C941&amp;ssl=1" data-orig-size="1672,941" data-comments-opened="1" data-image-title="Bitfortun BS-1 Open-Source Firmware Audit" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Illustration: an open-source firmware audit exposes the gap between a miner’s local display and pool-side measured hashrate.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=1024%2C576&#038;ssl=1" alt="Editorial illustration of a home Bitcoin miner firmware audit comparing local displayed hashrate with pool-side measured hashrate" class="wp-image-19420" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?w=1672&amp;ssl=1 1672w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=1024%2C576&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=1536%2C864&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=1200%2C675&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/a_detailed_tech_editorial_scene_in_a_dimly_lit_ele.png?resize=1320%2C743&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Illustration: an open-source firmware audit exposes the gap between a miner’s local display and pool-side measured hashrate.</em></figcaption></figure>


<h2 class="wp-block-heading">The 400 GH/s Difference Was Visible in Code</h2>


<p class="wp-block-paragraph">The audit identified <code>+ 400.0f</code> in the display calculation. Solo Satoshi reported that the primary <code>hashRate</code> value returned through the miner’s system-information API was not padded by the same 400 GH/s, creating a way to compare the displayed figure with another local measurement. The publication calculated that a screen reading of 5.5 TH/s against an underlying 5.1 TH/s average would represent roughly a 7.8% difference.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/vWN-aPGQ64g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Rabid Mining independently compares the BS-1 dashboard with pool-side hashrate and tests the miner while disconnected from a valid pool.</em></figcaption></figure>



<p class="wp-block-paragraph">Independent testing made the discrepancy easier to understand. Rabid Mining, a verified YouTube channel with more than 100,000 subscribers, reported its BS-1 showing roughly 5.3–5.4 TH/s locally while its pool averaged around 4.9–5.0 TH/s. In a particularly useful diagnostic test, the channel deliberately entered an invalid pool address and reported that the device still displayed 400 GH/s even though Stratum was not connected. The test did not indicate fabricated shares or inflated pool payouts; it isolated the issue to local hashrate reporting.</p>


<h2 class="wp-block-heading">Bitfortun Responded and the Offset Was Removed</h2>


<p class="wp-block-paragraph">The story did not end with the code discovery. HarloLabs subsequently published Bitfortun’s response, reporting that the manufacturer described the adjustment as an attempt to bring the displayed number closer to observed pool-side performance. According to the response, the 400 GH/s addition was removed from newer firmware and upcoming units were being updated.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/H_nCpQgBxAE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>HarloLabs covers Bitfortun’s response and the removal of the +400 GH/s adjustment from updated firmware.</em></figcaption></figure>


<h2 class="wp-block-heading">Pool-Side Hashrate Remains the Reality Check</h2>


<p class="wp-block-paragraph">The episode illustrates why miners should distinguish between a device’s calculated or displayed hashrate and the work independently observed by a pool. Short pool windows are noisy because share discovery is probabilistic, but a sufficiently long comparison can expose persistent reporting differences. Operators troubleshooting larger machines face the same principle: start with the measurement source before replacing hardware.</p>



<p class="wp-block-paragraph">BitcoinVersus.tech has previously examined <a href="https://bitcoinversus.tech/2026/09/27/bitcoin-mining-hashboard-consolidation-compatibility/">why ASIC hashboards cannot always be swapped between miners</a>, while its recent <a href="https://bitcoinversus.tech/2026/09/29/nerdos-1-1-0-1-expands-the-open-source-bitcoin-mining-stack/">NerdOS coverage</a> followed the expansion of open-source mining software. The same verification mindset also matters when <a href="https://bitcoinversus.tech/2026/09/27/bitaxe-pool-adds-encrypted-stratum-v2-mining-through-axeos/">Bitaxe software adds Stratum V2 connectivity</a> and when technicians <a href="https://bitcoinversus.tech/2025/08/24/how-to-flash-nerdaxe-firmware-using-bitaxetool/">flash open-source miner firmware</a>.</p>


<h2 class="wp-block-heading">Open Source Turned the Bug Into an Auditable Event</h2>


<p class="wp-block-paragraph">The most important part of the BS-1 episode may be that outsiders could inspect the implementation at all. The source was available for comparison against the upstream project, independent reviewers could reproduce the relevant code path, hardware testers could compare it with pool observations, and the disputed behavior could then be removed. <a href="https://harlolabs.com/">Another open firmware project</a> now lists the BS-1 among its supported devices, giving owners an additional software path.</p>



<p class="wp-block-paragraph">For miners, the practical procedure is straightforward: record the miner’s local hashrate, compare the unadjusted API value where available, compare pool-side accepted work over a meaningful window, and check the exact firmware revision before drawing conclusions. A dashboard is an interface. Accepted shares are evidence of work.</p>


<hr class="wp-block-separator has-alpha-channel-opacity" />


<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.tech provides technology news and analysis for informational and educational purposes only. Mining performance varies with firmware, tuning, silicon quality, temperature, power delivery, pool conditions and measurement interval. Verify software compatibility and preserve a recovery path before changing miner firmware.</em></p>
