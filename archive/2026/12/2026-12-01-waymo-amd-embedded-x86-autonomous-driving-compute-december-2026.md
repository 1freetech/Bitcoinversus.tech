---
post_id: 38776
title: "Waymo Selects AMD Embedded x86 Processors for Autonomous Driving Compute"
date: 2026-12-01T19:49:46
modified: 2026-12-01T19:49:46
permalink: https://bitcoinversus.tech/2026/12/01/waymo-amd-embedded-x86-autonomous-driving-compute-december-2026/
categories: [32356486]
featured_media: 38797
status: publish
public_body_sha256: 79dbdd8f90dd83a1fa7ec55a20cf64bd66b21e7589f5decee7d18302e3b9e5e6
---

<!-- wp:paragraph --><p>Waymo and AMD <a href="https://waymo.com/blog/2026/12/waymoxamd/">announced a multiyear computing partnership on December 1, 2026</a>. The agreement covers embedded processing technologies, including x86 processors, for Waymo’s autonomous vehicle platform. It concerns the computing equipment installed in the vehicle rather than an announced change to the ride-hailing business model. Our coverage of <a href="https://bitcoinversus.tech/2026/11/30/japan-t2-autonomous-trucks-transgate-600-meter-public-road-trials-november-2026/">Japan’s T2 autonomous truck trials</a> illustrates how automated driving systems must integrate computing with physical vehicle operation.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>AMD published the partnership announcement on its official social account. <a href="https://x.com/AMD/status/2127795851443499195">View the original post</a> if the embed is unavailable:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://twitter.com/AMD/status/2127795851443499195","type":"rich","providerNameSlug":"twitter","responsive":true} --><figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://twitter.com/AMD/status/2127795851443499195
</div></figure><!-- /wp:embed -->

<!-- wp:image {"id":38768,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/waymo-amd-announcement.jpg" alt="Waymo and AMD partnership announcement graphic" class="wp-image-38768" /><figcaption class="wp-element-caption">Source: Waymo, December 1, 2026.</figcaption></figure><!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">Why autonomous driving needs onboard computing</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>An automated driving system must interpret its surroundings, estimate the movement of other road users, determine an appropriate trajectory and translate that trajectory into vehicle control signals. Sensor measurements can include camera images, radar returns and lidar observations. Processing them in the vehicle avoids relying on a remote connection for every time-sensitive driving decision. Different workloads may require different processing resources: sequential control tasks, parallel numerical operations and communication between subsystems have distinct timing requirements.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The processor instruction set alone does not determine performance. Memory bandwidth, scheduling, accelerator integration and software design also influence the response of the system. Our <a href="https://bitcoinversus.tech/2026/12/01/cerebras-nvidia-gb300-cs3-wafer-scale-disaggregated-inference-december-2026/">AI inference architecture coverage</a> examines the related distinction between processing components and complete application performance, in a data center rather than an automobile.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Power consumption is a vehicle design constraint</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Embedded computers operate within electrical and thermal budgets. Greater processing demand can increase the energy consumed by a vehicle and the heat that cooling equipment must remove. Engineers must also evaluate performance across operating temperatures, vibration and electrical disturbances. The partnership announcement does not identify the precise processor models, measured power consumption, memory configurations or deployment timetable.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Waymo’s earlier Ojai video provides context for the sixth-generation vehicle platform; it is not footage of the newly announced AMD integration. <a href="https://www.youtube.com/watch?v=46vl3a46rr0">Watch at source</a>:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=46vl3a46rr0","type":"video","providerNameSlug":"youtube","responsive":true} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=46vl3a46rr0
</div></figure><!-- /wp:embed -->

<!-- wp:paragraph --><p>Waymo describes the sixth-generation architecture in its <a href="https://waymo.com/blog/2026/02/ro-on-6th-gen-waymo-driver/">February 2026 operating update</a>. The new announcement does not establish which existing vehicles contain the selected AMD components. As in our coverage of <a href="https://bitcoinversus.tech/2026/11/30/bolt-pony-ai-luxembourg-supervised-level-4-robotaxi-trials-november-2026/">Luxembourg robotaxi trials</a>, distinguishing an announced technology arrangement from an operational deployment is essential.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Performance must be demonstrated at system level</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The companies describe perception, planning and control as relevant workloads. Their partnership does not independently establish an improvement in safety or a measured reduction in end-to-end latency. A meaningful evaluation would examine timing under peak load, fault detection, thermal limits and safe fallback behavior. As our coverage of <a href="https://bitcoinversus.tech/2026/12/01/ntt-1finity-nec-open-apn-one-million-optical-paths-recovery-workload-december-2026/">optical network recovery</a> illustrates in a different engineering domain, normal operation and recovery from faults require separate evaluation. <a href="https://www.wsj.com/business/autos/waymo-picks-amd-chips-to-power-autonomous-ride-hailing-fleet-b027adc8">Independent reporting by The Wall Street Journal</a> corroborates the agreement. Its technical and commercial outcomes remain to be measured.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Featured cover: conceptual editorial illustration, not a photograph of the specific equipment or facility.</p><!-- /wp:paragraph -->