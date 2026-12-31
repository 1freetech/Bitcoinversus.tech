---
title: "Argentum AI Brings NVIDIA B300 GPUs to Boulder in $630 Million Data Center Deal"
date: 2026-11-26
published: "2026-11-26T05:35:53"
modified: "2026-11-26T05:35:53"
wordpress_post_id: 35544
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/argentum-ai-kyndryl-boulder-10mw-nvidia-b300-630-million-2026/"
featured_media_id: 35542
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A data center originally developed for enterprise computing is gaining a new role in artificial intelligence inference. On November 17, 2026, <a href="https://www.kyndryl.com/us/en/about-us/news/2026/11/argentum-ai-deal">Kyndryl and Argentum AI announced</a> a 20-year collaboration valued at $630 million, initially covering 10 megawatts of capacity at Kyndryl’s existing Boulder, Colorado facility. Argentum is installing NVIDIA B300 systems, according to the companies. Deployment is underway, but the announcement does not establish that the entire contracted capacity is operational.</p>



<p class="wp-block-paragraph">The agreement illustrates how an established enterprise facility can become part of a GPU cloud provider’s infrastructure without requiring a new campus. A separate <a href="https://www.datacenterdynamics.com/en/news/argentum-ai-and-kyndryl-ink-630m-ai-infrastructure-deal/">Data Center Dynamics report</a> identifies the location as a former IBM data center. The named partners have not disclosed the identity of the flagship inference customer.</p>



<h2 class="wp-block-heading">Why inference needs more than GPUs</h2>



<p class="wp-block-paragraph">Inference infrastructure executes trained models to produce responses or other outputs. Long prompts, concurrent requests and large model weights place substantial demands on accelerator memory, memory bandwidth and network communication. Serving a model across multiple accelerators can require moving intermediate results between devices. Network latency, congestion and scheduling therefore affect how efficiently computing hardware serves requests.</p>



<p class="wp-block-paragraph">NVIDIA’s <a href="https://www.nvidia.com/en-us/data-center/dgx-b300/">DGX B300 product documentation</a> describes a Blackwell Ultra platform designed for inference and other AI workloads. The Boulder announcement does not specify the exact server configuration, accelerator count, networking topology or measured token throughput. It would be premature to estimate the number of deployed GPUs from the announced capacity alone.</p>



<p class="wp-block-paragraph">For hardware context, <a href="https://www.youtube.com/watch?v=NmPwYCVtDnA">CoreWeave’s HGX B300 engineering video</a> shows a separate installation, not the Argentum deployment.</p>



<h2 class="wp-block-heading">Power delivery and concurrent maintainability</h2>



<p class="wp-block-paragraph">Kyndryl describes the environment as Tier III. Concurrent maintainability means infrastructure components and distribution paths can be taken out of service for planned maintenance without interrupting the critical environment when the design and operating procedures support it. It does not mean that every fault is harmless or that uninterrupted application availability is guaranteed.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="630" height="420" data-attachment-id="35543" data-permalink="https://bitcoinversus.tech/ibm-briefing-center-project-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?fit=630%2C420&amp;ssl=1" data-orig-size="630,420" data-comments-opened="1" data-image-meta="{&quot;aperture&quot;:&quot;8&quot;,&quot;credit&quot;:&quot;Robert I. Larsen&quot;,&quot;camera&quot;:&quot;Canon EOS-1D Mark II&quot;,&quot;caption&quot;:&quot;New IBM \&quot;Green\&quot; data center and facilities in Boulder, CO. Commissioned by Mike Swedbergh from the IBM Boulder Customer Briefing Center.&quot;,&quot;created_timestamp&quot;:&quot;1209489481&quot;,&quot;copyright&quot;:&quot;\u00a92008 Robert I. Larsen. ALL RIGHTS RESERVED.&quot;,&quot;focal_length&quot;:&quot;17&quot;,&quot;iso&quot;:&quot;100&quot;,&quot;shutter_speed&quot;:&quot;0.6&quot;,&quot;title&quot;:&quot;IBM Briefing Center Project&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="Boulder data center battery room — archival IBM photograph" data-image-description="" data-image-caption="&lt;p&gt;New IBM &amp;#8220;Green&amp;#8221; data center and facilities in Boulder, CO. Commissioned by Mike Swedbergh from the IBM Boulder Customer Briefing Center.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?fit=630%2C420&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?resize=630%2C420&#038;ssl=1" alt="Archival IBM battery room with electrical cabling and battery banks" class="wp-image-35543" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?w=630&amp;ssl=1 630w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/boulder-ibm-kyndryl-battery-room-archival.jpg?resize=300%2C200&amp;ssl=1 300w" sizes="auto, (max-width: 630px) 100vw, 630px" /><figcaption class="wp-element-caption">Historical Boulder data center battery room, 2008. Photograph: Robert I. Larsen, commissioned by IBM, via <a href="https://baxtel.com/data-center/kyndryl-boulder">Baxtel</a>. Not evidence of the present GPU installation.</figcaption></figure>



<p class="wp-block-paragraph">Adapting an existing facility to accelerator workloads requires engineers to evaluate rack-level power distribution, upstream electrical protection, cooling capacity, fiber connectivity and the behavior of redundant systems under load. Modern high-density racks may require changes to distribution and heat rejection even when a facility has sufficient aggregate electrical capacity. The parties have not published a detailed retrofit specification.</p>



<h2 class="wp-block-heading">What the contract figures actually mean</h2>



<p class="wp-block-paragraph">Dividing the announced $630 million value by the 20-year term yields an arithmetic average of $31.5 million per year. That calculation is not an annual payment schedule, revenue forecast or GPU rental price. The agreement may contain payment structures and commercial obligations that were not publicly disclosed.</p>



<p class="wp-block-paragraph">For scale, a continuous 10 MW electrical draw over a 365-day year would consume 87.6 GWh. Actual consumption depends on utilization and the measurement boundary. The announcement does not establish whether the capacity refers specifically to critical IT load or total facility input, so neither power usage effectiveness nor actual electricity use can be inferred.</p>



<p class="wp-block-paragraph">The agreement belongs alongside recent coverage of <a href="https://bitcoinversus.tech/2026/11/25/panattoni-project-flyer-ohio-300mw-data-center-reclaimed-water-2026/">Project Flyer’s proposed Ohio campus</a>, <a href="https://bitcoinversus.tech/2026/11/25/kepler-0130-kubernetes-ai-workload-gpu-energy-monitoring-2026/">Kepler’s workload energy monitoring</a>, <a href="https://bitcoinversus.tech/2026/11/25/spp-price-adaptive-load-service-25-mwh-bitcoin-ai-flexible-grid-2026/">flexible computing loads in Southwest Power Pool</a> and <a href="https://bitcoinversus.tech/2026/11/25/kubevirt-cncf-graduation-vms-gpu-ai-kubernetes-open-source-2026/">KubeVirt’s support for virtualized AI infrastructure</a>. The next meaningful evidence from Boulder would be commissioned capacity, customer acceptance and measured inference performance.</p>



<p class="wp-block-paragraph">Featured photograph: historical cooling equipment at the IBM Boulder data center, photographed in 2008 by Robert I. Larsen, commissioned by IBM, via <a href="https://baxtel.com/data-center/kyndryl-boulder">Baxtel</a>. It does not depict the 2026 GPU deployment.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Optional BitcoinVersus.Tech research support QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Optional research support.</figcaption></figure>
