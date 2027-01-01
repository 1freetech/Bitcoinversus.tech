---
post_id: 38871
title: "Anza Targets 20% of Solana Stake for Agave 4.5 Release Candidate, Preparing RPC Changes"
date: 2026-12-01T20:02:18
modified: 2026-12-01T20:02:18
permalink: https://bitcoinversus.tech/2026/12/01/anza-solana-agave-45-20-percent-stake-rpc-deprecation-november-2026/
categories: [4269,6]
featured_media: 38858
status: publish
public_body_sha256: e111ff49753c872e5264f4d07eaee0e5739dbe404ef4f6937d1d3d246e30b30a
---

<!-- wp:paragraph --><p>Anza asked Solana validator operators on November 30, 2026, to move a target share of 20% of active stake to the Agave v4.5.0-rc.1 release candidate. The <a href="https://github.com/anza-xyz/agave/releases/tag/v4.5.0-rc.1">official November 27 release</a> identifies the build as a mainnet upgrade candidate rather than a universal stable release. The development illustrates how distributed financial infrastructure can introduce software changes gradually. Our <a href="https://bitcoinversus.tech/2026/12/01/2miners-rcp-replicated-database-mining-pool-failover-december-2026/">mining pool database recovery coverage</a> examines a related distinction between software availability and demonstrated reliability.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Anza issued its request through its official social account; the individual publication was identified through Solana Compass. <a href="https://x.com/anza_xyz/status/2127443247828238363">View the original announcement</a> if the embed is unavailable:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://twitter.com/anza_xyz/status/2127443247828238363","type":"rich","providerNameSlug":"twitter","responsive":true} --><figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://twitter.com/anza_xyz/status/2127443247828238363
</div></figure><!-- /wp:embed -->

<!-- wp:heading --><h2 class="wp-block-heading">Why validators upgrade in stages</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Validator software executes the network protocol and participates in agreement about ledger state. In a stake-weighted network, a fraction of active stake is not necessarily the same fraction of physical machines or operators. A staged rollout allows maintainers to observe behavior across a subset of participants before broad deployment. Useful measurements include missed votes, unexpected process exits, resource consumption and synchronization problems. A release target alone does not establish achieved adoption or consensus safety.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The release notes include changes to vote retransmission, handling of compressed BLS signatures and networking dependencies. <a href="https://solanacompass.com/news/anza-asks-solana-validators-to-move-20-of-stake-to-agave-45-which-deprecates-rpc-account-scans">Solana Compass</a> reports that the volunteer stage follows a separate recommendation to install v4.4.2. Operators should distinguish the stable recommendation from the candidate rollout. The same separation between an announced configuration and measured operation appears in our <a href="https://bitcoinversus.tech/2026/12/01/waymo-amd-embedded-x86-autonomous-driving-compute-december-2026/">onboard computing analysis</a>.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Account access and client compatibility</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The <a href="https://github.com/anza-xyz/agave/blob/v4.5/CHANGELOG.md">Agave changelog</a> deprecates several account-scanning RPC methods, including getProgramAccounts. Deprecation signals that developers should prepare alternatives; it does not mean the method stopped functioning on announcement day. Wallets and indexing services may use broad queries to discover accounts matching specific conditions. Replacing such queries requires attention to the completeness and freshness of indexed records. A different interface can shift resource requirements to application infrastructure, even when the underlying transaction rules remain unchanged.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>An earlier interview with Anza engineering leadership provides context for the validator client, not footage of the new release: <a href="https://www.youtube.com/watch?v=kf9YpREzDvs">watch at source</a>.</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=kf9YpREzDvs","type":"video","providerNameSlug":"youtube","responsive":true} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=kf9YpREzDvs
</div></figure><!-- /wp:embed -->

<!-- wp:heading --><h2 class="wp-block-heading">Migration risk and measurable outcomes</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The command-line client also moves toward version 1 transactions, according to the changelog. Developers must check transaction serialization, signing compatibility and dependencies before migrating production tooling. Our <a href="https://bitcoinversus.tech/2026/12/01/osgo-008-structs-methods-value-copies-pointers-receivers/">Go programming lesson</a> introduces a general principle relevant to software interfaces: changes in representation and ownership require careful testing. The <a href="https://bitcoinversus.tech/2026/12/01/ntt-1finity-nec-open-apn-one-million-optical-paths-recovery-workload-december-2026/">optical network recovery article</a> likewise separates deployment from fault recovery. Neither Anza’s request nor the release notes establish the actual percentage upgraded, performance improvements across the network or an investment outcome. Featured illustration is conceptual.</p><!-- /wp:paragraph -->