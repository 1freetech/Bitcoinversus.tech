---
title: "Blockstream Opens Bitcoin Test Network for Simplicity Smart Contracts"
date: 2026-11-21
published: "2026-11-21T09:56:19"
modified: "2026-12-17T09:04:55"
wordpress_post_id: 34287
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/blockstream-simplicity-bitcoin-signet-smart-contracts-november-2026/"
featured_media_id: 34283
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Bitcoin developers have a public experimental network for trying out Simplicity, a language designed to express advanced spending conditions while making execution costs and program behavior easier to reason about. Blockstream launched the <a href="https://signet.simplicity-lang.org/">Simplicity-enabled Bitcoin signet</a> on September 30, 2026, and highlighted the project in its November 5 quarterly update. The milestone concerns a working test environment, <strong>not an upgrade to Bitcoin mainnet</strong>.</p>



<p class="wp-block-paragraph">The custom signet runs Bitcoin Inquisition, a modified Bitcoin Core environment built for testing possible consensus changes. Developers can obtain test coins, construct transactions and explore blocks without risking real BTC. It is distinct from the newly launched <a href="https://bitcoinversus.tech/2026/11/14/bitcoin-testnet-5-genesis-mined-publicly-asic-pool-november-2026/">Bitcoin Testnet 5 network</a>, which has a separate chain and experimental objectives.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=g53_5QgOkOo">Andrew Poelstra’s Bitcoin 2026 presentation on Simplicity</a> explains the smart-contract language in the context of Liquid.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/g53_5QgOkOo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: Andrew Poelstra, the creator of Simplicity, discusses smart contracts on Liquid at Bitcoin 2026. The May presentation predates the separate public Bitcoin signet.</em></p>



<h2 class="wp-block-heading">Why Simplicity is different</h2>



<p class="wp-block-paragraph">Bitcoin Script is deliberately constrained. Simplicity offers a typed, combinator-based programming model with a formal mathematical meaning. Its computational and memory requirements can be analyzed before execution. Programs can inspect selected transaction data, and their Merkleized structure allows a spending transaction to reveal only the branches it needs. Those properties aim to make complicated spending rules more auditable than arbitrary opaque code.</p>



<p class="wp-block-paragraph">For example, a contract might release coins to a borrower after repayment, enforce an expiry deadline, or authorize a recovery path if an owner loses access. The relevant <a href="https://github.com/BlockstreamResearch/simplicity-lending">Blockstream lending project</a> is demonstrative software rather than evidence that comparable financial services are active on Bitcoin mainnet. Formal semantics also do not eliminate bugs in compilers, wallets, integration software or economic assumptions.</p>



<h2 class="wp-block-heading">A working chain, but not a consensus decision</h2>



<p class="wp-block-paragraph">Simplicity already operates on Liquid, a Bitcoin-linked sidechain with its own federation and trust model. The new signet is different: it lets researchers test Simplicity in a Bitcoin-like consensus environment using a fork of Bitcoin Core. Moving from experimental operation to Bitcoin mainnet would require a thoroughly reviewed specification, implementation work and broad consideration by independent network participants. No activation date was announced.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=vjBszje3glU">Liquid Network’s lending-protocol demonstration</a> illustrates a Simplicity contract on its test network.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/vjBszje3glU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Video: Liquid Network&#8217;s April 2026 lending-protocol demonstration shows a Simplicity contract on Liquid testnet, not on Bitcoin mainnet or the newer Simplicity signet.</em></p>



<h2 class="wp-block-heading">Developers now have more tools to test</h2>



<p class="wp-block-paragraph">Blockstream&#8217;s November 5 report lists the SimplicityHL standard library, five Simplex SDK releases, a browser-focused Humid wallet and an open development environment. Arithmetic helpers, transaction construction tools and WebAssembly integration reduce some of the friction involved in creating and evaluating contracts. The project also publishes <a href="https://community.simplicity-lang.org/t/simplicity-on-bitcoin-signet-is-live/81">connection information and implementation discussion</a> for people exploring the network.</p>



<p class="wp-block-paragraph">Maturity remains a constraint. In an October 1 follow-up, a contributor warned that several released tools still assumed the Elements/Liquid target and lacked a switch for the Bitcoin signet. The note documented a compatibility gap at the time, not proof that every tool remains unsupported in November. Developers should verify the current toolchain before running demonstrations.</p>



<h2 class="wp-block-heading">What Bitcoin users should watch</h2>



<p class="wp-block-paragraph">The larger question is whether additional programmability can arrive without weakening Bitcoin&#8217;s predictability, verification costs and independent node operation. The site has covered three <a href="https://bitcoinversus.tech/2026/11/07/bitcoin-publishes-three-draft-signature-aggregation-proposals/">draft signature-aggregation proposals</a> and Blockstream&#8217;s separate <a href="https://bitcoinversus.tech/2026/11/07/blockstream-shrincs-draft-quantum-bitcoin-wallet-benchmarks-2026/">post-quantum SHRINCS research</a>. Neither initiative is activated simply because developers can build a prototype.</p>



<p class="wp-block-paragraph">Bitcoin-backed applications also face custody and bridging questions, as illustrated by the site&#8217;s reporting on <a href="https://bitcoinversus.tech/2026/11/07/sui-hashi-500-million-bitcoin-testnet-mainnet-rollout-october-2026/">Sui&#8217;s Hashi Bitcoin testnet rollout</a>. Simplicity offers another way to investigate contract design, but security reviews, wallet support and operational experience must precede claims about practical adoption.</p>



<p class="wp-block-paragraph">For now, the verifiable advance is narrow and useful: anyone can explore a public signet with Simplicity support, spend worthless test coins and inspect experimental transactions. Bitcoin&#8217;s real-money rules remain unchanged. The primary references are <a href="https://blog.blockstream.com/blockstream-quarterly-update-q3-2026">Blockstream&#8217;s November 5 engineering update</a> and the <a href="https://signet.simplicity-lang.org/">public signet information page</a>.</p>
