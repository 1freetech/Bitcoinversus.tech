# FreeRDP 3.34 Adds Experimental AV2 and HEVC Codecs, Expands Cross-Platform Desktop Sharing

WordPress ID: 38434
Status: publish
Published: 2026-11-30T23:24:06
Canonical: https://bitcoinversus.tech/2026/11/30/freerdp-334-av2-hevc-wayland-shadow-server-security-november-2026/
Featured media: 38436
Pro beat #5. Primary November 30 FreeRDP release and Phoronix corroboration. Exact Reddit community discovery post 1y98f38, contextual earlier YouTube tutorial fJCbn8aM3oU; both rendered embed markup and four internal links confirmed in WordPress view. Targeted published/draft and GitHub duplicate searches found no matching article. All 100 SmartChart types reviewed; no numerical table. Cover metadata 1200 × 630, cinematic anime requested; approved original watermark not applied, direct logo download failed DNS. Reader-visible pixels, actual widget display and playback, desktop/mobile visual QA remain unverified. Reddit direct fetch disabled. Historical QA remains open. Published on editor request; full QA not certified. Other rotations unchanged.

<!-- wp:paragraph -->
<p>FreeRDP released <a href="https://www.freerdp.com/2026/11/30/3_34_0-release">version 3.34.0</a> on November 30, expanding its open-source implementation of Microsoft's Remote Desktop Protocol (RDP). The update introduces experimental AV2 and HEVC video compression, experimental server-side UDP transport, additional desktop-sharing backends and security-related corrections. For administrators managing heterogeneous environments, the changes address both the representation of graphical sessions and the software responsible for transmitting them. Our <a href="https://bitcoinversus.tech/2026/11/30/linux-mint-27-adrien-public-beta-wayland-upgrade-testing-november-2026/">Linux Mint 27 coverage</a> provides related context on the transition toward Wayland-based desktops.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following November 30 Reddit publication shared the Phoronix report on the release:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/Ubuntu_ES18011979/comments/1y98f38/freerdp_334_adds_experimental_av2_hevc_codec/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/Ubuntu_ES18011979/comments/1y98f38/freerdp_334_adds_experimental_av2_hevc_codec/
</div><figcaption class="wp-element-caption">Community discovery post; release details are independently attributed to FreeRDP's maintainers. <a href="https://www.reddit.com/r/Ubuntu_ES18011979/comments/1y98f38/freerdp_334_adds_experimental_av2_hevc_codec/">Open original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Compression changes the workload, not the link capacity</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A remote desktop system sends graphical updates from the host to a client and returns user input in the opposite direction. A video codec represents visual information using a compressed bitstream that the receiving system decodes. More efficient compression can reduce network traffic at a comparable image quality, but encoding and decoding require processing resources. The benefit depends on the content, codec implementation, hardware acceleration and network conditions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>AV2 support requires the new WITH_GFX_AV2 build option, which is disabled by default. HEVC is also experimental. The release does not establish a universal bandwidth reduction or guarantee compatibility with every RDP server. Engineers should compare image quality, frame latency, CPU utilization and traffic under matched settings. Our <a href="https://bitcoinversus.tech/2026/11/29/bandwidth-delay-product-tcp-window-100gbps-rtt-network-throughput-explained/">bandwidth-delay product analysis</a> explains why a high-capacity network can still deliver poor application performance.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Sharing existing desktop sessions</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The shadow server now supports additional platforms, including GNOME's Mutter compositor on Wayland, Windows and macOS. A shadow server shares an existing graphical session rather than necessarily creating a separate desktop. Screen capture, input delivery, monitor changes and clipboard permissions depend on the operating system and backend. The new Mutter backend remains an opt-in build feature.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following earlier tutorial demonstrates remote access to a Windows desktop using Linux, including the FreeRDP command-line client. It predates version 3.34.0:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=fJCbn8aM3oU","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=fJCbn8aM3oU
</div><figcaption class="wp-element-caption">Contextual Linux-to-Windows RDP tutorial, not a demonstration of the experimental release. <a href="https://www.youtube.com/watch?v=fJCbn8aM3oU">View original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Security triage is part of release engineering</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The maintainers report addressing findings from Anthropic's open-source scanner while continuing to identify duplicate AI-generated reports. They plan to publish individual vulnerability information through the project's <a href="https://github.com/FreeRDP/FreeRDP/security/advisories">security advisories</a>. The November 30 announcement does not enumerate all final CVE assignments. Our <a href="https://bitcoinversus.tech/2026/11/30/ride-the-lightning-01518-beta-bitcoin-node-session-security-november-2026/">Lightning node administration coverage</a> similarly illustrates the importance of securing management software independently of the underlying service.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Organizations should inventory installed FreeRDP packages and dependent applications, review vendor advisories, use supported packages and test upgrades in a controlled environment. Remote access services should be restricted to authorized networks and configured according to organizational authentication policies. As our <a href="https://bitcoinversus.tech/2026/11/30/easydns-data-breach-aws-access-keys-email-password-hashes-november-2026/">easyDNS breach report</a> demonstrates, protecting credentials and management access remains an operational priority. Version 3.34.0 offers a useful platform for evaluating new remote graphics and transport capabilities, but production adoption requires compatibility and security validation.</p>
<!-- /wp:paragraph -->
