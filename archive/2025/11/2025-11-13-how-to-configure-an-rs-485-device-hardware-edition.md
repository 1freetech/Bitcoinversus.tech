---
post_id: 14764
title: "How To Configure an RS-485 Device (Hardware Edition)"
published: "2025-11-13T08:18:00"
modified: "2026-11-03T17:33:32"
canonical_url: "https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/"
status: publish
categories: [233999,2509703,6]
featured_media: 14780
---


<p class="wp-block-paragraph">This guide outlines the essential components and step-by-step procedure for establishing an RS-485 serial connection using Ethernet and serial wiring. </p>



<p class="wp-block-paragraph">It is intended for technicians integrating RS-485 devices with a Mikrotik router and a metering system above a breaker panel.</p>



<p class="wp-block-paragraph">1. Here are the tools you will need to set up a RS 485 Device:</p>



<p class="wp-block-paragraph">Miniature flathead screwdriver&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="104" height="114" data-attachment-id="14771" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-218/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-5.png?fit=104%2C114&amp;ssl=1" data-orig-size="104,114" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-5.png?fit=104%2C114&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-5.png?resize=104%2C114&#038;ssl=1" alt="" class="wp-image-14771" /></figure>



<p class="wp-block-paragraph">&#8211; Nuts and bolts that are compatible with black cabinet (server rack) </p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="115" height="126" data-attachment-id="15082" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-224/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-6.png?fit=115%2C126&amp;ssl=1" data-orig-size="115,126" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-6.png?fit=115%2C126&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-6.png?resize=115%2C126&#038;ssl=1" alt="" class="wp-image-15082" style="width:231px;height:auto" /></figure>



<p class="wp-block-paragraph">&#8211; Crimper for cutting Cat 5 Eth Cable&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="98" height="115" data-attachment-id="14766" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-217/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1.png?fit=98%2C115&amp;ssl=1" data-orig-size="98,115" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1.png?fit=98%2C115&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1.png?resize=98%2C115&#038;ssl=1" alt="" class="wp-image-14766" /></figure>



<p class="wp-block-paragraph">&#8211; Two RS-485 Devices</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="66" height="88" data-attachment-id="14767" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-217/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-1.png?fit=66%2C88&amp;ssl=1" data-orig-size="66,88" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-1.png?fit=66%2C88&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-1.png?resize=66%2C88&#038;ssl=1" alt="" class="wp-image-14767" /></figure>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="66" height="88" data-attachment-id="14770" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-218/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-4.png?fit=66%2C88&amp;ssl=1" data-orig-size="66,88" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-4.png?fit=66%2C88&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-4.png?resize=66%2C88&#038;ssl=1" alt="" class="wp-image-14770" /></figure>



<p class="wp-block-paragraph">&#8211; Ethernet cable&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="89" height="89" data-attachment-id="14768" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-217/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-2.png?fit=89%2C89&amp;ssl=1" data-orig-size="89,89" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-2.png?fit=89%2C89&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-2.png?resize=89%2C89&#038;ssl=1" alt="" class="wp-image-14768" /></figure>



<p class="wp-block-paragraph">&#8211; Red and Black Serial Wire&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="93" height="105" data-attachment-id="14769" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-217/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-3.png?fit=93%2C105&amp;ssl=1" data-orig-size="93,105" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-3.png?fit=93%2C105&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-3.png?resize=93%2C105&#038;ssl=1" alt="" class="wp-image-14769" /></figure>



<p class="wp-block-paragraph">2. Crimp the ethernet wire and isolate the blue-white striped wire and blue wire</p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="105" height="140" data-attachment-id="15083" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-225/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-7.png?fit=105%2C140&amp;ssl=1" data-orig-size="105,140" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-7.png?fit=105%2C140&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-7.png?resize=105%2C140&#038;ssl=1" alt="" class="wp-image-15083" style="width:164px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-7.png?w=105&amp;ssl=1 105w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-7.png?resize=94%2C125&amp;ssl=1 94w" sizes="auto, (max-width: 105px) 100vw, 105px" /></figure>



<p class="wp-block-paragraph">3. Strip the Ethernet of its insulation covering so that the copper wire is showing. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="115" height="153" data-attachment-id="15085" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-226/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-8.png?fit=115%2C153&amp;ssl=1" data-orig-size="115,153" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-8.png?fit=115%2C153&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-8.png?resize=115%2C153&#038;ssl=1" alt="" class="wp-image-15085" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-8.png?w=115&amp;ssl=1 115w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-8.png?resize=94%2C125&amp;ssl=1 94w" sizes="auto, (max-width: 115px) 100vw, 115px" /></figure>



