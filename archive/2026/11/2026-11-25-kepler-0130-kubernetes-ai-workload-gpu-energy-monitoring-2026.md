---
title: "Kepler Tracks How Much Energy AI Workloads Use in Kubernetes"
date: 2026-11-25
published: "2026-11-25T20:10:17"
modified: "2026-12-17T13:37:48"
wordpress_post_id: 35461
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/kepler-0130-kubernetes-ai-workload-gpu-energy-monitoring-2026/"
featured_media_id: 35462
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">An AI server can report its total electrical consumption without revealing which model, service or container caused the demand. The open-source Kepler project tackles that accounting problem inside Kubernetes. Its <a href="https://newreleases.io/project/github/sustainable-computing-io/kepler/release/v0.13.0">November 6, 2026, version 0.13.0 release</a> improves GPU telemetry configuration, deployment security and dashboard distribution, giving infrastructure engineers more practical tools for investigating workload energy.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=9BufrzZGPZA">CNCF’s energy-aware AI inference demonstration</a> illustrates Kepler monitoring an ONNX classifier on edge Kubernetes.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/9BufrzZGPZA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>CNCF conference demonstration: energy-aware AI inference on edge Kubernetes using Kepler and an ONNX image classifier. Recorded before v0.13.0.</em></p>



<h2 class="wp-block-heading">Where the watts actually go</h2>



<p class="wp-block-paragraph">Kubernetes schedules applications as pods, but application boundaries do not correspond neatly to electrical circuits. Multiple workloads can share one processor or accelerator while the same chassis powers memory, fans and networking equipment. A rack power distribution unit can measure incoming electricity; assigning individual portions of that consumption to software requires additional information.</p>



<p class="wp-block-paragraph">Kepler combines available hardware energy telemetry with operating-system resource information. Its <a href="https://www.cncf.io/blog/2026/06/30/kepler-re-architected-improved-power-accuracy-and-a-community-call-to-action/">June architecture update</a> explains why maintainers moved away from the original eBPF implementation: process attribution errors, elevated privileges and maintenance complexity. The newer design associates Linux process utilization with Kubernetes workloads and exports measurements and attributed values to Prometheus. Grafana can display the resulting time series.</p>



<h2 class="wp-block-heading">What changed in November</h2>



<p class="wp-block-paragraph">The new release makes the lifetime of cached NVIDIA Data Center GPU Manager (DCGM) readings configurable. That setting helps operators control the freshness of collected GPU information. A shorter cache lifetime can increase polling activity; a longer lifetime can obscure rapid changes. The appropriate interval depends on the application and collection overhead.</p>



<p class="wp-block-paragraph">The Helm chart also distributes Grafana dashboards through ConfigMaps for sidecar discovery and permits additional configuration for Redfish integration. Redfish can expose management-controller telemetry on compatible servers. Both Helm and Kustomize deployment manifests now default to an unprivileged DaemonSet, although access to particular sensors can still require specific permissions and configuration.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=tD3mrUGSlIM">The CNCF presentation on Kepler energy observability</a> explains the earlier integration with Prometheus and Grafana.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/tD3mrUGSlIM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>CNCF archival presentation on energy observability with Kepler, Prometheus and Grafana. The talk describes earlier project architecture and is included as historical background.</em></p>



<h2 class="wp-block-heading">From electricity to useful AI output</h2>



<p class="wp-block-paragraph">Consider two hypothetical inference configurations. One averages 400 watts for 100 seconds and completes 1,000 requests, consuming 40,000 joules, or 40 joules per request. Another averages 300 watts for 150 seconds and completes the same 1,000 requests, consuming 45,000 joules, or 45 joules per request. The lower-power configuration therefore uses 12.5% more energy per completed request. Neither figure is a Kepler benchmark.</p>



<p class="wp-block-paragraph">Engineers can combine energy metrics with application throughput, latency and output quality to evaluate model quantization, batch sizes and accelerator utilization. Energy consumed per successful request offers a more useful comparison than peak wattage alone, provided the measurement boundary and workload remain consistent.</p>



<h2 class="wp-block-heading">The limits of software-based measurement</h2>



<p class="wp-block-paragraph">Estimated workload energy is not equivalent to a calibrated billing meter. Shared devices, idle power allocation, unsupported sensors and virtualized environments can affect accuracy. Facility cooling, power conversion losses and other equipment may sit outside a node&#8217;s measurement boundary. The project maintains <a href="https://github.com/sustainable-computing-io/kepler">Apache-2.0 source code</a> and remains a <a href="https://www.cncf.io/projects/kepler/">CNCF Sandbox project</a>; its maintainers encourage comparisons against physical meters rather than assuming universal accuracy.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech coverage examines <a href="https://bitcoinversus.tech/2026/11/25/kubevirt-cncf-graduation-vms-gpu-ai-kubernetes-open-source-2026/">KubeVirt GPU infrastructure</a>, <a href="https://bitcoinversus.tech/2026/11/10/red-hat-openshift-5-ai-troubleshooting-quantum-security-lifecycle-2026/">OpenShift AI operations</a>, <a href="https://bitcoinversus.tech/2026/11/08/nvidia-dsx-os-gpu-cluster-testing-automated-recovery-2026/">NVIDIA GPU-cluster recovery</a>, and <a href="https://bitcoinversus.tech/2026/11/25/panattoni-project-flyer-ohio-300mw-data-center-reclaimed-water-2026/">data center utility infrastructure</a>. Kepler adds a complementary software-level view, helping operators investigate efficiency without claiming that monitoring alone reduces electricity consumption.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>


<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech research-support QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
