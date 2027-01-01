---
post_id: 37858
title: "IOTA Node v1.36.2 Reorganizes Blockchain History and Rebuilds RPC Indexes"
date: "2026-11-29T20:29:52"
modified: "2026-11-29T20:29:52"
permalink: "https://bitcoinversus.tech/2026/11/29/iota-1362-epoch-history-rpc-index-migration-november-2026/"
categories: [4269,6]
featured_media: 37856
status: publish
public_body_sha256: "ba2ab69bedc8d0db96a7b1740c003af29fce875978e9aae216e5adbf9f62a616"
---


<p class="wp-block-paragraph">IOTA published its stable mainnet node software v1.36.2 on November 18, 2026, introducing support for protocol version 40 and a substantial overhaul of how nodes retain historical records. The <a href="https://github.com/iotaledger/iota/releases/tag/v1.36.2">official release notes</a> identified November 19 as the earliest possible activation date for the protocol, contingent on validator agreement. Software availability alone does not prove activation. Like the <a href="https://bitcoinversus.tech/2026/11/23/stellar-bell-protocol-30-mainnet-quantum-signature-smart-account-infrastructure-2026/">Stellar Bell upgrade</a>, the release illustrates how infrastructure compatibility can matter as much as the protocol itself.</p>



<h2 class="wp-block-heading">History organized by epoch</h2>



<p class="wp-block-paragraph">A blockchain node maintains recent state and historical records, including transactions, checkpoint contents and older object versions. The revised IOTA storage layout groups historical information into epoch-specific databases. An epoch is a defined interval in the protocol during which a validator committee operates. Organizing expired records by epoch makes it possible to remove an entire historical segment rather than individually deleting each superseded entry.</p>



<p class="wp-block-paragraph">Operators should distinguish available disk capacity from the desired retention policy. The release notes explain that the initial migration may require additional storage and that previously unrestricted checkpoint retention is no longer the default. Nodes without an explicit retention value are configured to keep 30 prior epochs. Restoring an older software version after migration requires a compatible backup or snapshot rather than opening the changed database directly.</p>



<h2 class="wp-block-heading">Full nodes and indexers are different systems</h2>



<p class="wp-block-paragraph">The <a href="https://docs.iota.org/operator/extended-data-services/overview">IOTA infrastructure documentation</a> distinguishes the embedded node database from an external indexer, which organizes checkpoint information into relational tables for application queries. A dedicated indexer is useful when applications need to filter transactions or events by multiple criteria. The distinction is important for payments infrastructure, including systems such as the <a href="https://bitcoinversus.tech/2026/11/26/canada-real-time-rail-instant-payment-settlement-2026/">Canadian real-time settlement network</a>, where durable transaction records and responsive interfaces serve different purposes.</p>



<figure class="wp-block-image"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/docs.iota.org/assets/images/indexer-arch-11cce97fb2e9003244f6beee7150e76c.png?ssl=1" alt="IOTA full node, indexer, PostgreSQL and API architecture" /><figcaption class="wp-element-caption">Source: IOTA documentation (CC BY 4.0). General indexer architecture, not a benchmark of v1.36.2.</figcaption></figure>



<p class="wp-block-paragraph">The node’s internal JSON-RPC indexing component also changes. The first launch rebuilds its index, while older transaction and event records are processed asynchronously. A node can begin serving some requests before all retained historical queries have been repopulated. Application monitoring should therefore distinguish basic service availability from complete historical query readiness.</p>



<p class="wp-block-paragraph">The following September 2025 IOTA Foundation workshop explains external data ingestion, independently of the November software changes:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/OESdnAg5Xk0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">Client compatibility and operating implications</h2>



<p class="wp-block-paragraph">Wallets and exchanges using paginated full-node coin queries must accommodate opaque continuation tokens instead of assuming that every cursor is an object identifier. A cursor is a server-provided reference used to retrieve the next page. Clients should return it unchanged rather than deriving it from the last object displayed. Such compatibility work complements the settlement and application designs discussed in our coverage of <a href="https://bitcoinversus.tech/2026/11/29/bnb-chain-new-l1-litepaper-200ms-blocks-20ms-preconfirmation-november-2026/">BNB Chain’s proposed trading infrastructure</a>.</p>



<figure class="wp-block-image"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/docs.iota.org/assets/images/graphql-rpc-arch-f21d0f208bc0d2a1c244ca1efb4e104f.png?ssl=1" alt="GraphQL server reads indexed data and forwards transactions to a full node" /><figcaption class="wp-element-caption">Source: IOTA documentation (CC BY 4.0). General GraphQL service architecture.</figcaption></figure>



<p class="wp-block-paragraph">The operational priority is not merely a successful process restart. A responsible deployment validates backup recovery, historical retrieval, pagination and query readiness under representative workloads. The <a href="https://bitcoinversus.tech/2026/11/25/japan-open-chain-tokyo-hardfork-november-27-staked-authority-2026/">Japan Open Chain upgrade</a> offers another example of why protocol changes require coordinated infrastructure work. IOTA has documented a migration path, but the release does not establish a universal disk-saving percentage or independently measured improvement in query latency.</p>
