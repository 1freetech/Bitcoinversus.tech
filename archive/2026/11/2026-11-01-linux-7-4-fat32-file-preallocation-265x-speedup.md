---
title: "Linux 7.4 Speeds Up FAT32 File Preallocation by Up to 265×"
date: 2026-11-01
published: "2026-11-01T08:47:46"
modified: "2026-11-01T08:47:46"
wordpress_post_id: 27790
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/01/linux-7-4-fat32-file-preallocation-265x-speedup/"
featured_media_id: 27787
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Linux kernel developers have merged a FAT32 allocation improvement for Linux 7.4 that accelerated one file-space reservation benchmark by <strong>265.4 times</strong>. The change, developed by Matheus Alves de Almeida and reported by <a href="https://www.phoronix.com/news/Linux-7.4-Faster-FAT32">Phoronix on October 29</a>, targets a narrow but costly path in a filesystem still widely used on removable storage and boot partitions.</p>



<p class="wp-block-paragraph">FAT32 normally tracks files through chains of disk clusters. Under the previous implementation, the Linux <code>fallocate()</code> path could allocate those clusters one at a time when applications reserved space using <code>FALLOC_FL_KEEP_SIZE</code>, which keeps the visible file size unchanged. The <a href="https://prodcs.lwn.net/Articles/1099290/">upstream patch series</a> permits multiple clusters to be assigned in a single operation.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/SCalxPHeB3w?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Ian Carey explains how FAT32 cluster chains work and how they are parsed in embedded systems.</em></figcaption></figure>



<h2 class="wp-block-heading">What the 265× Benchmark Actually Measured</h2>



<p class="wp-block-paragraph">In <a href="https://lkml.iu.edu/hypermail/linux/kernel/2610.1/07310.html">benchmarks published by the patch author</a>, a loop reserving space for 16 files of 16 MiB each on synchronously mounted FAT32, using 4,096-byte clusters, fell from <strong>92.489 seconds to 0.348 seconds</strong>. Tests ran in QEMU/KVM with virtio-blk storage and <code>cache=none</code>. Other configurations showed smaller gains, including 5.3× for one nonsynchronous test.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="675" data-attachment-id="27785" data-permalink="https://bitcoinversus.tech/linux-fat32-preallocation-92sec-vs-0-348sec/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?fit=1200%2C675&amp;ssl=1" data-orig-size="1200,675" data-comments-opened="1" data-image-title="Linux 7.4 FAT32 file preallocation before vs after — sourced benchmark" data-image-description="&lt;p&gt;Recreated comparison using Matheus Alves de Almeida&amp;#8217;s Linux FAT driver patch benchmarking in Linux kernel mailing list, October 12, 2026; 16 files × 16 MiB, 4096-byte clusters, synchronous FAT32 mount, QEMU/KVM virtio-blk cache=none. Source https://lkml.iu.edu/hypermail/linux/kernel/2610.1/07310.html&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?resize=1200%2C675&#038;ssl=1" alt="Benchmark bar chart: 92.489 seconds before and 0.348 seconds after a Linux FAT32 allocation patch on a specific synchronous-mount test" class="wp-image-27785" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux-fat32-preallocation-92sec-vs-0.348sec.png?resize=1024%2C576&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>FAT32 preallocation test: 16 files of 16 MiB each, 4 KiB clusters, synchronous mount. Times and test conditions: Matheus Alves de Almeida, <a href="https://lkml.iu.edu/hypermail/linux/kernel/2610.1/07310.html">Linux kernel mailing list</a>, October 12, 2026. Lower is better; results are not general file-copy speeds.</em></figcaption></figure>



<p class="wp-block-paragraph">That distinction matters: the 265.4× result is <strong>not</strong> a universal increase in USB transfer, read or write speed. It measures a particular preallocation operation. Applications that do not use this code path may see little or no benefit. The improvement also does not remove FAT32’s roughly 4 GiB maximum individual-file size or give it the recovery features described in our <a href="https://bitcoinversus.tech/2026/10/09/what-is-filesystem-journaling-linux-crash-recovery/">filesystem journaling explainer</a>.</p>



<h2 class="wp-block-heading">Why an Old Filesystem Still Matters</h2>



<p class="wp-block-paragraph">FAT32 remains relevant to USB drives, memory cards and the EFI startup environment discussed in our guide to <a href="https://bitcoinversus.tech/2026/10/11/how-linux-boots-uefi-grub-initramfs-kernel-systemd/">how Linux boots</a>. Administrators can compare formatting options using our <a href="https://bitcoinversus.tech/2025/05/12/command-17-mkfs-linux-os/"><code>mkfs</code> lesson</a> and <a href="https://bitcoinversus.tech/2025/06/21/comman-24-gparted-linux-os/">GParted walkthrough</a>; Linux also has separate mechanisms for <a href="https://bitcoinversus.tech/2026/10/09/what-is-linux-page-cache-ram-file-access/">caching file data</a> and tracking <a href="https://bitcoinversus.tech/2026/10/09/it-what-is-inode-linux-file-metadata/">file metadata</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_h30HBYxtws?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>ExplainingComputers compares FAT32, exFAT, NTFS and ext4, including their practical trade-offs.</em></figcaption></figure>



<p class="wp-block-paragraph">The kernel change is particularly relevant to developers working with disk images and <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-hypervisor-virtual-machines-physical-server/">virtualized systems</a> where space reservation can dominate an operation. The reported figures are developer benchmarks, not independent end-user tests. As Linux 7.4 reaches downstream distributions, administrators should check their vendor kernel version and benchmark their own workloads rather than expect every FAT32 device to become hundreds of times faster.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech Editor’s Note: We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please scan the QR code to donate (For the best results, scan the QR code on a Laptop or larger screen).</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech QR code for 5,000-satoshi Bitcoin donations" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech original 5,000-sat donation QR code.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>Reference donation: <strong>5,000 sats</strong>. Bitcoin address: <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong>. On a mobile device, open the QR image on another screen to scan it, or copy and verify the address in your wallet. On desktop, scan the QR code with your phone wallet and verify the recipient before sending.</em></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
