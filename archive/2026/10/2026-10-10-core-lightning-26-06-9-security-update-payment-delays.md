---
title: "Core Lightning Update Fixes Security Issues and Payment Delays"
date: 2026-10-10
published: "2026-10-10T19:36:29"
modified: "2026-10-15T21:27:13"
wordpress_post_id: 23341
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/core-lightning-26-06-9-security-update-payment-delays/"
featured_media_id: 25740
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong>Core Lightning 26.06.9 is a security update Bitcoin Lightning node operators should not ignore.</strong> Maintainers are urging users to upgrade after fixing multiple vulnerabilities and a regression in the previous release that could delay channel traffic.</p>
<h2 class="wp-block-heading">What Changed?</h2>
<p class="wp-block-paragraph">The release includes security fixes across channel reestablishment, splicing, HTLC handling during shutdown, onion processing, on-chain handling, gossip range queries, access-control runes and configuration operations. Maintainers also corrected a CPU-throttling regression introduced in version 26.06.8: busy nodes could count ordinary gossip, pings and onion messages against a peer budget, delaying channel traffic. Version 26.06.9 limits that budget to gossip queries.</p>
<p class="wp-block-paragraph">These are not merely cosmetic changes. Lightning nodes maintain payment channels, route messages and enforce authorization rules. Bugs in those paths can affect reliability and security even when the Bitcoin blockchain itself is operating normally.</p>
<h2 class="wp-block-heading">Why Operators Should Care</h2>
<p class="wp-block-paragraph">The project says it temporarily withheld tests for the security fixes to reduce the risk of turning those fixes into working exploits before operators have time to upgrade. That does not mean a specific exploit has been observed in the wild. It means maintainers consider the issues serious enough to recommend prompt action.</p>
<p class="wp-block-paragraph">Node operators should read the official release notes, back up their configuration and recovery information using their established procedures, verify the downloaded release signatures and checksums, and plan a controlled upgrade. Test critical integrations after restarting.</p>
<h2 class="wp-block-heading">New Signed Builds for ARM Devices</h2>
<p class="wp-block-paragraph">The release also introduces reproducible ARM64 and ARMv7 binaries for supported Ubuntu versions, alongside AMD64 builds. Separate signed checksum manifests are provided for each architecture. That matters for operators running Lightning infrastructure on compact, low-power hardware as well as conventional servers.</p>
<h2 class="wp-block-heading">What This Does Not Mean</h2>
<p class="wp-block-paragraph">This release is not a Bitcoin consensus upgrade and does not change Bitcoin&#8217;s 21-million-coin supply limit. It is a maintenance and security update for Core Lightning, one implementation of the Lightning Network. Operators using other Lightning implementations should follow their own projects&#8217; advisories.</p>
<h2 class="wp-block-heading">SmartNews Takeaway</h2>
<p class="wp-block-paragraph">Open-source Bitcoin infrastructure needs maintenance as much as innovation. Core Lightning 26.06.9 illustrates how a small-looking point release can contain important fixes for security, network traffic and deployment hardware. The immediate story is straightforward: operators running Core Lightning should review the advisory and upgrade as soon as practical.</p>
<p class="wp-block-paragraph"><em>Sources:</em> <a href="https://github.com/ElementsProject/lightning/releases/tag/v26.06.9">Core Lightning v26.06.9 official release</a> and <a href="https://bitcoinops.org/en/newsletters/2026/10/09/">Bitcoin Optech Newsletter #426</a>.</p>