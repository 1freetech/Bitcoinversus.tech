---
title: "Renesas RL78/G21 Cuts MCU Run Current to 34 µA/MHz for Smart Appliances"
date: 2026-11-01
published: "2026-11-01T18:00:28"
modified: "2026-11-01T18:00:28"
wordpress_post_id: 28240
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/01/renesas-rl78-g21-34-microamps-per-mhz-smart-appliance-chip-2026/"
featured_media_id: 28234
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><a href="https://www.renesas.com/en/about/newsroom/renesas-expands-rl78-family-ultra-low-power-16-bit-rl78g21-mcu-optimized-smart-appliance-system">Renesas Electronics launched the RL78/G21</a> on October 28, 2026, in Japan, targeting lower-power control systems in washing machines, refrigerators, air conditioners and other appliances. The 16-bit microcontroller draws a specified <strong>34 microamps per megahertz (µA/MHz)</strong> in active operation. Renesas says that rate is nearly half the corresponding figure for its earlier RL78/G13, potentially reducing control-board energy demand.</p>



<p class="wp-block-paragraph">The G21 is not an AI accelerator or a new high-performance CPU. It is a small embedded controller that reads sensors through interfaces such as <a href="https://bitcoinversus.tech/2026/10/11/osftc-008-spi-bus-troubleshooting/">SPI</a>, runs timing logic and switches other electronic components. Its <a href="https://www.renesas.com/en/products/rl78-g21">published specifications</a> list a 32 MHz RL78-S3 core, 128 KB or 256 KB of program flash, 8 KB of RAM and a 1.6–5.5 V supply range.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="478" height="269" data-attachment-id="28236" data-permalink="https://bitcoinversus.tech/renesas-rl78g21-lqfp-44pin-package-illustration/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?fit=478%2C269&amp;ssl=1" data-orig-size="478,269" data-comments-opened="1" data-image-title="Renesas LQFP 44-pin MCU Package Illustration (RL78/G21 Product Page)" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?fit=478%2C269&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?resize=478%2C269&#038;ssl=1" alt="Official Renesas rendering of a 44-pin LQFP microcontroller package used on the RL78/G21 product page" class="wp-image-28236" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?w=478&amp;ssl=1 478w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g21-lqfp-44pin-package-illustration.png?resize=300%2C169&amp;ssl=1 300w" sizes="auto, (max-width: 478px) 100vw, 478px" /><figcaption class="wp-element-caption"><em>Official <a href="https://www.renesas.com/en/products/rl78-g21">Renesas product-page rendering</a> of the 44-pin LQFP package option; illustrative package artwork, not a marked production-chip photograph.</em></figcaption></figure>



<h2 class="wp-block-heading">Why lower current can matter</h2>



<p class="wp-block-paragraph">A smart appliance may operate its control electronics continuously even while its motor or compressor is idle. Lower MCU run current can reduce the controller&#8217;s share of power consumption, although total appliance savings also depend on the motors, sensors, displays and power supply. The 34 µA/MHz figure is <strong>not</strong> a complete appliance power measurement.</p>



<p class="wp-block-paragraph">The G21 also integrates a 4 KB data-flash area and an on-chip oscillator rated to ±1% accuracy. These features can remove separate components on some boards. Renesas cites ±4 kV human-body-model electrostatic-discharge tolerance and security features such as flash read protection. Engineers still need to qualify actual assemblies; an ESD rating is not proof that an appliance survives every surge.</p>



<h2 class="wp-block-heading">The related G23 gets more touch controls</h2>



