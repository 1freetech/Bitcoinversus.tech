---
title: "Bitcoin Testnet 5 Genesis Mined Publicly as ASICs Launch New Mining Testbed"
date: 2026-11-14
published: "2026-11-14T20:01:24"
modified: "2026-11-14T20:03:37"
wordpress_post_id: 32375
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/14/bitcoin-testnet-5-genesis-mined-publicly-asic-pool-november-2026/"
featured_media_id: 32373
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Bitcoin’s proposed fifth public test network has produced its first mined block. On <strong>November 14, 2026</strong>, miners created the Testnet 5 genesis block using SHA-256 proof of work, opening a separate environment for testing mining pools, nodes and future consensus rules. Developer Anthony Towns published the block data with a <strong>05:03:13 UTC</strong> header timestamp and hash <code>00000000000008c1637e7d3252dc1c333d4546fd6fff6a474b200d674a91d497</code>. The test coins are not BTC and have no monetary value.</p>



<p class="wp-block-paragraph">The launch addresses a longstanding problem with Bitcoin testing: block-production exceptions allowed bursts of low-difficulty blocks and competing tips. <a href="https://bips.dev/95/">BIP 95</a>, still a draft, proposes retiring Testnet 4 in favor of a network closer to mainnet mining behavior, with different genesis data and independently maintained chain state.</p>


<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-lang="en" data-dnt="true" data-partner="jetpack"><p lang="en" dir="ltr">Bitcoin testnet5 is live!!<br><br>Genesis block was mined publicly and 166 blocks made in the first hour.<br><br>P2pool deployment also live!<a href="https://t.co/IwCcmbIZ9R">https://t.co/IwCcmbIZ9R</a><br><br>Once you&#39;ve found which branches to compile (for now), connect both bitcoind and p2pool to <a href="https://t.co/VNtJyvSnGx">https://t.co/VNtJyvSnGx</a>.</p>&mdash; Steven Roose (@stevenroose3) <a href="https://x.com/stevenroose3/status/2121490980671021286?ref_src=twsrc%5Etfw">November 14, 2026</a></blockquote></div>


<p class="wp-block-paragraph"><em>Bitcoin mining developer Steven Roose announced the live Testnet 5 chain and reported 166 blocks during its first hour, alongside a P2Poolv2 deployment. Developer statement dated November 14; the first-hour count is attributed rather than independently reconstructed. <a href="https://x.com/stevenroose3/status/2121490980671021286">View the source post on X</a>.</em></p>



<h2 class="wp-block-heading">A public ASIC pool instead of a private premine</h2>



<p class="wp-block-paragraph">Towns arranged a publicly accessible ckpool instance before launch so anyone equipped with SHA-256 mining hardware could attempt the first block. The pool initially advertised a zero-percent fee and waited for <strong>mainnet block 975,744</strong> before issuing genesis work. Bitcoin Optech described the design on November 13 as an attempt to prevent a private mining head start.</p>



<p class="wp-block-paragraph">Testnet 5 raises its minimum difficulty roughly <strong>one millionfold versus Testnet 4</strong>, making dedicated ASIC hardware the practical route for initial mining. A higher starting target threshold limits the sudden block floods associated with excessively easy test networks. It does not guarantee resistance to chain reorganization or establish the network’s eventual security budget. For context, BitcoinVersus.Tech recently explained <a href="https://bitcoinversus.tech/2026/11/14/bitcoin-mining-difficulty-falls-9-13-percent-november-14-2026/">Bitcoin mainnet’s November difficulty reduction</a>, a separate adjustment with real miner-revenue implications.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="760" data-attachment-id="32374" data-permalink="https://bitcoinversus.tech/bitcoin-testnet5-genesis-mainnet-975744-hash-proof/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?fit=1200%2C760&amp;ssl=1" data-orig-size="1200,760" data-comments-opened="1" data-image-title="Testnet 5 Genesis Hash and Mainnet Anchor" data-image-description="" data-image-caption="&lt;p&gt;Original BitcoinVersus.Tech diagram. Source: Anthony Towns, November 14 Testnet 5 bootstrap parameters; mainnet block 975744 hash is committed in testnet genesis coinbase.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?fit=1024%2C649&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?resize=1200%2C760&#038;ssl=1" alt="Source-based diagram displaying the exact Bitcoin mainnet block 975744 hash and Testnet 5 genesis hash from Anthony Towns’s published bootstrap parameters." class="wp-image-32374" style="width:100%;height:auto;max-width:100%" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?resize=125%2C79&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?resize=300%2C190&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?resize=768%2C486&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bitcoin-testnet5-genesis-mainnet-975744-hash-proof.png?resize=1024%2C649&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech diagram, sourced to Anthony Towns’s November 14 bootstrap record. Mainnet block 975,744 is a timestamp anchor, not a shared mining reward.</em></figcaption></figure>



<h2 class="wp-block-heading">Why the genesis block references Bitcoin mainnet</h2>



<p class="wp-block-paragraph">The genesis coinbase records the November 14 date, block height 975,744 and its mainnet block hash. By committing to information unavailable before the reference block existed, the new chain supplies an externally checkable starting condition. The commitment does <strong>not</strong> merge the two ledgers, transfer bitcoin, or allow Testnet 5 rewards to be redeemed on mainnet.</p>


<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-lang="en" data-dnt="true" data-partner="jetpack"><p lang="en" dir="ltr">Okay, that&#39;s crazy: testnet5 genesis block timestamp is almost exactly 5 years after the taproot activation block&#39;s timestamp (it&#39;s 12 minutes and 14 seconds early).</p>&mdash; Anthony Towns (@ajtowns) <a href="https://x.com/ajtowns/status/2121509356659495091?ref_src=twsrc%5Etfw">November 14, 2026</a></blockquote></div>