<p class="wp-block-paragraph">4. Loosen <strong><em>Port A </em></strong>and <strong><em>Port B </em></strong>on the green attachment</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="123" height="164" data-attachment-id="14773" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-219/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-7.png?fit=123%2C164&amp;ssl=1" data-orig-size="123,164" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-7.png?fit=123%2C164&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-7.png?resize=123%2C164&#038;ssl=1" alt="" class="wp-image-14773" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-7.png?w=123&amp;ssl=1 123w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-7.png?resize=94%2C125&amp;ssl=1 94w" sizes="auto, (max-width: 123px) 100vw, 123px" /></figure>



<p class="wp-block-paragraph">5. Place the Striped blue and white wire in <strong><em>Port A </em></strong>and the solid blue wire in <strong><em>Port B </em></strong><strong><em></em></strong></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="165" height="214" data-attachment-id="15087" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-227/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-9.png?fit=165%2C214&amp;ssl=1" data-orig-size="165,214" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-9.png?fit=165%2C214&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-9.png?resize=165%2C214&#038;ssl=1" alt="" class="wp-image-15087" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-9.png?w=165&amp;ssl=1 165w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-9.png?resize=96%2C125&amp;ssl=1 96w" sizes="auto, (max-width: 165px) 100vw, 165px" /></figure>



<p class="wp-block-paragraph">6. Next, grab the 2nd RS-485 detach the green module and loosen <strong><em>Port A </em></strong>and <strong><em>Port B </em></strong>RS-485 from the attachment&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="90" height="120" data-attachment-id="14772" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-218/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-6.png?fit=90%2C120&amp;ssl=1" data-orig-size="90,120" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-6.png?fit=90%2C120&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-6.png?resize=90%2C120&#038;ssl=1" alt="" class="wp-image-14772" /></figure>



<p class="wp-block-paragraph">7. Next Grab your red And black serial wires (the other end should be connected to the meter directly above the Breaker Panel)</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="124" height="166" data-attachment-id="14774" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-219/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-8.png?fit=124%2C166&amp;ssl=1" data-orig-size="124,166" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-8.png?fit=124%2C166&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-8.png?resize=124%2C166&#038;ssl=1" alt="" class="wp-image-14774" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-8.png?w=124&amp;ssl=1 124w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-8.png?resize=93%2C125&amp;ssl=1 93w" sizes="auto, (max-width: 124px) 100vw, 124px" /></figure>



<p class="wp-block-paragraph">8. Place the red wire in <strong><em>Port A </em></strong>and the black wire in <strong><em>Port B</em></strong>.&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="91" height="120" data-attachment-id="14776" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-219/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-10.png?fit=91%2C120&amp;ssl=1" data-orig-size="91,120" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-10.png?fit=91%2C120&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-10.png?resize=91%2C120&#038;ssl=1" alt="" class="wp-image-14776" /></figure>



<p class="wp-block-paragraph">9. Connect the Ethernet cable from the Mikrotik to the RS-485. The RS-485 device should have a corresponding number for the port (port 17 or port 18) connect RS 485 #17 to port 17 and RS485 #18 to port 18.&nbsp;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="77" height="102" data-attachment-id="14775" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/image-219/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-9.png?fit=77%2C102&amp;ssl=1" data-orig-size="77,102" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-9.png?fit=77%2C102&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/image-1-9.png?resize=77%2C102&#038;ssl=1" alt="" class="wp-image-14775" /></figure>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="254" height="167" data-attachment-id="14780" data-permalink="https://bitcoinversus.tech/2025/11/13/how-to-configure-an-rs-485-device-hardware-edition/screenshot-2025-11-02-162142/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/screenshot-2025-11-02-162142.png?fit=254%2C167&amp;ssl=1" data-orig-size="254,167" data-comments-opened="1" data-image-title="How To Configure an RS-485 Device (Hardware Edition)" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/screenshot-2025-11-02-162142.png?fit=254%2C167&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/screenshot-2025-11-02-162142.png?resize=254%2C167&#038;ssl=1" alt="" class="wp-image-14780" style="width:254px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/screenshot-2025-11-02-162142.png?w=254&amp;ssl=1 254w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/11/screenshot-2025-11-02-162142.png?resize=125%2C82&amp;ssl=1 125w" sizes="auto, (max-width: 254px) 100vw, 254px" /></figure>



<p class="wp-block-paragraph">Congratulations! You’ve just setup your RS-485 serial connection.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>



<p class="wp-block-paragraph"></p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/UsZvm6gTmHM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
