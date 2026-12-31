---
title: "Lightning Loop Gives Bitcoin Deposits Fresh Addresses and Safer Recovery"
date: 2026-11-26
published: "2026-11-26T06:44:40"
modified: "2026-12-13T07:42:54"
wordpress_post_id: 35585
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/lightning-loop-036-beta-bitcoin-deposit-address-recovery-2026/"
featured_media_id: 35584
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Lightning Labs&#8217; Bitcoin liquidity-management software is changing how it creates deposit addresses and tracks funds during recovery. According to the <a href="https://freedom.tech/posts/2026-11-25-lightning-loop-0-36-0-beta/">November 25, 2026 release notes reproduced by Freedom.Tech</a>, Lightning Loop 0.36.0-beta generates fresh receiving and change addresses while maintaining the association between deposits and their owners across restarts. The beta also revises database migration, signing and channel-opening behavior. It is an application-level update, not a change to Bitcoin&#8217;s consensus rules.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kYlfHqQnpVM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Lightning Labs’ 2024 Terminal demonstration introduces Loop In, Loop Out and automated liquidity management. The video predates the new release. <a href="https://www.youtube.com/watch?v=kYlfHqQnpVM">Original source</a>.</em></figcaption></figure>


<h2 class="wp-block-heading">Why liquidity needs an on-chain bridge</h2>



<p class="wp-block-paragraph">A Lightning channel divides a fixed balance between its participants. A node can hold bitcoin on the blockchain yet lack sufficient spendable capacity inside its payment channels. Loop In exchanges on-chain funds for off-chain funds without requiring the operator to open another channel. Loop Out moves value in the opposite direction. Both operations address a liquidity imbalance rather than increasing the total bitcoin supply.</p>



<p class="wp-block-paragraph">The <a href="https://docs.lightning.engineering/lightning-network-tools/loop/static-loop-in-addresses">Lightning Labs documentation</a> describes static deposits as Taproot contracts secured by keys belonging to both the client and the service. A timeout offers an alternative recovery path if cooperation fails. Depositing in advance separates the timing of blockchain confirmation from the later swap, though sufficient channel capacity and successful routing remain necessary.</p>



<h2 class="wp-block-heading">Fresh addresses and durable ownership</h2>



<p class="wp-block-paragraph">The release notes describe separate receiving and change addresses and recovery of key-derivation counters after wallet restoration. Address generation is no longer an operation that integrations can assume returns the same result every time. A merchant&#8217;s accounting software needs to track individual deposits rather than interpret one saved address as the complete inventory of funds.</p>



<p class="wp-block-paragraph">Consider a hypothetical operator receiving two deposits of 300,000 and 450,000 satoshis. The combined value is 750,000 satoshis before expenses. If only one deposit is committed to a swap, the accounting layer must distinguish the reserved output from the remaining balance. A restart cannot safely turn every pending output into an available balance merely because a recent status update is missing.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/eB_HkYb7Y2M?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Technical background: <a href="https://www.youtube.com/watch?v=eB_HkYb7Y2M">Alex Bosworth explains submarine swaps and Loop</a> in an earlier presentation. It does not demonstrate the 2026 beta.</p>



<h2 class="wp-block-heading">Recovery and integration risk</h2>



<p class="wp-block-paragraph">The beta notes also describe retaining funding transaction records so the client can evaluate replacement transactions after restarting. When the outcome of an earlier swap is uncertain, the software must avoid allocating the same deposit to a competing operation. Separate changes affect RPC permissions and make anchor channels the default for static-address channel opening.</p>



<p class="wp-block-paragraph">Operators should review the <a href="https://github.com/lightninglabs/loop">Loop project repository</a> and test the migration against disposable data before changing production infrastructure. Backups, service credentials, database ownership records and wallet restoration procedures deserve particular attention. The beta designation does not establish production reliability, and no independent loss-rate or throughput measurement accompanies the release.</p>



<p class="wp-block-paragraph">Related coverage: <a href="https://bitcoinversus.tech/2026/11/25/electrum-liquidity-helper-050-bitcoin-lightning-merchant-payments-2026/">Electrum&#8217;s merchant liquidity automation</a>, <a href="https://bitcoinversus.tech/2026/11/22/lnd-lightning-invoice-pending-settle-payment-finality-2026/">LND payment finality</a>, <a href="https://bitcoinversus.tech/2026/11/21/core-lightning-v26-12-release-candidate-832-commits-payment-routing-2026/">Core Lightning&#8217;s release candidate</a> and <a href="https://bitcoinversus.tech/2026/11/22/landfall-ocean-lightning-mining-payout-bolt12-bip322-wallet-2026/">Lightning mining payouts</a>. Together, the projects illustrate how payment infrastructure depends on reliable state management as much as transaction speed.</p>



<p class="wp-block-paragraph">Featured media: <a href="https://www.youtube.com/watch?v=Mv7wMwnr-Sw">Lightning Labs&#8217; February 2024 Terminal channel-management tutorial</a>, a credited historical illustration rather than a screenshot of the new beta.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
