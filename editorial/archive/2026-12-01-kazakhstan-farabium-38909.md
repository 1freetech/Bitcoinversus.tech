# Kazakhstan Targets December 1 Commercial Launch for Al-Farabium II AI Supercomputer

- WordPress post: 38909
- Published: 2026-12-01T20:26:41 (site local time)
- URL: https://bitcoinversus.tech/2026/12/01/kazakhstan-kazakhtelecom-al-farabium-ii-b300-supercomputer-december-2026/
- Featured media: 38907
- Country: Kazakhstan; next: Kenya
- Public page: HTTP 200
- QA exception: Original watermark not applied; external chart renderer rather than verified native SmartChart; chart and cover pixel inspection, authentic originating social embed, video playback and desktop/mobile visual checks outstanding. Partial LieTracker review; standalone v11.0 specification unavailable from GitHub, established editorial requirements in context applied. Commercial launch remains scheduled, not independently confirmed. Publication explicitly authorized despite disclosed limitations.

## Published Gutenberg source

<!-- wp:paragraph --><p>Kazakhtelecom has scheduled December 1, 2026, for commercial access to its second supercomputer, Al-Farabium II, in Kosshy near Astana. At a November 24 government meeting, chairman Bagdat Mussin reported that the system had undergone its technical launch earlier in the month, according to <a href="https://rus.baq.kz/novyy-superkompyuter-v-kazahstane-zapustyat-1-dekabrya-320055713/">BAQ.kz's contemporaneous report</a>. He described the new facility as approximately three times as powerful as its predecessor in Almaty, without specifying the benchmark in those remarks. Independent confirmation of commercial access opening on December 1 was not available at publication.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The project follows <a href="https://b2b.telecom.kz/en/news/business/v-kazahstane-zapustyat-novyy-superkompyuter">Kazakhtelecom's April announcement</a>, which described its original AI-Farabium cluster as fully utilized and identified Kosshy as the next expansion site. Like the infrastructure examined in our <a href="https://bitcoinversus.tech/2026/11/29/georgia-silk-cloud-nvidia-hgx-b300-ai-infrastructure-2027-october-2026/">Georgia AI computing coverage</a>, the expansion involves a newer generation of NVIDIA accelerators.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":38906,"sizeSlug":"large","linkDestination":"none"} --><figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/kazakhtelecom-official-ai-server-illustration.png" alt="Conceptual AI server illustration from Kazakhtelecom" class="wp-image-38906" /><figcaption class="wp-element-caption">Source: Kazakhtelecom's April 30 announcement. Conceptual artwork, not a photograph of Al-Farabium II.</figcaption></figure><!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">From Hopper to Blackwell Ultra</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>On October 20, <a href="https://digitalbusiness.kz/2026-10-20/bagdat-musin-sdelal-samuyu-doroguyu-raspakovku-kotoruyu-kogda-libo-snimali-v-kosshi/">Digital Business reported</a> Mussin's announcement that NVIDIA GB300 hardware had arrived and installation had begun. NVIDIA's <a href="https://docs.nvidia.com/reference-architectures/hgx-ai-factory/components">reference specifications</a> list 141 GB of high-bandwidth memory per H200 GPU and 288 GB per B300 GPU, with memory bandwidth rising from 4.8 TB/s to as much as 8 TB/s. The memory capacity increase is approximately 104%, while the bandwidth increase is up to 67%. These are component specifications, not a measurement of either Kazakhtelecom cluster.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":38903,"sizeSlug":"large","linkDestination":"none"} --><figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/kazakhstan-h200-b300-gpu-memory.png" alt="H200 141 GB and B300 288 GB HBM3e per GPU" class="wp-image-38903" /><figcaption class="wp-element-caption">NVIDIA reference specifications for per-GPU high-bandwidth memory. No inference throughput is implied.</figcaption></figure><!-- /wp:image -->

<!-- wp:paragraph --><p>Larger GPU memory can accommodate more model parameters or inference working data without distributing every operation across multiple devices. Real application performance still depends on numerical precision, memory access patterns, interconnect topology and software. The network coordination challenges are illustrated by our <a href="https://bitcoinversus.tech/2026/11/19/lambda-nvidia-cpo-optical-switches-10000-blackwell-gpus-2026/">coverage of optical GPU interconnects</a>.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Why benchmark precision matters</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The original AI-Farabium appears at position 128 in the <a href="https://www.top500.org/lists/top500/list/2026/11/?page=2">November 2026 TOP500 ranking</a>, with a measured 17.93 petaflops on the High Performance Linpack benchmark. That FP64 result must not be compared directly with advertised lower-precision AI tensor throughput. Al-Farabium II does not yet have a published result in the cited ranking. Multiplying the original benchmark by three would therefore not establish the new machine's measured performance. Earlier coverage of <a href="https://bitcoinversus.tech/2026/11/28/sharon-ai-esds-sydney-8208-nvidia-b300-gpus-commissioning-2026/">Australia's B300 deployment</a> similarly distinguishes installed hardware from delivered computing services.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The November 24 government session is available through the official government website's video player:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=Df0ETOvrRw0","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=Df0ETOvrRw0
</div><figcaption class="wp-element-caption">November 24 government session, sourced from the <a href="https://primeminister.kz/ru/sessions/zasedanie-pravitelstva-rk-24112026-24101511">official session page</a> (Russian-language proceedings).</figcaption></figure><!-- /wp:embed -->

<!-- wp:heading --><h2 class="wp-block-heading">The next infrastructure milestones</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Kazakhstan is also pursuing the separate Data Center Valley development in Ekibastuz, where the <a href="https://primeminister.kz/en/news/digital-economy-olzhas-bektenov-holds-meeting-on-the-implementation-of-the-data-center-valley-project-32091">government targets 1 GW of capacity by 2029</a>. As our <a href="https://bitcoinversus.tech/2026/11/25/sato-quebec-bitcoin-mine-datum-b300-ai-servers-26-days-2026/">Québec computing infrastructure report</a> illustrates, power, cooling and network readiness matter alongside GPU procurement. For Kosshy, the meaningful next evidence will be confirmed customer access, workload benchmarks, pricing and operational availability. The reported technical launch is a milestone, but it does not independently establish any of those outcomes.</p><!-- /wp:paragraph -->
