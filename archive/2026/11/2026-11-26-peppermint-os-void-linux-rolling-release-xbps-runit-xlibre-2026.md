---
title: "Peppermint OS Adds a Rolling-Release Void Linux Edition"
date: 2026-11-26
published: "2026-11-26T07:36:13"
modified: "2026-12-17T07:20:14"
wordpress_post_id: 35628
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/peppermint-os-void-linux-rolling-release-xbps-runit-xlibre-2026/"
featured_media_id: 35627
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Peppermint OS introduced its first Void Linux-based edition on November 24, 2026, expanding the desktop distribution beyond its established Debian and Devuan foundations. The <a href="https://peppermintos.com/2026/11/peppermint-os-void-loaded-release/">official announcement</a> describes a rolling-release alternative equipped with the Xfce desktop, XLibre display server and an updated collection of graphical management utilities. The developers intend to maintain the existing distribution families alongside the new edition.</p>


<p class="wp-block-paragraph">The <a href="https://www.youtube.com/watch?v=PRoCd7PS0BE">June 2026 Peppermint OS virtual-machine demonstration</a> illustrates the earlier desktop environment.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/PRoCd7PS0BE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">June 2026 Peppermint OS virtual-machine demonstration. Historical context, not a benchmark of the November Void edition.</figcaption></figure>



<h2 class="wp-block-heading">A different foundation underneath a familiar desktop</h2>



<p class="wp-block-paragraph">A Linux distribution combines the kernel with system libraries, package repositories, service management and user-facing applications. Two systems can look similar on the desktop while relying on substantially different infrastructure. Peppermint&#8217;s Void edition changes the underlying software distribution and maintenance model while keeping a recognizable desktop environment.</p>



<p class="wp-block-paragraph">The <a href="https://docs.voidlinux.org/">Void Linux Handbook</a> describes an independently developed rolling distribution using the XBPS package manager and runit service supervisor. A rolling distribution receives incremental package updates instead of requiring periodic migrations between major stable releases. XBPS checks package dependencies during transactions, while runit manages processes and can restart supervised services when they exit.</p>



<p class="wp-block-paragraph">Users accustomed to Debian&#8217;s APT commands and systemd management on many Linux installations will need to learn the corresponding tools. Existing scripts that assume particular package names, repository formats or service definitions may require adaptation. Rolling updates can deliver newer software continuously, but administrators still need to evaluate compatibility before deploying updates to important workstations.</p>



<h2 class="wp-block-heading">A full desktop on a musl foundation</h2>



<p class="wp-block-paragraph">The project&#8217;s <a href="https://sourceforge.net/p/peppermintos/pepwiki/BuildDate/">November 24 build ledger</a> records 720 packages and an installation image measuring 4,859,817,984 bytes, approximately 4.53 GiB. The release is the Loaded edition, containing applications such as LibreOffice, Firefox, VLC and GIMP. A smaller Flagship edition remains planned.</p>



<p class="wp-block-paragraph">The build targets 64-bit x86 computers and uses musl rather than the GNU C Library. Both libraries implement fundamental interfaces used by native programs, but binaries designed around glibc may require rebuilding or a compatible environment to run on musl. Users dependent on proprietary applications should check compatibility before moving their primary workstation. The installation image size alone does not establish idle memory consumption or runtime performance.</p>


<p class="wp-block-paragraph">The <a href="https://www.youtube.com/watch?v=kkXXWAGegUo">Void Linux installation and setup tutorial</a> explains the XBPS package manager, runit and networking.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kkXXWAGegUo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Void Linux installation and first-time setup tutorial, covering XBPS, runit and networking. Background on the underlying distribution, not the Peppermint installer.</figcaption></figure>



<h2 class="wp-block-heading">Display software and installation engineering</h2>



<p class="wp-block-paragraph">Peppermint&#8217;s developers also selected XLibre for desktop display services and built their own ISO construction system. The customized installer image allows the team to assemble its preferred packages and configuration independently of Void&#8217;s standard image-building workflow. An updated graphical software center and system information utilities accompany the release. <a href="https://linuxiac.com/peppermint-os-launches-its-first-void-linux-based-release/">Linuxiac&#8217;s release coverage</a> also identifies Linux 6.18 LTS as the kernel foundation.</p>



<p class="wp-block-paragraph">Related reporting includes <a href="https://bitcoinversus.tech/2026/11/18/rocky-linux-10-3-post-quantum-security-server-tools-2026/">Rocky Linux 10.3</a>, <a href="https://bitcoinversus.tech/2026/11/22/amdxdna-open-source-linux-npu-driver-1-0-npu10-npu11-2026/">AMD&#8217;s open-source Linux NPU driver</a>, <a href="https://bitcoinversus.tech/2026/11/15/linux-command-68-systemd-cgls-service-process-tree-inspection/">Linux service tree inspection</a> and <a href="https://bitcoinversus.tech/2026/11/19/steam-linux-3-95-percent-october-2026-hardware-survey-waffle-chart-30/">Linux adoption in Steam&#8217;s hardware survey</a>.</p>



<p class="wp-block-paragraph">PepVoid offers a different combination of desktop usability and operating-system maintenance. Its practical suitability will depend on application compatibility, driver support and update reliability on individual computers. Readers evaluating the release should test a live session or virtual machine before replacing an existing system.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
