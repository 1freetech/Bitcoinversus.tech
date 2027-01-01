---
post_id: 37593
title: "Georgia’s Silk Cloud Plans NVIDIA HGX B300 AI Infrastructure for 2027"
date: "2026-11-29T18:09:55"
modified: "2026-12-29T15:29:08"
permalink: "https://bitcoinversus.tech/2026/11/29/georgia-silk-cloud-nvidia-hgx-b300-ai-infrastructure-2027-october-2026/"
categories: [12374,5177360,6]
featured_media: 63975
status: publish
public_body_sha256: "2958e84a5cc517bb36bc540030b6d986adbd593f64669299794cd7fa3876d0b9"
---


<p class="wp-block-paragraph">Silk Cloud, a subsidiary of Georgian telecommunications provider Silknet, signed an agreement to deploy NVIDIA Blackwell Ultra computing infrastructure supplied by HPE. <a href="https://bm.ge/en/news/silknet-to-bring-nvidia-ai-infrastructure-to-georgia">Business Media Georgia</a> reported the announcement on October 21, 2026, and <a href="https://www.datacenterdynamics.com/en/news/georgias-silk-cloud-deploys-nvidia-blackwell-ultra-gpus/">Data Center Dynamics</a> followed on October 24. The proposed cloud service is scheduled for 2027, contingent on authorizations. The project differs from the operational GPU installation examined in our <a href="https://bitcoinversus.tech/2026/11/25/sato-quebec-bitcoin-mine-datum-b300-ai-servers-26-days-2026/">Québec mining-to-AI infrastructure report</a>: Silk Cloud has announced an agreement rather than demonstrated live compute capacity.</p>



<h2 class="wp-block-heading">Eight GPUs form the basic compute node</h2>



<p class="wp-block-paragraph">Silk Cloud selected the HGX B300 platform. NVIDIA&#8217;s <a href="https://docs.nvidia.com/enterprise-reference-architectures/hgx-ai-factory/latest/components.html">reference architecture</a> describes an eight-GPU baseboard linked through NVLink. The high-bandwidth interconnect allows accelerators to exchange intermediate tensors during distributed model execution. A larger cluster connects multiple servers using a separate network fabric; the bandwidth and latency of that fabric affect synchronization during training. The reference architecture includes high-speed Ethernet interfaces and remote direct memory access, but the Georgian operator has not disclosed its final network topology.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="2977" height="3021" data-attachment-id="37591" data-permalink="https://bitcoinversus.tech/hgx-b200-predecessor-board/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?fit=2977%2C3021&amp;ssl=1" data-orig-size="2977,3021" data-comments-opened="1" data-image-title="HGX B200 predecessor board — Pokiiri" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?fit=1009%2C1024&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=2977%2C3021&#038;ssl=1" alt="Eight-GPU HGX B200 predecessor board, not the B300" class="wp-image-37591" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?w=2977&amp;ssl=1 2977w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=123%2C125&amp;ssl=1 123w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=296%2C300&amp;ssl=1 296w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=768%2C779&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=1009%2C1024&amp;ssl=1 1009w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=1514%2C1536&amp;ssl=1 1514w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=2018%2C2048&amp;ssl=1 2018w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=1200%2C1218&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hgx-b200-predecessor-board.jpg?resize=1320%2C1340&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">HGX B200 predecessor board photographed September 7, 2025. <a href="https://commons.wikimedia.org/wiki/File:Nvidia_DGX-B200-HGX.jpg">Pokiiri / Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. Architectural context only; not the B300 or Georgian deployment.</figcaption></figure>



<p class="wp-block-paragraph">NVIDIA&#8217;s July 2026 reference design specifies up to 2,304 GB of aggregate GPU memory per HGX B300 node. Aggregate memory is distributed across accelerators rather than presented automatically as a single unrestricted allocation. Software partitions model weights, attention caches and intermediate activations according to the workload. As our <a href="https://bitcoinversus.tech/2026/11/29/sakana-namazu-small-30b-nemotron-super-25-benchmarks-november-2026/">Sakana model analysis</a> explains, parameter count alone cannot establish inference throughput or memory requirements. Model precision, batch size and context length also matter.</p>



