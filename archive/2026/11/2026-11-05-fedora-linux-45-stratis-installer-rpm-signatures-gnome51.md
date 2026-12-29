---
title: "Fedora Linux 45 Adds Stratis Installs and Stronger Package Checks"
date: 2026-11-05
published: "2026-11-05T03:36:47"
modified: "2026-11-06T14:03:42"
wordpress_post_id: 29524
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/05/fedora-linux-45-stratis-installer-rpm-signatures-gnome51/"
featured_media_id: 29513
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">The Fedora Project released <strong>Fedora Linux 45 on November 3, 2026</strong>, updating its desktop, server, cloud and container-oriented operating-system editions. The open-source distribution adds installation support for Stratis storage, stricter default RPM package verification and refreshed desktop environments, according to its <a href="https://fedoramagazine.org/announcing-fedora-linux-45/">official release announcement</a>. Fedora 45 is available now, not a beta or a future roadmap.</p>



<p class="wp-block-paragraph">The most significant installer change is native Stratis support in Anaconda. Stratis combines established Linux components, including device-mapper, XFS and LUKS, to manage storage pools, flexible filesystems and optional encryption. During custom graphical installation, administrators can reach the Cockpit storage interface to configure Stratis; automated Kickstart deployments also support it. Fedora does not claim every installation automatically uses Stratis. The distinction matters when planning root filesystems and recovery procedures, subjects related to BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/11/how-linux-boots-uefi-grub-initramfs-kernel-systemd/">guide to UEFI, GRUB and Linux booting</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/09lz67qXEz4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Learn Linux TV&#8217;s November 4, 2026 review of Fedora 45 and the GNOME 51 desktop, including the presenter&#8217;s comparative assessment. Video: Learn Linux TV; independent commentary.</em></p>



<p class="wp-block-paragraph">Fedora 45 also changes the default package-integrity posture. RPM 6.1 enforces cryptographic signature verification at the RPM layer unless administrators explicitly override it. Higher-level package managers already supported signature policies, so the new setting primarily closes gaps in direct RPM workflows. Administrators who build private or unsigned packages should check signing and repository settings before upgrading; a valid signature reduces tampering risk but does not guarantee software is free of vulnerabilities.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="779" height="498" data-attachment-id="29516" data-permalink="https://bitcoinversus.tech/redhat-cockpit-stratis-create-pool-example/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?fit=779%2C498&amp;ssl=1" data-orig-size="779,498" data-comments-opened="1" data-image-title="Cockpit Stratis storage pool configuration — Red Hat documentation" data-image-description="&lt;p&gt;Red Hat Enterprise Linux 9 Cockpit documentation screenshot (not Fedora 45 installer). Illustrative Stratis storage management UI. Source: https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/managing_storage_devices/creating-an-unencrypted-stratis-pool-using-the-web-console_setting-up-stratis-file-systems&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?fit=779%2C498&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?resize=779%2C498&#038;ssl=1" alt="Red Hat Cockpit screen for creating a Stratis pool and choosing block devices" class="wp-image-29516" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?w=779&amp;ssl=1 779w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?resize=125%2C80&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?resize=300%2C192&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/redhat-cockpit-stratis-create-pool-example.png?resize=768%2C491&amp;ssl=1 768w" sizes="auto, (max-width: 779px) 100vw, 779px" /><figcaption class="wp-element-caption"><em>A Cockpit Stratis pool configuration example from <a href='https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/managing_storage_devices/creating-an-unencrypted-stratis-pool-using-the-web-console_setting-up-stratis-file-systems'>Red Hat documentation</a>. The screenshot shows RHEL 9 tooling, not a Fedora 45 installer screen.</em></figcaption></figure>



