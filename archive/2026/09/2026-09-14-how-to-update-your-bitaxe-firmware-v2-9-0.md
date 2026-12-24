---
post_id: 17371
title: "How to Update your Bitaxe Firmware (v2.9.0)"
published: "2026-09-14T07:20:00"
modified: "2026-09-27T17:53:19"
canonical_url: "https://bitcoinversus.tech/2026/09/14/how-to-update-your-bitaxe-firmware-v2-9-0/"
status: publish
categories: [57414501,2509703,6,27318186]
featured_media: 14105
---


<p class="wp-block-paragraph">For the past month or so there were several <a href="https://bitcoinversus.tech/2024/11/08/bitaxe-startup-efficiency-peaks-explained/">bitaxe devices</a> at my micro data center that indicated they were in a state of overheating. <br><br>You will see a tab on your dashboard that says &#8220;<a href="https://bitcoinversus.tech/2025/04/01/how-to-fix-the-n-a-display-problem-on-a-bitaxe-gamma-601/">Bitaxe</a> has overheated &#8211; See settings.&#8221; It is likely that your machine needs a <a href="https://bitcoinversus.tech/2025/07/02/suprahex-not-showing-in-pool-firmware-update-may-be-required/">firmware update</a>.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="168" data-attachment-id="14097" data-permalink="https://bitcoinversus.tech/2025/07/11/how-to-update-your-bitaxe-firmware-axeos-osmu-edition/screenshot-2025-07-10-202704/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?fit=1534%2C251&amp;ssl=1" data-orig-size="1534,251" data-comments-opened="1" data-image-title="Screenshot 2025-07-10 202704" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?fit=1024%2C168&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=1024%2C168&#038;ssl=1" alt="" class="wp-image-14097" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?w=1534&amp;ssl=1 1534w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=125%2C20&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=300%2C49&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=768%2C126&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=1024%2C168&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=1200%2C196&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202704.png?resize=1320%2C216&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">While I did create a <a href="https://bitcoinversus.tech/tag/tech-docs/">tech doc</a> instructing you on <a href="https://bitcoinversus.tech/2025/03/16/bitaxe-gamma-601-device-overheat-mode-standard-procedure-for-resolving-bitaxe-miner-overheat-alerts/">how to get your bitaxe out of overheat mode</a>, a much more permanent solution for resolving the state of overheating is to update the <a href="https://bitcoinversus.tech/2025/05/20/uefi-firmware/">firmware</a> on your machine altogether.</p>



<p class="wp-block-paragraph">You should see the current version of your <a href="https://bitcoinversus.tech/2025/02/25/how-to-fix-a-bricked-suprahex/">bitaxe machine</a> at the bottom of your dashboard. If it&#8217;s not there, click the &#8220;settings&#8221; tab and you should be able to see it at the bottom of the GUI (the graphical user interface).</p>



<p class="wp-block-paragraph">Click on the check button next.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="460" height="82" data-attachment-id="13980" data-permalink="https://bitcoinversus.tech/2025/07/02/suprahex-not-showing-in-pool-firmware-update-may-be-required/screenshot-2025-07-02-214833/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?fit=460%2C82&amp;ssl=1" data-orig-size="460,82" data-comments-opened="1" data-image-title="" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?fit=460%2C82&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?resize=460%2C82&#038;ssl=1" alt="" class="wp-image-13980" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?w=460&amp;ssl=1 460w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?resize=125%2C22&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-02-214833-e1752228816678.png?resize=300%2C53&amp;ssl=1 300w" sizes="auto, (max-width: 460px) 100vw, 460px" /></figure>



