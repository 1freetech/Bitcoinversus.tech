# Bentaus Deploys 2,560-GPU Ethernet Fabric, Reports 30% GPU Power Cut With 97% Throughput

WordPress ID: 38356
Status: publish
Published: 2026-11-30T22:05:53
Canonical: https://bitcoinversus.tech/2026/11/30/bentaus-drivenets-2560-gpu-ethernet-fabric-power-throughput-november-2026/
Featured media: 38358
Pro beat #4 — Data Centers, Networking & Fiber Optics. Editor requested publication. WordPress readback confirms published status, original X blockquote and YouTube iframe, four internal links. Cover metadata 1200 × 630; original watermark absent from generation request and not established. Public visual inspection and actual playback unverified. Official diagram inspected through web but import rejected HTTP 403; not embedded. Prior post 38328 public page and image retrieval failed; reader-visible QA remains open. All 100 SmartChart types reviewed; no numerical table. No other rotation modified.

<!-- wp:paragraph -->
<p>Bentaus and DriveNets announced on November 12 that a production-oriented AI cluster in Boca Raton, Florida, can reduce GPU power while preserving most of its token throughput. The <a href="https://drivenets.com/news/bentaus-deploys-drivenets/">joint announcement</a> reports a 30% reduction in GPU power with 97% of baseline output retained. The companies described their deployment at Supercomputing 2026 in Chicago. The network architecture offers an engineering counterpart to our <a href="https://bitcoinversus.tech/2026/11/30/krafton-raon-1-mini-256k-context-24gb-gpu-november-2026/">coverage of memory-efficient inference</a>: computational efficiency also depends on the infrastructure connecting accelerators.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>DriveNets announced its joint deployment in the following November 12 social post:</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://twitter.com/drivenets/status/2120888374001094751[/embed]
<!-- /wp:shortcode -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A rail-optimized Ethernet fabric</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The <a href="https://drivenets.com/resources/neocloud-case-study-optimal-ai-performance-per-watt-for-amd-instinct-clusters-and-drivenets-ai-fabric/">deployment case study</a> describes 2,560 AMD Instinct MI325X accelerators in 320 eight-GPU compute nodes. Five groups of 64 nodes form the scalable units. The accelerator network uses 40 leaf and 32 spine switches. Each GPU has a 400 Gb/s connection to its assigned rail, while leaf-to-spine links operate at 800 Gb/s. The published design matches aggregate leaf uplink capacity to downlink capacity rather than deliberately oversubscribing the leaf layer.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Rail optimization groups corresponding accelerator connections from different servers. Keeping communication paths predictable can simplify collective operations, which exchange information among accelerators during distributed computation. Matching nominal link capacities does not guarantee congestion-free operation: traffic patterns, collective scheduling, network interface configuration and software remain consequential.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Network and power orchestration address different bottlenecks</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>DriveNets describes coordinated optimization of its switches, network interfaces and AMD's collective communication software. Bentaus uses Ziani software to adjust accelerator and CPU power according to grid conditions. The design separates the task of moving data efficiently from the task of controlling computational power. Our <a href="https://bitcoinversus.tech/2026/11/18/arista-r4-25-6-tbps-optical-distributed-ai-inference-2026/">Arista distributed inference report</a> examines a related network engineering challenge, although inter-site connectivity and intra-cluster collective communication operate at different scales.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following technical presentation explains the broader role of Ethernet fabrics in distributed AI systems:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=5LC-bnxHhvc","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=5LC-bnxHhvc
</div><figcaption class="wp-element-caption">Arista presentation at OFC 2026, illustrating AI network architecture; not footage of the Bentaus deployment. <a href="https://www.youtube.com/watch?v=5LC-bnxHhvc">Watch at source.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Power, throughput and energy per token are separate quantities</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Using the joint announcement's rounded figures, normalized GPU energy per token would be 0.70 divided by 0.97, or approximately 0.722 of baseline, assuming identical measurement boundaries. That implies a roughly 27.8% reduction in GPU energy per token. The vendor separately advertises a 30% energy-per-token improvement; its case study does not fully reconcile the two rounded claims or publish a complete independent test protocol. Neither figure establishes facility-wide energy savings because cooling, switching, storage and power conversion consume electricity too.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In comparison, our <a href="https://bitcoinversus.tech/2026/11/30/aws-trainium-neuron-234-moe-utilization-mxfp8-training-november-2026/">Trainium utilization coverage</a> discusses software-level improvements, while our <a href="https://bitcoinversus.tech/2026/11/30/mitac-skymizer-htx301-2tb-decode-amd-gpu-prefill-sc26-2026/">MiTAC and Skymizer report</a> examines specialized inference infrastructure. Each illustrates why hardware specifications alone cannot establish energy efficiency for a complete workload.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Bentaus COO Kevin Matcham discusses the power-management approach in the <a href="https://drivenets.com/resources/bentaus-cuts-energy-per-token-by-30-with-amd-instinct-and-drivenets-ai-fabric/">company's video testimonial and transcript</a>. Independent measurements should compare model configuration, request lengths, latency, throughput, network utilization and facility-metered power under matched conditions. The deployment is evidence of a vendor-reported operational strategy, not proof that every AI cluster can reproduce the same savings.</p>
<!-- /wp:paragraph -->
