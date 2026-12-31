---
title: "Braiins OS 26.11 Keeps Bitcoin ASICs Tuning as Temperatures Change"
date: 2026-11-25
published: "2026-11-25T20:28:14"
modified: "2026-12-25T16:15:17"
wordpress_post_id: 35510
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/braiins-os-2611-continuous-tuning-antminer-hydro-november-2026/"
featured_media_id: 35509
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A Bitcoin miner tuned during a cool morning may behave differently when its coolant warms later in the day. Braiins OS 26.11, announced November 25, 2026, makes continuous chip-level optimization a standard performance option. The firmware also adds support for two hydro-cooled Antminers, individual chip throttling on selected models and encrypted Stratum V1 connections. The release targets operating stability rather than announcing a new ASIC efficiency record.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=w7YrGNqWM9o">Braiins’ April 2026 continuous-tuning presentation</a> describes the earlier beta implementation.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/w7YrGNqWM9o?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Braiins&#8217; official April 2026 release video describes the earlier beta generation of continuous tuning.</figcaption></figure>



<h2 class="wp-block-heading">From fixed profiles to adaptive firmware</h2>



<p class="wp-block-paragraph">The <a href="https://academy.braiins.com/braiins-os/continuous-tuning">Continuous Tuner documentation</a> contrasts conventional autotuning, which establishes chip frequencies and voltages during an initial optimization period, with an ongoing adjustment process. As silicon warms, its electrical behavior changes. Settings chosen under one thermal condition may no longer offer the same balance of power, accepted hashes and stability at another.</p>



<p class="wp-block-paragraph">The adaptive mode estimates available thermal capacity and revisits operating parameters approximately every five minutes. Under version 26.11, the continuous tuner replaces conventional Dynamic Performance Scaling (DPS) rather than operating alongside its discrete power steps. Temperature safeguards override the requested performance target.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="2774" height="1578" data-attachment-id="28021" data-permalink="https://bitcoinversus.tech/braiins-os-academy-dynamic-performance-scaling-dashboard/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?fit=2774%2C1578&amp;ssl=1" data-orig-size="2774,1578" data-comments-opened="1" data-image-title="Braiins OS Dynamic Performance Scaling — Official Academy Screenshot" data-image-description="" data-image-caption="&lt;p&gt;Braiins Academy&amp;#8217;s example Dynamic Performance Scaling and fan telemetry dashboard; illustrative and not a 26.10 benchmark. © Braiins.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?fit=1024%2C583&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=2774%2C1578&#038;ssl=1" alt="Braiins Academy dashboard displaying historical power scaling and fan telemetry" class="wp-image-28021" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?w=2774&amp;ssl=1 2774w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=125%2C71&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=300%2C171&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=768%2C437&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=1024%2C583&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=1536%2C874&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=2048%2C1165&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=1200%2C683&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/braiins-os-academy-dynamic-performance-scaling-dashboard.png?resize=1320%2C751&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Braiins Academy screenshot showing earlier DPS telemetry. Not a measurement of 26.11 continuous tuning.</figcaption></figure>



<h2 class="wp-block-heading">Protect the chip without losing the board</h2>



<p class="wp-block-paragraph">According to the <a href="https://academy.braiins.com/braiins-os/whats-new">November 25 changelog</a>, the Antminer S23 Hyd. and S21j XP Hyd. operate exclusively with continuous tuning under Braiins OS. New hydro installations default to the mode. An optional chip-specific thermal response on selected devices lowers the clock of an overheating chip instead of immediately stopping its entire hashboard. Hydro models also gain protection against starting or resuming with inlet water above 55°C or missing inlet temperature readings. Operators must still follow equipment specifications and facility cooling procedures.</p>



<p class="wp-block-paragraph">See our earlier lesson on <a href="https://bitcoinversus.tech/2026/11/01/oshre-004-hashboard-temperature-sensors-thermal-protection-lm75a-i2c/">hashboard thermal sensors</a> and reporting on <a href="https://bitcoinversus.tech/2026/11/24/luxos-nopic-s21-bitcoin-miner-recovery-cooldown-500-900-watts-2026/">LuxOS recovery power</a> for related approaches to reliability.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Usually, dust + heat = drama for your ASICs.<br><br>But with Braiins OS, you can mine almost anywhere.<br><br>Dynamic Performance Scaling automatically adjusts power when temps spike. Protecting hardware, maximizing uptime, and keeping profits steady. <a href="https://t.co/gwUifMLZfB">pic.twitter.com/gwUifMLZfB</a></p>&mdash; Braiins (@Braiins) <a href="https://x.com/Braiins/status/2011459707555438687?ref_src=twsrc%5Etfw">January 14, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Braiins&#8217; January 14, 2026 explanation of earlier thermal scaling, also reproduced in its published GDA case study. <a href="https://twitter.com/Braiins/status/2011459707555438687">Original social post.</a></figcaption></figure>



<h2 class="wp-block-heading">Efficiency requires an energy measurement</h2>



<p class="wp-block-paragraph">Consider a hypothetical ASIC delivering 200 TH/s at 3,000 watts: dividing watts by terahashes per second gives 15 J/TH. If a second operating point delivers 190 TH/s at 2,660 watts, efficiency becomes 14 J/TH. Energy per hash improves by about 6.7%, while hashrate falls 5%. Neither operating point represents measured Braiins OS 26.11 performance. Fleet operators should compare cumulative energy and accepted pool work over comparable periods, including downtime, rather than selecting the highest dashboard hashrate.</p>


<p class="wp-block-paragraph">The <a href="https://www.youtube.com/watch?v=aXHP97OT13k">Braiins OS 26.10 release video</a> explains the preceding firmware generation.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/aXHP97OT13k?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Braiins&#8217; official 26.10 video explains the preceding firmware generation. The 26.11 changelog links to a video labeled 26.10, so the footage is treated as historical.</figcaption></figure>



<h2 class="wp-block-heading">Secure pool connections and fleet controls</h2>



<p class="wp-block-paragraph">Version 26.11 adds TLS encryption for supported Stratum V1 pool connections, reducing exposure of mining traffic to passive observers when certificate validation is correctly implemented. It does not turn Stratum V1 into Stratum V2. The public API now supports tuner selection; the <a href="https://academy.braiins.com/braiins-toolbox/cmd-tuner">Toolbox documentation</a> warns that switching tuner type restarts the firmware. Related coverage: <a href="https://bitcoinversus.tech/2026/11/15/mara-first-bitcoin-block-stratum-v2-975369-november-2026/">MARA&#8217;s Stratum V2 milestone</a> and <a href="https://bitcoinversus.tech/2026/11/01/braiins-os-2610-bitcoin-mining-firmware-restarts-fan-psu-fixes-2026/">Braiins OS 26.10 restart improvements</a>.</p>



<p class="wp-block-paragraph">A staged deployment with measured wall power, pool-accepted hashrate, temperature history and error rates can reveal whether the new mode helps a particular fleet. Firmware can change how existing silicon operates; it cannot guarantee identical gains across machines or substitute for proper cooling and electrical infrastructure.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
