---
title: "Stratum V1 vs. Stratum V2"
date: 2026-10-11
published: "2026-10-11T15:39:04"
modified: "2026-10-11T15:39:04"
wordpress_post_id: 23642
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/stratum-v1-vs-stratum-v2/"
featured_media_id: 23637
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Stratum V1 and Stratum V2 solve the same basic problem: they carry mining work between Bitcoin miners and pools. But they were designed for very different eras. V1 is simple, widespread, and deeply compatible with existing ASIC fleets. V2 adds a binary protocol, authenticated encryption, lower communication overhead, and—when Job Declaration is used—the ability for miners to construct their own block templates instead of accepting every template from the pool.</strong></p>



<p class="wp-block-paragraph">The important comparison is not “old bad, new good.” V1 remains practical because almost every mining stack understands it. V2 offers stronger architecture and more miner autonomy, but the benefits depend on which V2 features a pool, proxy, firmware image, and mining operation actually deploy.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/sp6QEFzkAyI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Braiins explains the original goals behind Stratum V2, including more efficient data transfer, stronger security, and miner-selected transaction sets.</em></figcaption></figure>



<h2 class="wp-block-heading">What Stratum V1 does</h2>



<p class="wp-block-paragraph">Stratum V1 became the standard way ASIC miners receive jobs from pools and submit shares back. The protocol uses JSON-based messages over persistent network connections. A pool sends work, a miner hashes against that work, and the miner submits proofs showing how much valid work it performed.</p>



<p class="wp-block-paragraph">That simplicity helped V1 spread across nearly every major ASIC vendor, mining pool, proxy, and firmware stack. It is one reason a miner can often be moved from one pool to another by changing little more than a hostname, port, worker name, and password.</p>



<p class="wp-block-paragraph">The network side of that setup connects directly with our older guide to <a href="https://bitcoinversus.tech/2025/03/08/understanding-network-ports-and-their-importance-in-the-it-industry/">network ports and why they matter in IT</a>. Stratum endpoints are ultimately network services, and the miner still needs a reachable host, port, and reliable transport path regardless of which Stratum generation is used.</p>



<h2 class="wp-block-heading">Where V1 shows its age</h2>



<p class="wp-block-paragraph">V1 was not designed as a formally specified, modern industrial mining standard. Its JSON messages are relatively verbose, and the base protocol does not provide native authenticated encryption between miner and pool.</p>



<p class="wp-block-paragraph">That creates two broad weaknesses. First, the communication layer can be less efficient than a compact binary format. Second, plaintext or unauthenticated mining traffic can expose information or create opportunities for interception and manipulation if additional protections are not used.</p>



<p class="wp-block-paragraph">The <a href="https://stratumprotocol.org/">Stratum V2 project</a> describes V2 as a redesign aimed at efficiency, privacy, security, interoperability, and miner autonomy while preserving a path for existing V1 hardware through translation proxies.</p>



<h2 class="wp-block-heading">V2 replaces JSON with a binary protocol</h2>



<p class="wp-block-paragraph">Stratum V2 uses compact binary messages with defined framing instead of the text-heavy JSON approach associated with V1. That reduces the number of bytes required to communicate jobs and shares and can lower processing overhead in high-scale mining environments.</p>



<p class="wp-block-paragraph">The practical value grows with scale. A home miner may never notice the bandwidth difference. A pool or mining farm handling huge numbers of workers and share submissions has more reason to care about protocol overhead, latency, and how efficiently connections are aggregated.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="810" data-attachment-id="23639" data-permalink="https://bitcoinversus.tech/stratum-v2-ui-dark/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?fit=1265%2C1001&amp;ssl=1" data-orig-size="1265,1001" data-comments-opened="1" data-image-title="Stratum V2 UI" data-image-description="&lt;p&gt;Official Stratum V2 dashboard image from stratumprotocol.org.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;The Stratum V2 UI can accept legacy V1 firmware through a translation proxy while exposing native V2 endpoints. Source: Stratum V2.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?fit=1024%2C810&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=1024%2C810&#038;ssl=1" alt="Stratum V2 dashboard showing worker hashrate, channel information, and separate Stratum V1 and Stratum V2 connection endpoints." class="wp-image-23639" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?w=1265&amp;ssl=1 1265w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=125%2C99&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=300%2C237&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=768%2C608&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=1024%2C810&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/stratum-v2-ui-dark.png?resize=1200%2C950&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>The Stratum V2 UI can accept legacy V1 firmware through a translation proxy while exposing native V2 endpoints. Source: Stratum V2.</em></figcaption></figure>