<p class="wp-block-paragraph">Alongside the G21 launch, Renesas expanded a <strong>different microcontroller</strong>, the RL78/G23, for touch-button interfaces. Its newer R7F104G versions support 24 touch channels on 44-pin packages versus 14 previously, and 25 channels on 48-pin packages versus 16. This could help developers consolidate touch buttons and sliders, as seen in our <a href="https://bitcoinversus.tech/2026/10/08/microchip-parallel-touch-controllers-buttons-sliders-wheels/">touch-controller coverage</a>. The G21 itself is not being credited with those touch-channel counts.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1512" height="812" data-attachment-id="28235" data-permalink="https://bitcoinversus.tech/renesas-rl78g23-touch-channels-2026/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?fit=1512%2C812&amp;ssl=1" data-orig-size="1512,812" data-comments-opened="1" data-image-title="Renesas RL78/G23 Before and After Touch Channel Counts" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?fit=1024%2C550&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=1512%2C812&#038;ssl=1" alt="Two group bar comparisons showing Renesas RL78/G23 old and updated touch channels, 14 versus 24 on 44 pins and 16 versus 25 on 48 pins" class="wp-image-28235" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?w=1512&amp;ssl=1 1512w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=125%2C67&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=300%2C161&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=768%2C412&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=1024%2C550&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=1200%2C644&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g23-touch-channels-2026.png?resize=1320%2C709&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech chart from <a href="https://www.renesas.com/en/about/newsroom/renesas-expands-rl78-family-ultra-low-power-16-bit-rl78g21-mcu-optimized-smart-appliance-system">Renesas&#8217;s October 28 announcement</a>. Counts apply to RL78/G23 versions, not RL78/G21.</em></figcaption></figure>



<h2 class="wp-block-heading">Availability and the next test</h2>



<p class="wp-block-paragraph">Renesas says both product lines are available now. The G21 starts at <strong>$0.56</strong> for a 128 KB, 44-pin device, or $0.77 for 256 KB, but these are suggested unit prices at quantities of 10,000 rather than one-piece retail quotes. A <a href="https://www.renesas.com/en/design-resources/boards-kits/fpb-rl78g21">dedicated G21 prototyping board</a> is offered for design evaluation.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="900" height="600" data-attachment-id="28237" data-permalink="https://bitcoinversus.tech/renesas-rl78g24-fpb-development-board-official/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?fit=900%2C600&amp;ssl=1" data-orig-size="900,600" data-comments-opened="1" data-image-title="Renesas RL78/G24 Fast Prototyping Board — Related Family Hardware" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?fit=900%2C600&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?resize=900%2C600&#038;ssl=1" alt="Official photograph of Renesas RL78/G24 prototype board; related family hardware not a G21 board" class="wp-image-28237" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?w=900&amp;ssl=1 900w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?resize=300%2C200&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/renesas-rl78g24-fpb-development-board-official.jpg?resize=768%2C512&amp;ssl=1 768w" sizes="auto, (max-width: 900px) 100vw, 900px" /><figcaption class="wp-element-caption"><em>Actual <a href="https://www.renesas.com/en/design-resources/boards-kits/fpb-rl78g24">Renesas RL78/G24 fast-prototyping board</a>, shown only to illustrate the related development-board format; the new G21 has its own distinct board.</em></figcaption></figure>



<p class="wp-block-paragraph">The next meaningful evidence will be independent power measurements and completed appliance designs. Similar engineering trade-offs appear in Renesas&#8217;s <a href="https://bitcoinversus.tech/2026/10/26/renesas-rx74m-rx74n-22nm-mram-600mhz-industrial-chips/">higher-performance RX microcontrollers</a> and <a href="https://bitcoinversus.tech/2026/11/01/osftc-015-brownout-reset-diagnostics-embedded-firmware/">embedded brownout diagnostics</a>, where reliable low-voltage operation matters as much as nominal clock speed.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support our work and help further secure the integrity of our research initiatives, please scan the QR code below to donate 5,000 sats. For best results, scan the QR code from a laptop or larger screen.</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech 5,000-satoshi donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech original donation QR; verify the receiving address before transferring Bitcoin.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>Bitcoin address: <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong>. On a phone, open the QR image on another screen or copy and verify the address in your wallet before sending.</em></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
