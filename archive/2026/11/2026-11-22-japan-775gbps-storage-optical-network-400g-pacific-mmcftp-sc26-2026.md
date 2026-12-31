---
title: "Japan Reaches 775 Gb/s Storage Transfer, Takes 400G Test to Chicago"
date: 2026-11-22
published: "2026-11-22T18:24:33"
modified: "2026-12-17T07:38:27"
wordpress_post_id: 34936
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/japan-775gbps-storage-optical-network-400g-pacific-mmcftp-sc26-2026/"
featured_media_id: 34935
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Japanese researchers have pushed real storage workloads close to the limits of an <strong>800 Gb/s optical connection</strong>, then brought a trans-Pacific follow-up to the SC26 supercomputing conference in Chicago. RIKEN, Japan’s National Institute of Informatics (NII), the University of Tokyo, NTT East and NTT West reported a <strong>775 Gb/s peak</strong> between Kobe and Kashiwa, with rates exceeding 750 Gb/s for several minutes. The domestic measurements were announced on October 30, 2026. A separate end-to-end 400 Gb/s Japan–U.S. disk-transfer experiment was scheduled at SC26 in November, but a final measured international throughput result has not been independently established.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=RPu6kX7LfpA">NTT’s IOWN and All-Photonics Networks overview</a> explains the infrastructure behind high-speed optical networking.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/RPu6kX7LfpA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>NTT&#8217;s official April 2026 explanation of IOWN and All-Photonics Networks. General infrastructure background, not footage of the October storage benchmark.</em></p>



<h2 class="wp-block-heading">Why 775 Gb/s is more interesting than an 800G port</h2>



<p class="wp-block-paragraph">A network interface’s advertised bandwidth does not establish how quickly a large scientific dataset actually moves between storage systems. Disks, software, packet overhead and transport protocols can all limit the result. The Japanese team connected the RIKEN Center for Computational Science in Kobe and the University of Tokyo’s Kashiwa campus over NTT’s All-Photonics Network, or APN, infrastructure. Each research site fed <strong>two 400 Gb/s connections</strong> into the 800 Gb/s intercity optical link.</p>



<p class="wp-block-paragraph">The test ran <strong>two practical storage applications simultaneously</strong>: the Gfarm-based HPCI Shared Storage test environment and NII’s MMCFTP file-transfer tool. The reported 775 Gb/s was their combined peak traffic, not a claim that either application independently sustained 775 Gb/s. Measured against the nominal 800 Gb/s line, 775 ÷ 800 = <strong>96.875%</strong>, rounded to approximately 97% utilization. The group also observed transfer speeds above 750 Gb/s for several minutes rather than continuously throughout the entire testing session.</p>



<h2 class="wp-block-heading">What makes MMCFTP different?</h2>



<p class="wp-block-paragraph">MMCFTP stands for Massively Multi-Connection File Transfer Protocol. NII’s software runs many TCP connections in parallel and adjusts their number to keep data moving at a selected rate across long distances. The protocol can also use multiple network paths. For the Japanese storage experiment, the team deployed servers populated with NVMe solid-state drives; each used one 400GbE connection and four 100GbE interfaces to its local switching fabric.</p>



<p class="wp-block-paragraph">The results demonstrate how software and storage engineering can help exploit fast fiber, not merely how fast an optical transceiver can signal. Related BitcoinVersus.Tech coverage explains <a href="https://bitcoinversus.tech/2026/11/01/optical-transceivers-complete-guide-sfp-qsfp-fiber-links-800g/">optical transceivers and their interfaces</a> and <a href="https://bitcoinversus.tech/2026/11/22/aurcore-aes9000-64-port-800g-51-2tbps-sonic-switch-sc26-2026/">a 64-port 800G data-center switch</a>. A 51.2 Tb/s switch fabric and a 775 Gb/s end-to-end application transfer measure different parts of an infrastructure system.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=bzCGzLSMLok">Techzine’s interview on optical data-center interconnects</a> provides additional context for the networking architecture.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/bzCGzLSMLok?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Techzine&#8217;s August 2026 interview with an NTT representative on All-Photonics Networks and data-center interconnects. Technology context, not a certification of the 775 Gb/s result.</em></p>



<h2 class="wp-block-heading">The next test crosses the Pacific</h2>



<p class="wp-block-paragraph">At SC26, held November 15–20 in Chicago, NII and its partners registered a disk-to-disk trial on a <strong>single end-to-end 400 Gb/s path between Japan and the United States</strong>. The project appears in the official SC26 Network Research Exhibition under demonstration NRE-109. The design builds on Japan’s SINET6 international network and U.S. research connectivity; earlier MMCFTP trials frequently used aggregated 100G circuits or memory-to-memory tests to avoid disk input/output limits.</p>



<p class="wp-block-paragraph">The new experiment addresses a harder question: can actual storage endpoints exploit a high-rate international network rather than just move synthetic traffic between memory buffers? Conference registration and demonstration plans are documented, but the public material checked does not supply an independently verified final 400 Gb/s disk-to-disk throughput result. The <strong>400 Gb/s figure identifies the connection capacity</strong>, not a measured achieved transfer rate.</p>



<h2 class="wp-block-heading">What the results mean for AI and science</h2>



<p class="wp-block-paragraph">Large telescopes, particle-physics experiments and AI research produce datasets that must move among remote computing sites. Faster file movement can shorten delays before analysis and reduce the need to manually ship drives, but no transfer benchmark establishes application cost, power savings or availability on every production network. NTT also reported roughly 20% lower measured latency for the APN test environment compared with the SINET connection in the same evaluation; the comparison is specific to those routes and equipment.</p>



<p class="wp-block-paragraph">Other projects show the growing scale of optical links. Our reporting covers <a href="https://bitcoinversus.tech/2026/11/18/ciena-internet2-800g-coherent-pluggable-2104km-sc26-2026/">an 800G coherent optical trial over 2,104 km</a> and <a href="https://bitcoinversus.tech/2026/11/20/scinet-sc26-volunteers-network-19-6-tbps-2026/">SC26’s volunteer-built research network</a>. The next useful disclosure for the Japan–U.S. experiment is a time-series trace of measured application throughput, storage I/O and network loss over the full international path.</p>



<p class="wp-block-paragraph"><strong>Primary sources:</strong> <a href="https://www.r-ccs.riken.jp/en/outreach/topics/20261030-1/index.html">RIKEN’s October 30 results</a>; <a href="https://www.nii.ac.jp/news/release/2026/1030.html">NII’s experiment report</a>; <a href="https://www.nii.ac.jp/en/news/release/2026/1116.html">NII’s November 16 SC26 announcement</a>; <a href="https://sc26.supercomputing.org/scinet/network-research-exhibition/accepted-nre-demos/">SC26 accepted network research demonstrations</a>.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech voluntary support QR code for independent research" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