<p class="wp-block-paragraph">Additional hardening restricts unprivileged kernel process tracing, or ptrace, to limit unauthorized inspection of other processes. Fedora says debugging configurations can restore expected tracing workflows when required. Security is an ongoing maintenance problem, not a one-time installation property, as earlier BitcoinVersus.Tech reporting on a <a href="https://bitcoinversus.tech/2026/10/30/anthropic-claude-linux-kernel-root-access-cve-2026-98432/">Linux kernel privilege-escalation flaw</a> illustrates.</p>



<p class="wp-block-paragraph">On the desktop, Fedora Workstation 45 moves to <strong>GNOME 51</strong>, while the Fedora KDE Plasma Desktop edition ships <strong>Plasma 6.8</strong>. Fedora highlights Wayland improvements and smoother interface behavior, although actual performance depends on graphics drivers, workloads and hardware. Fedora also replaces legacy console handling with kmscon, a userspace terminal solution. The changes complement system diagnostics described in BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/28/linux-command-65-systemd-analyze-linux-os/">systemd-analyze tutorial</a>.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="578" data-attachment-id="29515" data-permalink="https://bitcoinversus.tech/fedora-45-beta-gnome-51-workstation/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?fit=1280%2C722&amp;ssl=1" data-orig-size="1280,722" data-comments-opened="1" data-image-title="Fedora 45 Beta GNOME 51 desktop — September 2026 screenshot" data-image-description="&lt;p&gt;Actual Fedora Linux 45 Beta screenshot, published by LinuxCompatible. The image depicts a September 2026 prerelease build, not the final November release.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?fit=1024%2C578&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=1024%2C578&#038;ssl=1" alt="Fedora Linux 45 beta Workstation GNOME 51 desktop with installer window" class="wp-image-29515" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?w=1280&amp;ssl=1 1280w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=125%2C71&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=768%2C433&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=1024%2C578&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/fedora-45-beta-gnome-51-workstation.webp?resize=1200%2C677&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Fedora Linux 45 prerelease GNOME desktop and installer, captured in September 2026. Screenshot: <a href='https://www.linuxcompatible.org/story/fedora-linux-45-candidate-beta12-released-gnome-51-gcc-162-and-new-installer-features/'>LinuxCompatible</a>; beta imagery, not an image of the final build.</em></figcaption></figure>



<p class="wp-block-paragraph">Developers get newer compiler and runtime packages, including <strong>GCC 16.2, glibc 2.44, LLVM 23 and Go 1.27</strong>, according to the Fedora Project and Red Hat. Such upgrades can unlock language features and newer hardware support while also revealing dependency or toolchain compatibility problems in existing software. Package maintainers and enterprise administrators should test local builds, extensions and scripts instead of treating a major distribution upgrade as risk-free.</p>



<p class="wp-block-paragraph">Fedora&#8217;s release notes also warn that two legacy NetworkManager VPN plugins, vpnc and fortisslvpn, are retiring. Users dependent on either plugin should plan a supported alternative before upgrading. Another Linux distribution took a different path: the newly released <a href="https://bitcoinversus.tech/2026/11/05/opensuse-leap-16-1-traditional-immutable-linux-agama-release/">openSUSE Leap 16.1</a> emphasizes traditional and immutable deployment modes, providing a useful contrast in operating-system design.</p>



<p class="wp-block-paragraph">Fedora&#8217;s next tests are practical: whether Stratis installations handle varied disks reliably, how unsigned third-party packages behave, and whether desktop changes remain stable across graphics and laptop configurations. Users can consult Fedora&#8217;s published known-issues guidance, back up important data, verify installation media and test upgrades before broad deployment. The availability announcement establishes shipped functionality; independent performance or security-benefit measurements still require evidence.</p>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>



<p class="wp-block-paragraph">To donate 5,000 sats, open this page on another screen and scan the QR code below with your mobile Bitcoin wallet. If your wallet supports scanning a saved image, you can save the QR image and scan it from your phone instead.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech original 5,000-satoshi donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition. Verify the receiving address <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> before sending.</em></p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