<p class="wp-block-paragraph"><em>Anthony Towns noted a close calendar alignment between the Testnet 5 genesis timestamp and Bitcoin’s Taproot activation five years earlier. The observation is historical, not a consensus dependency. <a href="https://x.com/ajtowns/status/2121509356659495091">View the source post on X</a>.</em></p>



<h2 class="wp-block-heading">Mining software and network support are unfinished</h2>



<p class="wp-block-paragraph">BIP 95 eliminates the old 20-minute minimum-difficulty exception and activates the proposed <strong>BIP 54 consensus-cleanup rules from block one</strong> on Testnet 5. Those test-network rules do not activate BIP 54 on Bitcoin mainnet. The new network’s identifier, genesis hash and port must also be implemented by compatible clients. Towns lists Bitcoin Core integration, DNS seeds, faucets and explorers as outstanding work.</p>



<p class="wp-block-paragraph">A public Libbitcoin mailing-list update on November 14 identified two connected nodes, while <a href="https://p2poolv2.org/">P2Poolv2’s project site</a> now links a Testnet 5 share-chain explorer. Roose reported the first-hour block count; the project’s current dashboard is a distinct, changing operational view. BitcoinVersus.Tech previously covered <a href="https://bitcoinversus.tech/2026/10/12/bitcoin-miners-lightning-payouts-p2poolv2/">P2Poolv2’s Lightning payout research</a> and <a href="https://bitcoinversus.tech/2026/11/08/stratum-v2-sri-1130-mining-jobs-codec-buffer-hardening-november-2026/">Stratum V2 mining-job software</a>, two related but separate infrastructure initiatives.</p>


<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-lang="en" data-dnt="true" data-partner="jetpack"><p lang="und" dir="ltr">gm <a href="https://x.com/hashtag/testnet5?src=hash&amp;ref_src=twsrc%5Etfw">#testnet5</a> <a href="https://t.co/IkvK4PGfnE">pic.twitter.com/IkvK4PGfnE</a></p>&mdash; orangesurf (@OrangeSurfBTC) <a href="https://x.com/OrangeSurfBTC/status/2121543229921227184?ref_src=twsrc%5Etfw">November 14, 2026</a></blockquote></div>


<p class="wp-block-paragraph"><em>OrangeSurfBTC shared an early screenshot of a Testnet 5 block explorer on November 14. Social-media screenshot is an early network snapshot, not a substitute for inspecting current chain headers. <a href="https://x.com/OrangeSurfBTC/status/2121543229921227184">View the source post on X</a>.</em></p>



<p class="wp-block-paragraph">For operators, the immediate task is to isolate testnet wallets, node data and mining-worker configurations from production systems. Developers can exercise template creation, proof-of-work validation, peer discovery and pool accounting without risking mainnet payments. BitcoinVersus.Tech recently examined <a href="https://bitcoinversus.tech/2026/11/13/three-bitcoin-attack-surfaces-core-mining-network-security-2026/">three separate Bitcoin Core attack surfaces</a>; a functioning test chain can help catch implementation defects but does not certify deployed mainnet security.</p>



<p class="wp-block-paragraph">The milestone is a publicly checkable genesis block and an emerging developer network—not an announced mainnet upgrade, a new cryptocurrency investment, or a finished Bitcoin Core release.</p>



<p class="wp-block-paragraph"><em><strong>Primary documentation:</strong> <a href="https://gist.github.com/ajtowns/ebb148819c6028387271e6f0dce5e1da">Anthony Towns’s Testnet 5 launch record and genesis parameters, updated November 14</a>; <a href="https://bips.dev/95/">BIP 95 draft specification</a>; <a href="https://bitcoinops.org/en/newsletters/2026/11/13/">Bitcoin Optech Newsletter #431, November 13</a>; <a href="https://mirror.b10c.me/lists/bitcoindev/HY8DsUoVVHnLe80I6KVSNBpFNJpn8DI7Uf89FfWuKuKMAMAqJHDP5rmpPZi6zVp3JT2Px08Bncryhu05fxBioQ5_v2COC1r2LjncC6vNpFo=@pm.me/">Libbitcoin network launch confirmation, November 14</a>; <a href="https://github.com/bitcoin/bitcoin/pull/35861">Bitcoin Core Testnet 5 parameters PR</a>; <a href="https://github.com/bitcoin/bips/pull/2356">BIP 95 genesis data PR</a>; <a href="https://p2poolv2.org/">P2Poolv2 website</a>. Project claims and social-media activity are attributed.</em></p>



<p class="wp-block-paragraph"><em><strong>Editor’s Note:</strong> Testnet 5 is a separate experimental network with coins lacking monetary value. Published genesis data establish the new chain’s starting record, but downstream software, explorers and pool infrastructure remain in active development. The source-based block-hash figure transcribes the public bootstrap parameters. Featured 1200 × 630 colored-pencil artwork is conceptual; decorative hash markings are not literal blockchain data. X posts are first-party developer or community material, and their embedding, platform permissions and mobile rendering require independent public-page verification.</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech QR code for an optional 5,000-satoshi contribution." class="wp-image-24043" style="width:100%;height:auto;max-width:100%" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech 5,000-satoshi donation QR. Verify recipient and amount before payment.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is volunteer-run and publishes independent educational technology reporting. An optional 5,000-satoshi donation supports research. Scan the QR from a second screen using a compatible Bitcoin wallet; on mobile, save the QR image and scan it using a wallet with image import. Check address 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb and the payment amount before sending. Bitcoin transfers are generally irreversible.</em></p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure information on the BitcoinVersus.Tech platform is Verifiably True. Coverage is for educational and informational purposes and is not financial or investment advice.</em></p>
