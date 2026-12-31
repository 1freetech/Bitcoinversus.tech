---
title: "Floresta 0.10 Brings SwiftSync to Lightweight Bitcoin Nodes"
date: 2026-11-25
published: "2026-11-25T06:03:28"
modified: "2026-12-17T07:37:11"
wordpress_post_id: 35273
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/floresta-010-swiftsync-utreexo-bitcoin-node-rpc-security-november-2026/"
featured_media_id: 35271
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Running Bitcoin verification on a small computer is becoming more practical. The open-source Rust project <strong>Floresta released version 0.10.0 on November 23, 2026</strong>, adding SwiftSync for initial synchronization, stronger consensus checks, authenticated remote procedure calls and improved wallet compatibility. Floresta uses the <em>Utreexo</em> cryptographic accumulator to avoid storing the conventional full unspent-transaction-output (UTXO) database. The update concerns an alternative Bitcoin node implementation, <strong>not a change to Bitcoin mainnet rules</strong>. Its <a href="https://github.com/getfloresta/Floresta/releases/tag/v0.10.0">official release notes</a> document the new capabilities.</p>



<p class="wp-block-paragraph">Ordinary Bitcoin nodes need a way to check whether outputs being spent actually exist and remain unspent. Bitcoin Core conventionally keeps a locally indexed UTXO set. Floresta instead maintains a compact accumulator and receives cryptographic proofs from peers. It can validate Bitcoin blocks and scripts under existing consensus rules while carrying substantially less persistent state. The trade-off is dependence on proof-capable peers and additional proof bandwidth, not a guarantee of zero storage or instant sync.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=YU9jZ0zfD5Q">Luis Schwab’s bitcoin++ Floresta presentation</a> illustrates how validating nodes can be embedded in wallet software.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/YU9jZ0zfD5Q?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: Floresta contributor Luis Schwab explains embedding a validating node in wallet software at bitcoin++ in February 2026. The demonstration predates release 0.10.0.</em></p>



<h2 class="wp-block-heading">SwiftSync targets Bitcoin&#8217;s slow first startup</h2>



<p class="wp-block-paragraph">Initial block download can take substantial time and bandwidth, especially on constrained hardware. Floresta 0.10 introduces <strong>SwiftSync with Utreexo accumulator construction</strong>, using a suitable hints file to reduce proof downloads during the first synchronization. Without such a file, the node falls back to its conventional sync process. The release does not provide an independently reproduced mainnet speed-up figure.</p>



<p class="wp-block-paragraph">An earlier <a href="https://opensats.org/projects/floresta">OpenSats project profile</a> described an experimental Signet test reaching block 290,000 in approximately six minutes with SwiftSync, compared with 75 minutes using plain Utreexo. That is a developer-reported demonstration in a specific test environment, <strong>not a performance guarantee for Floresta 0.10 on Bitcoin mainnet</strong>. The difference illustrates the potential rather than establishing a universal benchmark.</p>



<h2 class="wp-block-heading">More than faster synchronization</h2>



<p class="wp-block-paragraph">The release also adds enforcement of <strong>BIP68 relative locktimes</strong>, rejects non-final transactions and duplicate transaction inputs, and tightens block-wide signature-operation limits and header checks. Those changes bring Floresta&#8217;s validation behavior closer to established Bitcoin rules rather than activating new ones. Its assume-Utreexo mainnet checkpoint moves to block <strong>976,679</strong>, while Signet checkpoints are updated separately.</p>



<p class="wp-block-paragraph">RPC authentication is now enabled by default. Local software running as the same operating-system user may use cookie authentication, while remote clients need configured credentials. Administrators can disable RPC, Electrum and optional ZeroMQ interfaces independently. New onion-address support improves the ability to connect to Tor peers. Network privacy still depends on correct configuration, as highlighted in our <a href="https://bitcoinversus.tech/2026/11/21/bitcoin-core-tor-i2p-privacy-leak-addrme-fix-36757-2026/">Bitcoin Core Tor and I2P privacy reporting</a>.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=1cMhk80tpeo">Davidson Souza’s interview on Floresta and Utreexo</a> explains the goals of lightweight Bitcoin verification.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/1cMhk80tpeo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: Bitcoin developer Davidson Souza discusses Floresta, Utreexo and lightweight verification in a December 2025 interview with Stephan Livera. The interview explains the design goals, not a benchmark of the latest release.</em></p>



<h2 class="wp-block-heading">Wallet developers gain a useful local backend</h2>



<p class="wp-block-paragraph">Floresta includes a watch-only wallet, an Electrum server and Bitcoin Core-style JSON-RPC endpoints. Version 0.10 extends descriptor scanning beyond the first 100 addresses, fixes transaction-cache ordering and improves Electrum responses during block updates. More RPC methods, including <code>getnetworkinfo</code> and <code>getdifficulty</code>, make existing developer tools easier to integrate. The release specifically updates models and tests for Bitcoin Core 31.0; it does not promise universal drop-in compatibility.</p>



<p class="wp-block-paragraph">Running a validating node inside a wallet may reduce exposure to third-party synchronization services, a concern relevant to our <a href="https://bitcoinversus.tech/2026/11/22/liana-16-taproot-bip138-bitcoin-wallet-security-electrum-2026/">Liana wallet upgrade analysis</a>. It also complements the independent-node principles behind our <a href="https://bitcoinversus.tech/2026/11/22/datum-gateway-051-foreman-own-block-templates-bitcoin-mining-2026/">DATUM mining-node report</a> and <a href="https://bitcoinversus.tech/2026/11/14/bitcoin-testnet-5-genesis-mined-publicly-asic-pool-november-2026/">Bitcoin Testnet 5 coverage</a>. Each project solves a different operational problem.</p>



<p class="wp-block-paragraph">The practical next step is to test Floresta on a separate machine, confirm block validation and wallet rescan behavior, and review the <a href="https://github.com/getfloresta/Floresta/blob/master/doc/run.md">official operating instructions</a>. Rust 1.85 is the new minimum supported compiler version for source builds. The notable achievement is a more capable compact validator, not proof that every phone can now replace a mature, continuously operated Bitcoin node.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-full is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" style="width:180px" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
