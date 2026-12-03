# Bitesize #7 — AI Hardware & GPUs: Kyber Galaxy draft QA

December 2, 2026. WordPress draft 40010, https://bitcoinversus.tech/?p=40010. Status DRAFT / BLOCKED. Live independent cursor #7 confirmed from editorial/bitesize-news-rotation.json; previous post 39971. No cursor advance.

- Research: NVIDIA December 1 newsroom announcement and technical blog, GTC recap, StorageReview and Space.com. Counts 72 GPUs, 36 CPUs, 18 compute and 9 switch blades, target one-third mass/volume, up to 3.6 exaflops NVFP4 as vendor projection, not operational results. 2027 anticipated launch. Existing Cerebras coverage rejected as duplicate; WordPress publish/draft/future/pending search for Kyber Galaxy and Starmind plus GitHub targeted search found no dedicated matching launch story; historical orbital articles linked.
- Master Engineer v13 exact file returned 404. v12.0, v12.1, authoring standards, LieTracker README and first 80 lines of master ledger reviewed; current prompt applied. All 100 SmartChart format definitions reviewed (40 + 40 + 20). Selected #9 normalized horizontal bars because only comparison of design targets available; QuickChart rendering, not canonical SmartChart. Chart 40007, 1200x630 metadata, not independently pixel inspected.
- 462 approximate body words including captions and embedded URL text. Four internal links independently returned public HTTP 200. Saved X original announcement ID 2127706594309980434 located via mirror; direct X inaccessible. NVIDIA Dec 2 YouTube video XX-rJ5EK6ZI indexed, direct video page inaccessible. WordPress view returned tweet blockquote, iframe, chart image and expanded footer; does not prove playback or actual appearance. Targeted major social platform search performed; TikTok blocked; no LinkedIn screenshot obtained or inserted.
- Cover 40006 attached, 1200x630 metadata, original oil-painted concept after #6 colored-pencil cover. Approved watermark 34354 direct download failed DNS; no exact composite. Cover and chart pixel inspection, actual X rendering, video playback, desktop/mobile browser checks remain unverified. No release until gates pass or explicit exception.
- Exact source archive below is draft only. Next #8 Data Centers after verified publication and advancement.

## Exact saved Gutenberg draft source

<!-- wp:paragraph -->
<p>NVIDIA announced Kyber Galaxy at GTC Washington, D.C., on December 1, 2026, presenting a compact accelerated-computing system developed with SpaceX for orbital infrastructure. The <a href="https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex">announcement</a> identifies a configuration containing 72 Rubin graphics processing units and 36 Vera central processing units. The development advances the orbital computing plans examined in our earlier <a href="https://bitcoinversus.tech/2026/11/25/spacex-starmind-starship-100gw-orbital-ai-launch-cadence-analysis-2026/">analysis of Starship launch requirements</a>, but does not establish that a commercial orbital AI service is operational.</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://twitter.com/nvidianewsroom/status/2127706594309980434[/embed]
<!-- /wp:shortcode -->

<!-- wp:paragraph -->
<p>NVIDIA Newsroom's December 1 announcement identifies the collaboration with SpaceX.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Reengineering rack-scale computing</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A conventional rack links accelerators through high-bandwidth switches and electrical connections. According to NVIDIA's <a href="https://developer.nvidia.com/blog/nvidia-space-computing-platform-expands-computing-in-orbit-and-accelerates-geospatial-agents">technical description</a>, the orbital design replaces the terrestrial rack's NVLink spine with a central midplane serving 18 compute blades and nine switching blades. The architecture is designed to reduce mass and occupied volume to approximately one-third of the ground-based reference. Our <a href="https://bitcoinversus.tech/2026/12/01/ucie-nvlink-infinity-fabric-ualink-die-to-die-ai-scale-up-interconnects-2026/">guide to accelerator interconnects</a> explains why bandwidth between processors matters when model execution is distributed.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40007,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/kyber-galaxy-relative-mass-volume-target.png" alt="Terrestrial mass and volume normalized to 100 percent; Kyber Galaxy design target approximately 33.3 percent." class="wp-image-40007" /><figcaption class="wp-element-caption">NVIDIA design target, December 1, 2026; normalized comparison, not an independently measured flight result.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>NVIDIA projects up to 3.6 exaflops of NVFP4 inference performance per satellite. An exaflop is 10<sup>18</sup> floating-point operations per second; NVFP4 refers to a low-precision numerical format. Peak arithmetic throughput is not equivalent to sustained token generation, application accuracy or useful performance per watt. Comparisons require matching precision, workload, sparsity assumptions and system boundaries.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Power and thermal engineering in orbit</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The absence of atmospheric convection does not eliminate heat rejection requirements. Solar arrays would supply electricity, while liquid coolant would transport heat from electronics toward radiators. Radiators emit infrared energy into their surroundings. Their required area depends on temperature, emissivity, orientation and incident radiation. A satellite must also accommodate periods of reduced sunlight, communications demand and equipment redundancy. The engineering challenge differs from the terrestrial power constraints discussed in our <a href="https://bitcoinversus.tech/2026/11/29/spacex-starbase-24-billion-ai-campus-748mw-temporary-gas-turbines-november-2026/">report on SpaceX's Starbase AI campus</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=XX-rJ5EK6ZI","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=XX-rJ5EK6ZI
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>NVIDIA's December 2 booth video discusses the Kyber Galaxy platform; it is not evidence of an orbital deployment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Spacecraft electronics also face radiation-induced bit errors and launch vibration. NVIDIA describes protective materials and recovery mechanisms intended to address those conditions. Qualification tests and operational reliability will ultimately matter as much as processor count. For Earth observation, processing near the sensors could reduce the volume of raw imagery transmitted to ground stations, provided the onboard analysis preserves the information users need.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Deployment remains a future milestone</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>NVIDIA's <a href="https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/">GTC recap</a> identifies 2027 as the anticipated launch period. The system therefore represents a design and integration milestone rather than a demonstrated orbital installation. Our earlier <a href="https://bitcoinversus.tech/2026/11/06/musk-starmind-orbital-ai-2027-baron-conference-revenue-2026/">coverage of Starmind launch projections</a> provides historical context. The decisive measurements will include delivered electrical power, sustained workload throughput, radiator performance, communications availability and operating cost over the spacecraft's service life. Until those results are available, economic superiority over terrestrial infrastructure remains unproven.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->