<p class="wp-block-paragraph"><strong><a href="https://bitcoinversus.tech/wp-content/uploads/2026/11/nvidia-hgx-ai-factory-solution-overview-july-2026.pdf" target="_blank" rel="noopener noreferrer">Read the full PDF ↗</a></strong> — opens separately for full-page scrolling and zoom on mobile.</p>



<div data-wp-interactive="core/file" class="wp-block-file"><object data-wp-bind--hidden="!state.hasPdfPreview" hidden class="wp-block-file__embed" data="https://bitcoinversus.tech/wp-content/uploads/2026/11/nvidia-hgx-ai-factory-solution-overview-july-2026.pdf" type="application/pdf" style="width:100%;height:500px" aria-label="Embed of NVIDIA HGX AI Factory solution overview (July 2026 PDF)."></object><a href="https://bitcoinversus.tech/wp-content/uploads/2026/11/nvidia-hgx-ai-factory-solution-overview-july-2026.pdf">NVIDIA HGX AI Factory solution overview (July 2026 PDF)</a></div>



<p class="wp-block-paragraph"><a href="https://dam-cdn.nvd.orangelogic.com/AssetLink/115n4ga2i4a272852xsn41n53vo68nq7.pdf">Original publisher PDF (NVIDIA)</a>.</p>



<h2 class="wp-block-heading">The electrical and networking infrastructure</h2>



<p class="wp-block-paragraph">Silknet broke ground on a commercial data center in Tbilisi in August 2026. Data Center Dynamics reported that the facility is planned to offer 2 MW of compute capacity. The figure describes the planned facility, not a disclosed GPU-only allocation. Multiplying a power limit by the reciprocal of a GPU power rating would overestimate installation capacity because servers also contain processors, memory, network interfaces and power-conversion components. Facility cooling and electrical distribution introduce additional demand. The company has not disclosed the initial GPU count, rack density or measured power usage effectiveness.</p>



<p class="wp-block-paragraph">Silknet&#8217;s existing fiber infrastructure supplies a foundation for customer connectivity. External fiber connects customers to cloud services, while internal accelerator networking carries distributed computation traffic. Each requires a separate capacity plan. Our <a href="https://bitcoinversus.tech/2026/11/25/cleanspark-washington-georgia-86mw-500mw-ai-campus-2026/">CleanSpark AI campus analysis</a> examines related power constraints in the US state of Georgia, a geographically distinct project.</p>



<p class="wp-block-paragraph"><strong>Background video:</strong> <a href="https://www.youtube.com/watch?v=VBvitjrD9VE">Business Media Georgia, November 3, 2025: Georgia&#8217;s proposed data center and national prospects</a> (Georgian-language reporting). Earlier national infrastructure context, not footage of an installed B300 cluster. The original broadcaster link is provided because in-page playback was not independently verified.</p>



<h2 class="wp-block-heading">Local model development and data residency</h2>



<p class="wp-block-paragraph">Silk Cloud plans to provide training and inference services, including resources for Georgian-language models. Local processing can help organizations satisfy requirements concerning the physical location of stored data, but sovereignty also depends on access control, encryption-key custody, backups, software supply chains and contractual oversight. The presence of local GPUs does not alone guarantee compliance.</p>



<p class="wp-block-paragraph">NVIDIA included Silknet in its <a href="https://nvidianews.nvidia.com/news/nvidia-nokia-and-leading-telecom-operators-turn-networks-into-distributed-intelligence-platforms">October 21 telecommunications infrastructure announcement</a>. Future commissioning evidence should establish installed equipment, available customer capacity and measured service reliability. The country&#8217;s earlier mining industry also warrants a distinction: <a href="https://tfz.ge/statement-by-tbilisi-fiz/">Tbilisi Free Industrial Zone</a> reported in August that crypto mining there had largely ceased. The planned Silk Cloud project is AI infrastructure rather than a verified conversion of those mines. As with <a href="https://bitcoinversus.tech/2026/11/29/gambia-soma-52mwp-solar-40-9mwh-storage-bitcoin-mining-november-2026/">The Gambia&#8217;s planned energy infrastructure</a>, contractual milestones should not be confused with operational measurements.</p>



<p class="wp-block-paragraph">Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:Panorama_of_Tbilisi.jpg">Dudva, Tbilisi panorama, August 8, 2019</a>, cropped, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. City context, not the project site.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support our independent research, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