<p class="wp-block-paragraph">After you click the check button the latest firmware version will show up, along with the bin files for the firware of the esp32 board (&#8220;esp-miner.bin&#8221;) and the update for the actual website or GUI (&#8220;www.bin&#8221;).  </p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="485" height="232" data-attachment-id="14105" data-permalink="https://bitcoinversus.tech/2025/07/11/how-to-update-your-bitaxe-firmware-axeos-osmu-edition/screenshot-2025-07-10-202805/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?fit=485%2C232&amp;ssl=1" data-orig-size="485,232" data-comments-opened="1" data-image-title="How to Update your Bitaxe Firmware (AxeOS)" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?fit=485%2C232&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?resize=485%2C232&#038;ssl=1" alt="" class="wp-image-14105" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?w=485&amp;ssl=1 485w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?resize=125%2C60&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202805.png?resize=300%2C144&amp;ssl=1 300w" sizes="auto, (max-width: 485px) 100vw, 485px" /></figure>



<p class="wp-block-paragraph">Click on the &#8220;esp-miner.bin&#8221; and the &#8220;www.bin&#8221; tabs to download them. once downloaded, you will see them in the downloaded section of your computer.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="221" height="80" data-attachment-id="14046" data-permalink="https://bitcoinversus.tech/2025/07/02/suprahex-not-showing-in-pool-firmware-update-may-be-required/screenshot-2025-07-07-214311/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-07-214311.png?fit=221%2C80&amp;ssl=1" data-orig-size="221,80" data-comments-opened="1" data-image-title="Screenshot 2025-07-07 214311" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-07-214311.png?fit=221%2C80&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-07-214311.png?resize=221%2C80&#038;ssl=1" alt="" class="wp-image-14046" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-07-214311.png?w=221&amp;ssl=1 221w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-07-214311.png?resize=125%2C45&amp;ssl=1 125w" sizes="auto, (max-width: 221px) 100vw, 221px" /></figure>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="309" height="75" data-attachment-id="14044" data-permalink="https://bitcoinversus.tech/2025/07/02/suprahex-not-showing-in-pool-firmware-update-may-be-required/image-206/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?fit=309%2C75&amp;ssl=1" data-orig-size="309,75" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?fit=309%2C75&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?resize=309%2C75&#038;ssl=1" alt="" class="wp-image-14044" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?w=309&amp;ssl=1 309w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?resize=125%2C30&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/image.png?resize=300%2C73&amp;ssl=1 300w" sizes="auto, (max-width: 309px) 100vw, 309px" /></figure>



<p class="wp-block-paragraph">After Downloading the files. Upload the &#8220;esp-miner.bin&#8221; file first.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="480" height="169" data-attachment-id="14103" data-permalink="https://bitcoinversus.tech/2025/07/11/how-to-update-your-bitaxe-firmware-axeos-osmu-edition/screenshot-2025-07-10-202849/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?fit=480%2C169&amp;ssl=1" data-orig-size="480,169" data-comments-opened="1" data-image-title="Screenshot 2025-07-10 202849" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?fit=480%2C169&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?resize=480%2C169&#038;ssl=1" alt="" class="wp-image-14103" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?w=480&amp;ssl=1 480w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?resize=125%2C44&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202849.png?resize=300%2C106&amp;ssl=1 300w" sizes="auto, (max-width: 480px) 100vw, 480px" /></figure>



<p class="wp-block-paragraph">Then, Upload the &#8220;www.bin&#8221; file immediately after.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="456" height="162" data-attachment-id="14102" data-permalink="https://bitcoinversus.tech/2025/07/11/how-to-update-your-bitaxe-firmware-axeos-osmu-edition/screenshot-2025-07-10-202920/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?fit=456%2C162&amp;ssl=1" data-orig-size="456,162" data-comments-opened="1" data-image-title="Screenshot 2025-07-10 202920" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?fit=456%2C162&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?resize=456%2C162&#038;ssl=1" alt="" class="wp-image-14102" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?w=456&amp;ssl=1 456w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?resize=125%2C44&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202920.png?resize=300%2C107&amp;ssl=1 300w" sizes="auto, (max-width: 456px) 100vw, 456px" /></figure>



<p class="wp-block-paragraph">The uploading process is much quicker than a stock firmware update of an industrial machine. Each update shouldn&#8217;t take any longer than 15-30 seconds. <br /><br />Afterward, you will have a new dashboard with new features on the left of the GUI. You can also set the ASIC chip &#8220;frequency&#8221; and &#8220;core voltage&#8221; back to it&#8217;s normal state. If you&#8217;re feeling lucky, you can overclock your machine as well. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="327" data-attachment-id="14106" data-permalink="https://bitcoinversus.tech/2025/07/11/how-to-update-your-bitaxe-firmware-axeos-osmu-edition/screenshot-2025-07-10-202748/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?fit=1486%2C475&amp;ssl=1" data-orig-size="1486,475" data-comments-opened="1" data-image-title="Screenshot 2025-07-10 202748" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?fit=1024%2C327&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=1024%2C327&#038;ssl=1" alt="" class="wp-image-14106" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?w=1486&amp;ssl=1 1486w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=125%2C40&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=300%2C96&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=768%2C245&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=1024%2C327&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=1200%2C384&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/07/screenshot-2025-07-10-202748.png?resize=1320%2C422&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">Remember to save your settings. With the new firmware update, you know longer have to restart the machine like the old versions. </p>



<p class="wp-block-paragraph">Hope this helps. And happy mining. </p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/4k9QZVnI8xM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