<h2 class="wp-block-heading">V2 adds authenticated encryption</h2>



<p class="wp-block-paragraph">One of V2’s clearest technical upgrades is transport security. The protocol supports authenticated encrypted communication so mining messages are protected against passive inspection and unauthorized modification while traveling between endpoints.</p>



<p class="wp-block-paragraph">The <a href="https://stratumprotocol.org/specification/04-protocol-security/">official V2 security specification</a> uses authenticated encryption and a Noise-based handshake design. Remote upstream connections are expected to establish secure session state before normal V2 messaging begins.</p>



<p class="wp-block-paragraph">This does not make a mining operation invulnerable. A compromised control board, malicious firmware image, stolen pool credentials, insecure management network, or weak operational practices can still create risk. V2 improves one specific layer: the miner-to-upstream protocol itself.</p>



<h2 class="wp-block-heading">Job Declaration is the bigger decentralization change</h2>



<p class="wp-block-paragraph">Stratum V2 is often described as letting miners choose transactions, but that needs one important qualifier: <strong>native V2 mining alone does not automatically mean the miner constructs the block template.</strong> Miner-selected templates come from the optional Job Declaration and Template Distribution pieces of the V2 stack.</p>



<p class="wp-block-paragraph">With conventional V1 pool mining, the pool normally constructs the candidate block and distributes work derived from it. With V2 plus Job Declaration, a miner can build a candidate template from its own node and declare that work to a compatible pool while the pool continues handling share accounting and payouts.</p>



<p class="wp-block-paragraph">That distinction connects directly to BitcoinVersus coverage going back to <a href="https://bitcoinversus.tech/2024/01/01/ocean-unveiled-jack-dorseys-new-wave-in-bitcoin-mining/">OCEAN’s 2024 launch and its push for more miner control</a>. The same broader question—how much authority should sit with the pool versus the individual miner—predates today’s wider V2 rollout.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Congratulations <a href="https://x.com/DMND_Sv2?ref_src=twsrc%5Etfw">@DMND_Sv2</a> for mining the first SV2 block 955318 constructed by a miner <a href="https://x.com/GoMining?ref_src=twsrc%5Etfw">@GoMining</a> 🎉<br><br>Using JD (Job Declaration) Protocol. <a href="https://t.co/Y7iSDJ7uFW">pic.twitter.com/Y7iSDJ7uFW</a></p>&mdash; Stratum V2 (@StratumV2) <a href="https://x.com/StratumV2/status/2070131857459429484?ref_src=twsrc%5Etfw">June 25, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>The Stratum V2 project announced the first known mainnet block mined through V2 Job Declaration in June 2026, showing that miner-selected templates had moved from specification into live block production.</em></figcaption></figure>



<h2 class="wp-block-heading">V1 still wins on installed compatibility</h2>



<p class="wp-block-paragraph">V1’s biggest advantage is inertia—and in infrastructure, inertia can be useful. Huge fleets of ASICs, firmware builds, monitoring systems, pool servers, and proxies already understand it. An operator can deploy hardware without redesigning the surrounding mining stack.</p>



<p class="wp-block-paragraph">V2 adoption is improving, but support still varies across firmware, pools, proxies, and hardware. Translation proxies are therefore important because they let V1-speaking miners connect into V2 infrastructure without replacing every control board or immediately reflashing an entire fleet.</p>



<h2 class="wp-block-heading">V2 does not automatically decentralize a pool</h2>



<p class="wp-block-paragraph">A pool can support the V2 Mining Protocol while still constructing every block template itself. In that configuration, the operator gets V2’s more efficient and secure transport without necessarily giving transaction-selection authority to miners.</p>



<p class="wp-block-paragraph">This is why protocol labels should be read carefully. “Supports Stratum V2” can mean native V2 transport, translation support, Job Declaration, custom templates, or some combination of those features. The deployment details determine how much changes operationally.</p>



