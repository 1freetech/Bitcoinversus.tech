---
title: "MIPS Puts RISC-V Motor Control Inside Robot Joints"
date: 2026-11-25
published: "2026-11-25T12:41:35"
modified: "2026-12-13T07:56:16"
wordpress_post_id: 35386
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/mips-actus-risc-v-robot-joint-motor-control-2026/"
featured_media_id: 35383
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>PROCESSORS | NOVEMBER 25, 2026</strong></p>



<p class="wp-block-paragraph">A robot&#8217;s central computer can decide where an arm should move, but every joint must translate that decision into controlled physical motion. MIPS, a GlobalFoundries company, is targeting the latter problem with its Actus reference platform, detailed on <a href="https://mips.com/press-releases/mips-unveils-actus-platform-for-precise-secure-robotic-motion-control/">November 9 at electronica 2026</a>. The platform combines real-time RISC-V processing, motor-control acceleration and industrial networking for compact actuators.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Njk2ME-1rfA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>MIPS CEO Sameer Wasson&#8217;s SEMIEXPO Heartland keynote explains RISC-V physical AI and the sense-think-act-communicate signal chain. Earlier executive presentation, not a demonstration of the November Actus reference platform. <a href="https://mips.com/actus/">Company platform information</a>.</em></figcaption></figure>


<p class="wp-block-paragraph">The development offers a contrast with efforts to increase AI inference performance in large central processors. At the joint, predictable timing, electrical efficiency and reliable coordination can matter more than peak arithmetic throughput. A <a href="https://iotm2mcouncil.org/iot-library/news/connected-industries-news/mips-risc-v-real-time-robotics-reference-platform/">November 24 report from the IoT M2M Council</a> highlights the integration of intelligence and control within the actuator itself.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/wNAkVANZWXI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">A processor for the control loop</h2>



<p class="wp-block-paragraph">Actus pairs two Atlas M8500 real-time microcontrollers with specialized arithmetic hardware. The RISC-V instruction set defines the software-visible operations, while the implementation determines how quickly and predictably the hardware handles events. Hardware multithreading allows an implementation to respond to separate execution streams without relying entirely on operating-system context switches.</p>



<p class="wp-block-paragraph">Motor drives frequently use field-oriented control, a method that converts measured phase currents into a rotating reference frame. The resulting components allow a controller to regulate torque and magnetic flux. Repeated coordinate transformations involve trigonometric functions, making acceleration of those operations useful in a tight control loop.</p>



<p class="wp-block-paragraph">MIPS reports more than a sixteenfold advantage for its trigonometric acceleration over standard trigonometric libraries in the cited motor-control workload. That figure describes a particular mathematical comparison, not a sixteenfold increase in complete robot speed or a measured reduction in total system energy.</p>



<h2 class="wp-block-heading">Timing and intelligence in the joint</h2>



<p class="wp-block-paragraph">The <a href="https://mips.com/actus/">Actus product description</a> identifies a 512-bit ARC VPX vector coprocessor alongside the M8500 architecture. Vector processing enables multiple numeric elements to be processed together, supporting signal analysis and embedded inference. For example, a joint could use vibration measurements to help identify mechanical wear without transmitting every raw sensor sample to the central computer.</p>



<p class="wp-block-paragraph">The motor-control circuitry includes high-resolution pulse-width modulation and analog-to-digital conversion. PWM adjusts the duty cycle of switching signals in a motor drive; finer timing control can improve regulation when supported by an appropriate power stage and feedback system. MIPS describes PWM resolution in the 100-picosecond class, which should not be confused with the response time of the complete mechanical system.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Ll0aFwZrup0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">A network of coordinated actuators</h2>



<p class="wp-block-paragraph">Time-Sensitive Networking over gigabit Ethernet is another part of the platform. TSN provides mechanisms for predictable traffic delivery, allowing motion commands and feedback to share a network under configured timing constraints. Coordinated motion still depends on system-wide scheduling, clock synchronization and the implementation of each node.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech has examined related architectures in <a href="https://bitcoinversus.tech/2026/11/06/renesas-rzt2n-robot-motor-control-linux-industrial-ethernet-2026/">Renesas&#8217; industrial motor-control processor</a>, <a href="https://bitcoinversus.tech/2026/11/24/lattice-nxp-imx95-fpga-pcie-companion-industrial-robots-2026/">Lattice and NXP&#8217;s FPGA-assisted robotics design</a>, and <a href="https://bitcoinversus.tech/2026/11/05/infineon-unveils-risc-v-automotive-chip-platform/">Infineon&#8217;s automotive RISC-V platform</a>. Each addresses different combinations of real-time processing, connectivity and application software.</p>



<h2 class="wp-block-heading">From reference hardware to production</h2>



<p class="wp-block-paragraph">Actus uses GlobalFoundries&#8217; FDX process technology, linking the processor design to the manufacturing ecosystem behind the company&#8217;s <a href="https://bitcoinversus.tech/2026/11/24/globalfoundries-malta-new-york-fab82-10-billion-groundbreaking-900000-wafers-2026/">recent semiconductor expansion</a>. The platform also supports security and functional-safety development. Support for safety requirements is not equivalent to certification of a finished robot.</p>



<p class="wp-block-paragraph">The announcement describes a reference platform and development pathway, not verified mass deployment. Production evaluations should measure worst-case control latency, thermal performance, fault recovery, sustained energy consumption and the behavior of networked actuators under load. A successful design would make individual joints more capable while allowing the central AI processor to concentrate on higher-level decisions.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>


<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
