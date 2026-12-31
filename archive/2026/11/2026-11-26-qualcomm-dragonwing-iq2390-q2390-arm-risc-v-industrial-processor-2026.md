---
title: "Qualcomm Combines Arm and RISC-V in a Compact Industrial Processor"
date: 2026-11-26
published: "2026-11-26T06:28:14"
modified: "2026-11-26T06:28:14"
wordpress_post_id: 35578
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/qualcomm-dragonwing-iq2390-q2390-arm-risc-v-industrial-processor-2026/"
featured_media_id: 35577
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Qualcomm published a deeper look at its Dragonwing IQ-2390 and Q-2390 processors on November 19, explaining how a compact computing platform can combine application software, local AI inference and real-time control. The two chips were <a href="https://www.qualcomm.com/news/releases/2026/09/-qualcomm-introduces-dragonwing-q-2390-and-iq-2390-processors--e">originally announced on September 1, 2026</a>. Their architectural significance lies in integrating capabilities normally distributed across several components in industrial and commercial equipment.</p>



<p class="wp-block-paragraph">A factory controller, for example, may need to display operating conditions, analyze camera images, communicate with equipment and respond predictably to a sensor. These tasks place different demands on computing hardware. Combining them on one platform can simplify board design, although engineers must still verify timing, reliability and isolation. Featured product artwork is credited to Qualcomm Technologies.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/KYwnl7o3h70?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Qualcomm introduces the IQ-2390, September 1, 2026.</figcaption></figure>



<h2 class="wp-block-heading">An Arm CPU alongside a RISC-V controller</h2>



<p class="wp-block-paragraph">The <a href="https://www.qualcomm.com/internet-of-things/products/iq2-series/iq-2390">industrial IQ-2390 specifications</a> identify one Cortex-A78 core and three Cortex-A55 cores, with CPU frequency reaching 1.9 GHz. A separate RISC-V microcontroller serves real-time workloads. Graphics processing uses the Adreno 704, while Qualcomm Hexagon hardware provides dedicated inference capability rated at 1.1 TOPS.</p>



<p class="wp-block-paragraph">The combination illustrates heterogeneous computing: rather than asking a general-purpose CPU to handle every operation, dedicated engines perform particular classes of work. Linux can host an operator interface and application logic while a real-time operating system manages time-critical functions on the microcontroller. Support for multiple operating systems does not, by itself, demonstrate that any particular application meets a hard deadline.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="903" data-attachment-id="35576" data-permalink="https://bitcoinversus.tech/qualcomm-iq2390-official-block-diagram/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?fit=1200%2C903&amp;ssl=1" data-orig-size="1200,903" data-comments-opened="1" data-image-title="Qualcomm IQ-2390 official architecture" data-image-description="" data-image-caption="&lt;p&gt;Qualcomm&amp;#8217;s IQ-2390 architecture diagram. Source: official product documentation.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?fit=1024%2C771&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=1200%2C903&#038;ssl=1" alt="Manufacturer architecture block diagram for Qualcomm IQ-2390" class="wp-image-35576" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=300%2C226&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=768%2C578&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=1024%2C771&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=400%2C300&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/qualcomm-iq2390-official-block-diagram.png?resize=200%2C150&amp;ssl=1 200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Official IQ-2390 architecture diagram. Source: Qualcomm product documentation.</figcaption></figure>



<h2 class="wp-block-heading">Networking and industrial reliability</h2>



<p class="wp-block-paragraph">The industrial processor has two gigabit Ethernet interfaces supporting Time-Sensitive Networking (TSN). Conventional Ethernet traffic may experience variable delay when links become congested. TSN incorporates mechanisms that help engineers manage timing and traffic priority across compatible equipment. Predictable delivery requires configuration and validation across the entire network, not merely a capable processor.</p>



<p class="wp-block-paragraph">Qualcomm specifies an operating range from −30°C to 115°C for the IQ-2390, error-correcting memory protection and a ten-year product longevity commitment. Component availability matters for industrial equipment because replacing a processor can require board revisions, software changes and renewed product qualification. A longevity commitment does not guarantee that every finished device will operate continuously for a decade.</p>



<h2 class="wp-block-heading">A related chip for commercial devices</h2>



<p class="wp-block-paragraph">The <a href="https://www.qualcomm.com/news/onq/2026/11/two-new-paths-to-edge-intelligence--the-qualcomm-dragonwing-iq-2">November architecture update</a> describes the Q-2390 as a commercial alternative, with optional cellular connectivity on the Q-2390M variant and features suited to kiosks, access panels and appliances. Qualcomm claims roughly 25% higher CPU performance in DMIPS and 10% higher GPU performance compared with the Q-2290. Those vendor comparisons do not establish equivalent improvements for every application.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech reporting explores <a href="https://bitcoinversus.tech/2026/11/26/andes-copilot-v7-custom-risc-v-processor-instructions-2026/">custom RISC-V instructions</a>, <a href="https://bitcoinversus.tech/2026/11/25/arm-cortex-m42-helium-vector-edge-ai-microcontrollers-2026/">Arm vector processing</a>, <a href="https://bitcoinversus.tech/2026/11/25/microchip-rt-polarfire-fpga-risc-v-soc-spaceflight-qualification-2026/">radiation-tolerant programmable processors</a> and <a href="https://bitcoinversus.tech/2026/11/25/ambarella-liquid-ai-lfm3-edge-processor-cvflow-november-2026/">Ambarella edge inference</a>.</p>



<p class="wp-block-paragraph">The September announcement, also covered by <a href="https://www.computerweekly.com/news/366649679/Dragonwing-expands-access-to-intelligent-connected-devices">Computer Weekly</a>, anticipated evaluation kits in early 2027. Independent workload latency, system power, thermal behavior and production availability remain important questions for engineers selecting either platform. Peak inference capacity is not a measured system-level energy-efficiency result.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
