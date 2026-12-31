---
title: "Bitcoin Core Developers Target April 2027 for Version 33.0"
date: 2026-11-26
published: "2026-11-26T07:00:51"
modified: "2026-12-17T11:55:22"
wordpress_post_id: 35604
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/bitcoin-core-33-0-developer-release-schedule-april-2027/"
featured_media_id: 35603
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Bitcoin Core developers are preparing the next major release of the open-source full-node software, with a proposed schedule targeting early April 2027. Developer Michael Ford (fanquake) opened <a href="https://github.com/bitcoin/bitcoin/issues/36695">release coordination issue #36695</a> on October 29, 2026. A November 23 contribution from Antoine Riard revisited the February feature deadline in connection with ongoing development work. The schedule remains a proposal, not a guarantee of which changes will ship.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=duiLTlhDDko">The April 2026 Bitcoin Core 31.0 walkthrough</a> explains earlier node software changes.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/duiLTlhDDko?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Technical background: an April 29, 2026 walkthrough of Bitcoin Core 31.0, including changes to node software. It predates the 33.0 proposal.</figcaption></figure>



<h2 class="wp-block-heading">Four milestones before the next release</h2>



<p class="wp-block-paragraph">The proposed January 25 milestone opens translation work and restricts major changes to user-facing strings. February 7 is the planned feature and translation freeze, after which development for the release concentrates on correcting defects rather than adding functionality. On March 1, contributors intend to create a separate 33.x branch and begin testing the first release candidate. Work destined for the following major release can then proceed on the main branch. March 30 is the proposed final version-tagging date.</p>



<p class="wp-block-paragraph">A feature freeze is an engineering checkpoint rather than an activation date for a Bitcoin consensus change. It limits the amount of new code entering a release while reviewers evaluate interactions between existing changes. A serious regression can still require a repair or a schedule adjustment.</p>



<h2 class="wp-block-heading">What developers must test</h2>



<p class="wp-block-paragraph">The project&#8217;s <a href="https://github.com/bitcoin/bitcoin/blob/master/doc/release-process.md">release procedure</a> describes work beyond compiling source code. Contributors update documentation, configuration examples, network seed information and selected synchronization parameters. Release preparation also includes review of blockchain statistics, minimum chainwork and snapshot-related data. These updates help newly installed nodes synchronize using current network information while preserving independent validation of consensus rules.</p>



<p class="wp-block-paragraph">Software reliability matters because a full node independently checks transactions and blocks against the rules it enforces. A defect in peer communication may impair availability even when the underlying consensus rules remain unchanged. A storage failure may require additional safeguards against inconsistent local state. Automated tests and manual review address different failure modes, and neither alone establishes the absence of defects.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=0UpL_Yjr84s">Mark Erhardt’s Bitcoin Infinity Show discussion</a> explains the distinction between transaction policy and network rules.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/0UpL_Yjr84s?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Background: Mark “Murch” Erhardt discusses Bitcoin Core development and the distinction between transaction policy and network rules on the Bitcoin Infinity Show, December 22, 2025.</figcaption></figure>



<h2 class="wp-block-heading">A release is not a network-wide upgrade</h2>



<p class="wp-block-paragraph">The <a href="https://bitcoincore.org/en/lifecycle/">Bitcoin Core software lifecycle</a> distinguishes major release families from maintenance releases. Operators choose when to install new binaries, and maintainers can backport appropriate fixes to supported older branches. Bitcoin Core 32.1, released October 27, 2026, is documented in the <a href="https://bitcoincore.org/en/releases/32.1/">official release notes</a>. Its availability does not imply every Bitcoin node has upgraded.</p>



<p class="wp-block-paragraph">Recent engineering coverage on BitcoinVersus.Tech includes <a href="https://bitcoinversus.tech/2026/11/21/bitcoin-core-cve-2026-117348-orphan-announcement-node-stall-patch/">a node-stall vulnerability fix</a>, <a href="https://bitcoinversus.tech/2026/11/21/bitcoin-core-tor-i2p-privacy-leak-addrme-fix-36757-2026/">a Tor and I2P privacy repair</a>, <a href="https://bitcoinversus.tech/2026/11/14/bitcoin-testnet-5-genesis-mined-publicly-asic-pool-november-2026/">the testnet5 genesis block</a>, and <a href="https://bitcoinversus.tech/2026/11/25/floresta-010-swiftsync-utreexo-bitcoin-node-rpc-security-november-2026/">Floresta&#8217;s lightweight node development</a>. Together, the projects demonstrate the continuing importance of networking, validation and independent software implementations.</p>



<p class="wp-block-paragraph">For node operators, the meaningful next checkpoint is publication of the release candidate and its accompanying test instructions. Until then, the 33.0 feature set remains subject to review, and production systems should rely on supported releases rather than an unfinished development branch. The proposed schedule provides a window for independent testing, not a prediction of network adoption.</p>



<p class="wp-block-paragraph">Featured media: Localhost Research&#8217;s August 28, 2026 Bitcoin Core development discussion thumbnail, credited historical context rather than an image of version 33.0.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
