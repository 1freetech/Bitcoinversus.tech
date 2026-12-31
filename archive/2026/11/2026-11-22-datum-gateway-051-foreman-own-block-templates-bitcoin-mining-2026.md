---
title: "DATUM Lets Bitcoin Miners Choose Their Own Blocks and Keep Pool Rewards"
date: 2026-11-22
published: "2026-11-22T08:34:46"
modified: "2026-12-17T09:04:22"
wordpress_post_id: 34621
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/datum-gateway-051-foreman-own-block-templates-bitcoin-mining-2026/"
featured_media_id: 34618
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A Bitcoin miner can build the block it wants to mine while sharing rewards with a pool. OCEAN&#8217;s open-source <strong>DATUM Gateway</strong> makes the arrangement possible, and two recent developments address practical deployment: <strong>v0.5.1beta</strong>, released in October 2026, removes an unnecessary multiplier restricting client capacity on larger setups; a <a href="https://support.foreman.mn/hc/en-us/articles/58873318694683-Quick-Guide-OCEAN-s-DATUM-Gateway">Foreman installation guide updated November 19</a> documents a way to set up Bitcoin Core and the gateway from its Pickaxe management interface. Neither change increases an ASIC&#8217;s raw hashrate.</p>



<p class="wp-block-paragraph">The operational appeal is control of transaction selection. A conventional Stratum V1 pool generally hands miners work built from the pool&#8217;s own block template. With DATUM, a local Bitcoin node selects transactions and constructs a candidate block. The gateway converts that template into jobs ordinary mining hardware can process, while OCEAN performs share accounting and pooled payouts. The arrangement differs from solo mining, where finding a full valid block is generally necessary before earning a reward.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=JFApjUDW5Nk">OCEAN’s January 2025 node-setup livestream</a> explains the DATUM architecture and its relationship to a Bitcoin node.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/JFApjUDW5Nk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: OCEAN&#8217;s January 2025 node-setup livestream with Bitcoin Mechanic, Luke Dashjr and Jason Hughes explains the architecture. It predates the October 2026 gateway update.</em></p>



<h2 class="wp-block-heading">What changed in the gateway</h2>



<p class="wp-block-paragraph">The <a href="https://github.com/OCEAN-xyz/datum_gateway/releases/tag/v0.5.1beta">0.5.1beta release notes</a> identify a narrow fix: removing a client-count multiplier that unnecessarily limited how many miners a large installation could accommodate. The release does not establish a verified new device limit or a universal throughput percentage. Operators must still account for CPU, memory, local network reliability and how promptly the node updates mining jobs when a new Bitcoin block arrives.</p>



<p class="wp-block-paragraph">OCEAN&#8217;s <a href="https://github.com/OCEAN-xyz/datum_gateway">project documentation</a> describes DATUM as public-beta software. Miners continue connecting to the local gateway through familiar Stratum V1 interfaces; the gateway and pool use their separate encrypted connection. The protocol is not interchangeable with every mining pool and should not be confused with the <a href="https://bitcoinversus.tech/2026/11/15/mara-first-bitcoin-block-stratum-v2-975369-november-2026/">Stratum V2 block mined by MARA</a>. Both approaches aim to reduce dependence on pool-selected transactions, but use different implementations.</p>



<h2 class="wp-block-heading">A fleet-management shortcut</h2>



<p class="wp-block-paragraph">Foreman&#8217;s November 19 guide says its Pickaxe host can install a pruned Bitcoin Core node alongside DATUM without a manual terminal workflow. It lists a 64-bit Intel or AMD Linux host, at least four CPU cores, 16 GB RAM, 50 GB total disk space and appropriate outbound connectivity. Initial validation still downloads roughly 800 GB of historical blockchain data before pruning older blocks, according to Foreman&#8217;s current estimates. A small final disk footprint does not eliminate the initial bandwidth cost.</p>



<p class="wp-block-paragraph">The same guide reports a <strong>1% OCEAN pool fee for DATUM miners versus its standard 2%</strong>. Foreman also quotes estimated upstream bandwidth savings and reduced stale work, but the figures are vendor estimates rather than guaranteed mining profits. Actual results depend on block propagation, network topology, pool availability and the rig&#8217;s accepted shares.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=IxJoO4fuCw4">The Ubuntu DATUM Gateway configuration walkthrough</a> illustrates the underlying installation workflow.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/IxJoO4fuCw4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: a 2026 Ubuntu walkthrough for configuring a Bitcoin node and DATUM Gateway. The installation example is independent background material, not a test of Foreman&#8217;s November setup flow.</em></p>



<h2 class="wp-block-heading">Where the risks remain</h2>



<p class="wp-block-paragraph">Foreman recommends moving one test miner first, checking accepted shares at the pool, and retaining a direct-pool failover. A local node must fully sync before it can build valid jobs. Operators should review transaction policies, local credentials, firewall rules, backup power and software upgrade plans; a failed gateway can interrupt hashing or cause stale work even while every ASIC remains powered.</p>



<p class="wp-block-paragraph">DATUM&#8217;s model fits the wider discussion in our <a href="https://bitcoinversus.tech/2026/10/11/centralized-vs-decentralized-vs-solo-bitcoin-mining-pools/">comparison of solo and pooled mining</a>, <a href="https://bitcoinversus.tech/2026/11/08/stratum-v2-sri-1130-mining-jobs-codec-buffer-hardening-november-2026/">Stratum V2 reference implementation coverage</a> and <a href="https://bitcoinversus.tech/2026/09/30/btrust-stratum-v2-braidpool-bitcoin-core-mining-grants/">mining decentralization grants</a>. Local template construction does not remove every dependency on the pool, but it places an important decision about Bitcoin transactions back with the individual miner.</p>



<p class="wp-block-paragraph">The verifiable milestone is improved deployment tooling and a specific large-client bug fix, not evidence of higher SHA-256 efficiency. An engineer evaluating DATUM should examine the <a href="https://github.com/OCEAN-xyz/datum_gateway/releases/tag/v0.5.1beta">upstream release</a>, test a fully synced node and confirm actual site-level share performance before changing a production fleet.</p>
