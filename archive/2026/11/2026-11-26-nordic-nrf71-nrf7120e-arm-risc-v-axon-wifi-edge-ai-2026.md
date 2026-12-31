---
title: "Nordic Combines Arm, RISC-V and AI in a Low-Power Wi-Fi Chip"
date: 2026-11-26
published: "2026-11-26T07:14:40"
modified: "2026-11-26T07:14:40"
wordpress_post_id: 35616
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/nordic-nrf71-nrf7120e-arm-risc-v-axon-wifi-edge-ai-2026/"
featured_media_id: 35611
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Nordic Semiconductor announced its nRF71 series of wireless systems-on-chip on November 3, 2026, combining application processing, multiple wireless protocols and local machine learning in a compact package. The company claims standby power can fall to one-twentieth of its current-generation nRF70 Wi-Fi products under the relevant operating conditions. The improvement targets connected devices that spend most of their operating time waiting for events rather than continuously transmitting data.</p>



<p class="wp-block-paragraph">The <a href="https://ns-sc10-prod-northeurope-cm.azurewebsites.net/Nordic-news/2026/11/Nordic-brings-edge-AI-to-battery-powered-WiFi-devices-20-times-lower-standby-power-with-nRF71-Series">November announcement</a> identifies two initial models. The nRF7120 supports Wi-Fi 6 on the 2.4 and 5 GHz bands. The nRF7120E adds 6 GHz operation and a dedicated Axon neural processing unit. Both were sampling with selected customers at the announcement, rather than broadly available in production. Featured product artwork: Nordic Semiconductor via All About Circuits.</p>



<h2 class="wp-block-heading">Three computing engines in one package</h2>



<p class="wp-block-paragraph">Both chips contain a 256 MHz Arm Cortex-M33 application processor and a separate RISC-V coprocessor running at the same frequency. The enhanced model adds a 256 MHz neural accelerator. Each device provides 4 MB of nonvolatile memory and 1 MB of user-accessible RAM. A <a href="https://www.nordicsemi.com/Products/nRF7120E">manufacturer specification</a> lists software-defined peripheral support on the RISC-V coprocessor. Developers can distribute application logic, timing-sensitive interfaces and supported machine-learning operations across different engines.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="350" height="371" data-attachment-id="35612" data-permalink="https://bitcoinversus.tech/nordic-nrf71-official-architecture/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?fit=350%2C371&amp;ssl=1" data-orig-size="350,371" data-comments-opened="1" data-image-title="Nordic nRF71 architecture" data-image-description="" data-image-caption="&lt;p&gt;Manufacturer architecture diagram. The Axon NPU and 6 GHz Wi-Fi are specific to nRF7120E.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?fit=350%2C371&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?resize=350%2C371&#038;ssl=1" alt="Manufacturer diagram showing application processor, wireless radios, RISC-V coprocessor and AI accelerator" class="wp-image-35612" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?w=350&amp;ssl=1 350w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?resize=118%2C125&amp;ssl=1 118w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nordic-nrf71-official-architecture.png?resize=283%2C300&amp;ssl=1 283w" sizes="auto, (max-width: 350px) 100vw, 350px" /><figcaption class="wp-element-caption">Official Nordic nRF71 architecture. The Axon accelerator and 6 GHz band are features of the nRF7120E, not the base nRF7120.</figcaption></figure>



<p class="wp-block-paragraph">Nordic reports that the Axon NPU executes machine-learning models between 10 and 17 times faster than the Cortex-M33 alone. That comparison concerns inference execution and does not establish an equivalent reduction in whole-device energy use. The base model can still execute small neural networks using its CPU.</p>



<h2 class="wp-block-heading">What connected standby consumes</h2>



<p class="wp-block-paragraph">Nordic specifies 8 microamps of current at 3.6 V during connected standby on the 5 and 6 GHz bands using DTIM10, a setting that governs how frequently sleeping clients listen for designated wireless traffic. Multiplying the stated voltage by current gives 28.8 microwatts. At 2.4 GHz, the listed 14 microamps corresponds to 50.4 microwatts. Neither result includes all the energy needed by a finished product, and neither represents continuous Wi-Fi transmission.</p>



<p class="wp-block-paragraph">Independent <a href="https://www.allaboutcircuits.com/news/nordic-debuts-wireless-edge-ai-soc-boasting-20x-lower-standby-power/">All About Circuits coverage</a> highlights the integration of two independent radio subsystems. A connected sensor can receive Wi-Fi traffic while also listening for Bluetooth Low Energy or Thread traffic, although actual coexistence performance depends on radio configuration and interference.</p>



<h2 class="wp-block-heading">Why inference and connectivity belong together</h2>



<p class="wp-block-paragraph">Consider an industrial vibration sensor. A compact local model could classify incoming measurements and transmit alerts rather than continuously upload raw samples. Reducing radio activity may extend operating life, provided inference costs less energy than the communication it replaces. Validation requires representative signals, detection accuracy measurements and current profiling across the complete operating cycle.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech reporting examines <a href="https://bitcoinversus.tech/2026/11/26/qualcomm-dragonwing-iq2390-q2390-arm-risc-v-industrial-processor-2026/">Qualcomm heterogeneous processors</a>, <a href="https://bitcoinversus.tech/2026/11/26/synaptics-astra-sr200-xmcu-integrated-dram-edge-ai-2026/">Synaptics memory-integrated AI microcontrollers</a>, <a href="https://bitcoinversus.tech/2026/11/26/efinix-sapphire-rv64-configurable-64-bit-risc-v-fpga-2026/">Efinix configurable RISC-V cores</a> and <a href="https://bitcoinversus.tech/2026/11/26/andes-copilot-v7-custom-risc-v-processor-instructions-2026/">Andes custom processor instructions</a>. The common engineering theme is specialization, with computation placed where it can reduce unnecessary work and data movement.</p>



<p class="wp-block-paragraph">Nordic’s new design combines more capabilities in a single chip, but production availability and independently measured battery endurance remain important questions. Engineers should evaluate active power, standby intervals, inference frequency and wireless coverage before treating the vendor’s standby comparison as a system-level efficiency result.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
