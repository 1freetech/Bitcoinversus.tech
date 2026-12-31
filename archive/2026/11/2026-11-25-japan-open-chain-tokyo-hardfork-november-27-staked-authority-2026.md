---
title: "Japan Open Chain Plans November 27 Switch to Staked Authority"
date: 2026-11-25
published: "2026-11-25T12:19:07"
modified: "2026-12-13T07:57:07"
wordpress_post_id: 35365
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/japan-open-chain-tokyo-hardfork-november-27-staked-authority-2026/"
featured_media_id: 35363
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Japan Open Chain is preparing to replace its original blockchain consensus mechanism with a system derived from Ethereum&#8217;s proof-of-stake architecture. The Japan Blockchain Foundation&#8217;s <a href="https://www.jbfd.org/en/news/joc-tokyo-hardfork-mainnet-schedule">November 13 announcement</a> schedules the first phase of its Tokyo Hard Fork for approximately midday on November 27, 2026, Japan Standard Time. As of November 25, the migration remains scheduled rather than completed.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ms9P5vMVCfc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Japan Open Chain founder and CTO Hidekazu Kondo discusses validators, enterprise blockchain and stablecoins at TOKEN2049 Singapore. Historical executive interview, not footage of the November 2026 hard fork. <a href="https://www.jbfd.org/en/news/joc-tokyo-hardfork-mainnet-schedule">Source</a>.</em></figcaption></figure>


<p class="wp-block-paragraph">The project reports completion of its test-network migration on September 7 and the launch of its production beacon chain on September 18. The latter has been running alongside the existing execution network in preparation for the transition.</p>



<h2 class="wp-block-heading">Two software clients instead of one</h2>



<p class="wp-block-paragraph">Under the original Clique proof-of-authority mechanism, approved signers produce blocks. The new architecture separates transaction execution from consensus. An execution client evaluates transactions, updates account balances and runs smart contracts. A consensus client participates in the protocol that selects and validates the canonical chain. An interface between the two components allows them to exchange information about blocks and their validity.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1560" height="880" data-attachment-id="35364" data-permalink="https://bitcoinversus.tech/japan-open-chain-tokyo-testnet-migration-2026/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?fit=1560%2C880&amp;ssl=1" data-orig-size="1560,880" data-comments-opened="1" data-image-title="Japan Open Chain September testnet migration announcement" data-image-description="" data-image-caption="&lt;p&gt;Source: Japan Blockchain Foundation; press-release graphic permitted for related coverage.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?fit=1024%2C578&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=1560%2C880&#038;ssl=1" alt="Official September testnet migration announcement" class="wp-image-35364" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?w=1560&amp;ssl=1 1560w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=125%2C71&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=768%2C433&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=1024%2C578&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=1536%2C866&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=1200%2C677&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/japan-open-chain-tokyo-testnet-migration-2026.png?resize=1320%2C745&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Japan Blockchain Foundation&#8217;s August 24 announcement of the September testnet migration. Reproduced for related reporting.</figcaption></figure>



<p class="wp-block-paragraph">According to the <a href="https://www.japanopenchain.org/en/docs/tokyo-hardfork/tokyo-hardfork-overview/">technical migration guide</a>, operators of independent nodes must prepare a consensus client in addition to Geth. The foundation recommends Lighthouse. Changing only the execution software version is insufficient. Operators should consult the current mainnet instructions before applying configuration changes.</p>



<h2 class="wp-block-heading">Why staked authority differs from open participation</h2>



<p class="wp-block-paragraph">The new mechanism combines stake-based consensus with permissioned validator admission. The foundation&#8217;s <a href="https://www.jbfd.org/en/news/joc-tokyo-hardfork-testnet">August technical announcement</a> describes a 32 JOC validator stake and a plan to record validator administration through smart contracts. A consortium retains authority over membership. Financial incentives and auditable registration may improve accountability, but they do not automatically eliminate concentrated governance or the risks of coordinated validator failures.</p>



<p class="wp-block-paragraph">Bitcoin takes a different approach: miners expend computational resources to compete for block production, while independently operated full nodes enforce consensus rules. Japan Open Chain&#8217;s design should therefore not be confused with Bitcoin&#8217;s proof-of-work security model or described as an unrestricted version of Ethereum staking.</p>



<h2 class="wp-block-heading">The activation threshold and service interruption</h2>



<p class="wp-block-paragraph">The project&#8217;s <a href="https://github.com/japan-open-chain/mainnet">public mainnet configuration repository</a> specifies a terminal total difficulty of 47,370,500. Activation follows the accumulated difficulty threshold rather than an exact clock time. The operator plans to restrict external access for approximately one hour around the transition, while block creation continues. Users can consult the <a href="https://www.japanopenchain.org/en/tokyo-hardfork/">official countdown</a> for updates.</p>



<p class="wp-block-paragraph">The operator intends to preserve existing account balances, contracts and transaction history. Nevertheless, businesses should distinguish uninterrupted ledger production from uninterrupted application access. Independent node synchronization, transaction submission and downstream indexing all warrant checks following the migration.</p>



<h2 class="wp-block-heading">A staged infrastructure upgrade</h2>



<p class="wp-block-paragraph">The roadmap includes subsequent Shapella, Dencun and Pectra phases. Each introduces additional functionality and requires its own implementation and verification. Completion of the initial Merge would not establish that all later features are operational.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech coverage includes <a href="https://bitcoinversus.tech/2026/11/23/stellar-bell-protocol-30-mainnet-quantum-signature-smart-account-infrastructure-2026/">Stellar&#8217;s Bell upgrade</a>, <a href="https://bitcoinversus.tech/2026/10/11/ethereum-glamsterdam-upgrade-live-sepolia/">Ethereum&#8217;s Glamsterdam testnet deployment</a>, <a href="https://bitcoinversus.tech/2026/11/22/bitcoin-bip54-four-fix-consensus-cleanup-soft-fork-regtest-2026/">Bitcoin&#8217;s proposed consensus cleanup</a> and <a href="https://bitcoinversus.tech/2026/11/22/cosmos-ledger-security-20261-ml-dsa-quantum-validator-key-rotation-2026/">Cosmos validator security changes</a>. The meaningful next evidence in Japan will be successful mainnet finalization, synchronized independent nodes and restored transaction access.</p>



<p class="wp-block-paragraph">Featured graphic: Japan Blockchain Foundation, November 13, 2026, reproduced under its stated permission for reporting related to the release.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Optional research support QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
