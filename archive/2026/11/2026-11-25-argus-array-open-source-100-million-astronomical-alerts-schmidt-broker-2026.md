---
title: "Astronomers Build Open-Source Software to Process 100 Million Cosmic Alerts a Night"
date: 2026-11-25
published: "2026-11-25T21:12:36"
modified: "2026-12-17T07:19:34"
wordpress_post_id: 35520
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/argus-array-open-source-100-million-astronomical-alerts-schmidt-broker-2026/"
featured_media_id: 35519
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A stellar explosion can become scientifically valuable for only a brief period before its earliest signals fade. Astronomers therefore need more than powerful cameras: they need software capable of deciding which observations deserve immediate attention. On November 20, 2026, the <a href="https://cse.umn.edu/physics/news/university-minnesota-leading-international-effort-identify-rare-cosmic-events">University of Minnesota announced</a> a Schmidt Sciences award supporting an open-source system designed to analyze up to 100 million astronomical alerts nightly. The figure describes a development target, not verified operational throughput.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=L7DEzKEKmAc">Rubin Observatory’s astronomical alert packet visualization</a> illustrates the data-processing challenge.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/L7DEzKEKmAc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Rubin Observatory&#8217;s February 2026 visualization of astronomical alert packets. Earlier footage illustrates the data-processing problem, not the new Schmidt broker.</figcaption></figure>



<h2 class="wp-block-heading">A camera made from 1,212 telescopes</h2>



<p class="wp-block-paragraph">The software will support the Eric and Wendy Schmidt Observatory System, including the Argus Array under development at UNC-Chapel Hill. The <a href="https://symposium.schmidtobservatorysystem.org/system/">system&#8217;s technical overview</a> specifies 1,212 small telescopes, collectively observing 8,000 square degrees at once. Its planned combined collecting area is comparable to an eight-meter-class telescope, although combining separate apertures does not confer the angular resolution of a single eight-meter mirror.</p>



<p class="wp-block-paragraph">Instead of pointing one instrument at successive patches of sky, Argus distributes its field of view across many cameras. The <a href="https://uncasf.org/unc-chapel-hill-researchers-developing-the-worlds-largest-sky-survey-telescope/">UNC engineering description</a> estimates a 122-gigapixel combined image and incoming data rates reaching two terabits per second. At sustained peak rate, that equals 250 gigabytes per second, before overhead, compression or selective retention. Actual volumes depend on observing cadence and the pipeline configuration.</p>



<h2 class="wp-block-heading">From pixels to actionable alerts</h2>



<p class="wp-block-paragraph">An alert broker receives records of detected changes rather than treating every raw image as a new event. Image-processing software can compare current observations with reference imagery, identify differences, and produce compact records. Brokers then enrich those records with catalog matches, brightness histories and machine-learning classifications. A changing star, moving asteroid or instrumental artifact may generate notifications; none automatically constitutes a novel discovery.</p>



<p class="wp-block-paragraph">The team builds upon BOOM, the Burst and Outburst Observations Monitor. <a href="https://gcn.nasa.gov/missions/boom">NASA&#8217;s General Coordinates Network</a> describes how the existing BOOM software powers Babamul, a multi-survey broker handling observations from ZTF and Rubin. A <a href="https://www.ipac.caltech.edu/publication/2026PASP..138f4503J">June 2026 research publication</a> documents the earlier system. The new <a href="https://experts.umn.edu/en/projects/schmidt-observatory-system-broker-a-low-latency-multi-streamintel/">Schmidt Observatory System Broker project</a> extends the effort toward additional instruments and streams.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=Zv22_Amsreo">Rubin Observatory’s First Look presentation</a> provides historical context for large-scale survey astronomy.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Zv22_Amsreo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Rubin Observatory&#8217;s June 2025 First Look presentation. Historical material provides context for large-scale survey astronomy.</figcaption></figure>



<h2 class="wp-block-heading">What 100 million alerts means for computing</h2>



<p class="wp-block-paragraph">Assuming a ten-hour observing window, 100 million alerts would average approximately 2,778 records per second. Bursts could exceed the average substantially. If each record hypothetically occupied 10 kilobytes, the nightly stream would contain one terabyte of alert data, excluding replication and database indexes. The assumed record size is illustrative, not a measured specification.</p>



<p class="wp-block-paragraph">The challenge includes maintaining low latency under bursty workloads, preserving provenance and avoiding missed rare signals. Related infrastructure concepts appear in our reporting on <a href="https://bitcoinversus.tech/2026/11/25/kepler-0130-kubernetes-ai-workload-gpu-energy-monitoring-2026/">Kubernetes workload energy monitoring</a>, <a href="https://bitcoinversus.tech/2026/11/25/kubevirt-cncf-graduation-vms-gpu-ai-kubernetes-open-source-2026/">open-source KubeVirt infrastructure</a>, <a href="https://bitcoinversus.tech/2026/11/25/stratoweave-open-source-yang-network-orchestration-2026/">network configuration orchestration</a> and <a href="https://bitcoinversus.tech/2026/11/25/gputaskman-open-source-gpu-task-manager-vram-local-ai-2026/">GPU memory observability</a>.</p>



<h2 class="wp-block-heading">Speed without sacrificing scientific judgment</h2>



<p class="wp-block-paragraph">Rubin Observatory already provides a practical comparison: its <a href="https://rubinobservatory.org/explore/how-rubin-works/technology">technical overview</a> anticipates up to seven million alerts per night. The Argus broker target concerns a different instrument and broader architecture, so the figures are not a controlled performance comparison. The new system must demonstrate classification quality, reliability and follow-up usefulness as well as throughput. Open software and data could help independent researchers evaluate those results.</p>



<p class="wp-block-paragraph">Further context: <a href="https://www.linkedin.com/posts/schmidt-sciences_aas247-activity-7414794951554846720-VMTb">Schmidt Sciences&#8217; original social announcement of the observatory system</a>.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