<p class="wp-block-paragraph">The concentration debate also has a historical dimension. In 2025, BitcoinVersus covered <a href="https://bitcoinversus.tech/2025/01/16/ocean-mining-pool-reaches-56-of-unique-bitcoin-miners/">OCEAN’s claim that it represented 56% of unique miners receiving newly generated Bitcoin rewards</a>. Unique miner count, pool hashrate share, payout infrastructure, and block-template control measure different forms of concentration and should not be treated as the same statistic.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="zxx" dir="ltr"><a href="https://t.co/W6sFMBGyxj">https://t.co/W6sFMBGyxj</a></p>&mdash; Stratum V2 (@StratumV2) <a href="https://x.com/StratumV2/status/2052393790162251867?ref_src=twsrc%5Etfw">May 7, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>In 2026, Stratum V2 said ANTPOOL, Block, F2Pool, Foundry, MARA, SpiderPool, and DMND had joined its working group alongside existing contributors, signaling broader industry participation in the standard.</em></figcaption></figure>



<h2 class="wp-block-heading">The first V2 Job Declaration block made the difference tangible</h2>



<p class="wp-block-paragraph">For years, Job Declaration was mostly discussed as protocol architecture. In June 2026, a mainnet block was mined through a V2 Job Declaration workflow, making the concept easier to evaluate as production mining rather than only a specification.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_IO247R8BSU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Stephan Livera and DMND’s Alejandro De La Torre discuss the first known mainnet block mined through Stratum V2 Job Declaration and what miner-selected templates change operationally.</em></figcaption></figure>



<h2 class="wp-block-heading">Stratum V1 vs. Stratum V2</h2>



<figure class="wp-block-table"><table><thead><tr><th>Feature</th><th>Stratum V1</th><th>Stratum V2</th></tr></thead><tbody><tr><td>Message format</td><td>JSON / text-oriented</td><td>Binary framing</td></tr><tr><td>Native authenticated encryption</td><td>No</td><td>Yes</td></tr><tr><td>Bandwidth / protocol overhead</td><td>Higher</td><td>Lower</td></tr><tr><td>Existing ASIC compatibility</td><td>Very broad</td><td>Growing; translation proxies can bridge V1 devices</td></tr><tr><td>Miner-selected block templates</td><td>Not part of normal V1 pool architecture</td><td>Supported when Job Declaration is deployed</td></tr><tr><td>Pool-selected templates</td><td>Typical</td><td>Still possible</td></tr><tr><td>Deployment complexity</td><td>Lower because infrastructure is mature</td><td>Potentially higher, especially with Job Declaration and local nodes</td></tr><tr><td>Main advantage</td><td>Compatibility and simplicity</td><td>Efficiency, security, privacy, and optional miner autonomy</td></tr><tr><td>Main tradeoff</td><td>Older architecture with less native security and miner control</td><td>Uneven feature support across the mining ecosystem</td></tr></tbody></table></figure>



<h2 class="wp-block-heading">Which one should a miner use?</h2>



<p class="wp-block-paragraph">For a miner whose ASIC firmware and preferred pool only support V1, V1 remains functional and familiar. For an operator with compatible infrastructure, V2 can improve the communication layer without necessarily changing the economic relationship with the pool.</p>



<p class="wp-block-paragraph">If the goal is miner-selected templates and greater independence from pool transaction policy, V2 needs to be evaluated specifically for Job Declaration support rather than simply checking whether the pool advertises “SV2.”</p>



<h2 class="wp-block-heading">Bottom line</h2>



<p class="wp-block-paragraph"><strong>Stratum V1 is the mature compatibility layer that helped modern pooled Bitcoin mining scale. Stratum V2 is the redesigned protocol stack: binary, authenticated, more efficient, and capable of shifting block-template construction back toward miners when its Job Declaration features are actually used.</strong></p>



<p class="wp-block-paragraph">V2’s strongest argument is not that V1 suddenly stops working. It is that Bitcoin mining has grown far beyond the environment V1 was originally built for, and a larger industrial network benefits from a protocol designed around modern scale, security, privacy, and miner choice.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> Stratum V2 is modular. Features such as Job Declaration are not automatically active in every V2 deployment. Operators should verify what their specific pool, firmware, proxy, and node configuration supports before assuming a feature is available.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for Bitcoin mining, ASIC hardware, firmware, networking, energy, data-center, and open-source infrastructure coverage.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology reporting:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology news and education for informational purposes only.</em></p>
