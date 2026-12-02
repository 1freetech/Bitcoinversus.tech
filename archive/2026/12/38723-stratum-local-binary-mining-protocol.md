# Stratum Local Proposes Compact Binary Mining Jobs Directly From Personal Bitcoin Core Nodes

WordPress ID: 38723
Status: publish
Published: 2026-12-01T19:25:02
Canonical: https://bitcoinversus.tech/2026/12/01/stratum-local-binary-mining-protocol-bitcoin-core-bitaxe-december-2026/
Featured media: 38726
Pro cycle beat #1 following verified previous sequence 1–16. December 1 original Delving Bitcoin post 3146 directly retrieved and reference repository corroborated. Proposed protocol and developer-reported tests distinguished from independent verification. Targeted duplicate searches found no dedicated matching story. All 100 SmartChart formats reviewed; no numeric table or comparative measured data. Original forum embed degraded to hyperlink; replaced with attributed short excerpt and exact source link, not native embed. Two contextual YouTube videos identified by metadata; published WordPress confirms iframes, source excerpt and four internal links. 479 words; prohibited-word check passed. Cover requested cinematic anime, metadata 1200 × 630. Approved watermark DNS download failure; not applied. Desktop/mobile screenshot captures ready but pixels and playback not inspected. Social discovery not exhaustive. Published with open QA.

<!-- wp:paragraph -->
<p>A developer using the handle mutatrum introduced Stratum Local on December 1 as a proposed binary mining protocol for hardware connected to a personal Bitcoin Core node. The <a href="https://delvingbitcoin.org/t/stratum-local-a-binary-local-mining-protocol-for-home-miners-and-lans/3146">original Delving Bitcoin announcement</a> describes compact mining jobs, configurable coinbase outputs and a modular companion server. Unlike an adopted consensus change, the draft proposal targets communications between mining equipment and existing node software. Our <a href="https://bitcoinversus.tech/2026/10/11/stratum-v1-vs-stratum-v2/">Stratum V1 and V2 comparison</a> explains the historical context for alternative mining protocols.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The developer introduced the design and requested technical feedback in the following forum publication:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Mutatrum, December 1, 2026: “Stratum Local is a draft BIP and reference implementation for mining directly against a personal Bitcoin Core node over a trusted LAN”. <a href="https://delvingbitcoin.org/t/stratum-local-a-binary-local-mining-protocol-for-home-miners-and-lans/3146">Read the full original announcement on Delving Bitcoin</a>. WordPress does not render a native preview for the forum post.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A local bridge between miners and Bitcoin Core</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The <a href="https://github.com/mutatrum/stratum-local">C++ reference implementation</a> connects a companion process to Bitcoin Core's multiprocess mining interface. The node supplies candidate block information; the companion server distributes work and returns potential solutions. The architecture avoids introducing a remote mining listener directly into the node process. A conventional mining controller need not download or parse every transaction in a candidate block.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proposal uses Cap’n Proto binary serialization. The author estimates typical jobs at 800–850 bytes under default settings, allowing constrained controllers to use modest static buffers. Those values describe the reported implementation, not independently benchmarked traffic or mining efficiency. A smaller message does not increase the ASIC's underlying SHA-256 throughput.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following earlier Presidio Bitcoin discussion explains the motivation for modernizing pooled mining communications:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=Iz90KaPIe3c","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=Iz90KaPIe3c
</div><figcaption class="wp-element-caption">Presidio Bitcoin, June 24, 2025; Stratum V2 context, not a demonstration of Stratum Local. <a href="https://www.youtube.com/watch?v=Iz90KaPIe3c">View original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Payout control and the security boundary</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The proposal allows the server to reserve all block rewards for a predefined destination or delegate limited payout choices to miners. A local node can also check candidate block structures before a successful proof of work is found. Our <a href="https://bitcoinversus.tech/2026/11/22/datum-gateway-051-foreman-own-block-templates-bitcoin-mining-2026/">DATUM coverage</a> explores a related but distinct approach to miner-controlled block construction.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Plaintext local connections assume a trusted private network. Connections crossing that boundary require authenticated encryption or an authenticated VPN. Our <a href="https://bitcoinversus.tech/2026/11/26/bitcoin-mining-hashrate-hijacking-braiins-stratum-v1-november-2026/">mining connection security report</a> illustrates the risks of unauthenticated remote work distribution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following interview with Braiins co-founders supplies historical context on the decentralization of mining infrastructure:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=nrWUPNREL8k","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=nrWUPNREL8k
</div><figcaption class="wp-element-caption">The Peter McCormack Show, April 5, 2023; historical interview about pooled mining. <a href="https://www.youtube.com/watch?v=nrWUPNREL8k">View original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What remains to be demonstrated</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The developer reports tests on Bitaxe and ASIC hardware; the Canaan Avalon client is explicitly experimental and untested on physical hardware. Independent interoperability, security review and reproducible benchmarks remain necessary. As our <a href="https://bitcoinversus.tech/2026/12/01/2miners-first-bitcoin-solo-block-978078-75-ths-december-2026/">solo-mining coverage</a> demonstrates, finding a valid block depends on proof of work and network difficulty rather than the communication protocol alone. Stratum Local offers an architectural experiment in local control, not a promise of higher mining rewards or an established Bitcoin standard.</p>
<!-- /wp:paragraph -->
