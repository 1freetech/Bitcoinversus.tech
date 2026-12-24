---
post_id: 14464
title: "How To Flash NerdAxe Firmware Using Bitaxetool"
published: "2025-08-24T12:54:23"
modified: "2026-09-28T22:46:34"
canonical_url: "https://bitcoinversus.tech/2025/08/24/how-to-flash-nerdaxe-firmware-using-bitaxetool/"
status: publish
categories: [57414501,2509703,6,27318186]
featured_media: 12661
---


<p class="wp-block-paragraph"><code><strong>Esptool.py</strong></code> is a Python-based utility created by Espressif for <a href="https://bitcoinversus.tech/2025/02/25/how-to-fix-a-bricked-suprahex/">flashing firmware</a> onto ESP8266 and ESP32 chips. It operates cross-platform—working on Windows, Linux, and macOS—and is executed from the command line using Python. Although its name ends in <code>.py</code>, users interact with it using simple terminal commands, not actual Python code. </p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="768" height="1024" data-attachment-id="12659" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/img_1275-1/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?fit=3024%2C4032&amp;ssl=1" data-orig-size="3024,4032" data-comments-opened="1" data-image-meta="{&quot;aperture&quot;:&quot;2.2&quot;,&quot;camera&quot;:&quot;iPhone 16&quot;,&quot;created_timestamp&quot;:&quot;1744662111&quot;,&quot;focal_length&quot;:&quot;2.2200000286119&quot;,&quot;iso&quot;:&quot;640&quot;,&quot;shutter_speed&quot;:&quot;0.025&quot;,&quot;orientation&quot;:&quot;1&quot;,&quot;latitude&quot;:&quot;33.757677777778&quot;,&quot;longitude&quot;:&quot;-85.0336&quot;}" data-image-title="IMG_1275 (1)" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?fit=768%2C1024&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=768%2C1024&#038;ssl=1" alt="" class="wp-image-12659" style="width:213px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?w=3024&amp;ssl=1 3024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=94%2C125&amp;ssl=1 94w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=225%2C300&amp;ssl=1 225w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=768%2C1024&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=1152%2C1536&amp;ssl=1 1152w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=1536%2C2048&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=900%2C1200&amp;ssl=1 900w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=600%2C800&amp;ssl=1 600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=450%2C600&amp;ssl=1 450w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=300%2C400&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=150%2C200&amp;ssl=1 150w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=1200%2C1600&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?resize=1320%2C1760&amp;ssl=1 1320w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/img_1275-1.jpg?w=2000&amp;ssl=1 2000w" sizes="auto, (max-width: 768px) 100vw, 768px" /><figcaption class="wp-element-caption"><em><sup><sub>She&#8217;s a little dusty, but she&#8217;s still kicking!</sub></sup></em></figcaption></figure>



<p class="wp-block-paragraph">The command-line arguments passed to <code>esptool.py</code> are Python-native in origin but are structured for use in standard shell environments, making them platform-agnostic. </p>



<p class="wp-block-paragraph">As long as Python is installed and the correct USB drivers are present, the same flashing commands can be run on any OS.</p>



<p class="wp-block-paragraph"><code><strong>Bitaxetool</strong></code>, on the other hand, is a simplified wrapper built around <code>esptool.py</code>, designed specifically for open-source <a href="https://bitcoinversus.tech/2025/01/23/suprahex-bitcoin-mining-machine-review/">Bitcoin mining</a> boards like the Bitaxe and NerdAxe. It abstracts away low-level details such as flash offsets and chip configurations, streamlining the flashing process with minimal input. </p>



<p class="wp-block-paragraph">Under the hood, it still relies on <code>esptool.py</code> to perform the actual data transmission and flashing. When you run a command like <code>bitaxetool -p COM6 -f firmware.bin</code>, you&#8217;re essentially instructing a Python script to call specific <code>esptool.py</code> functions with preconfigured parameters suitable for devices like the ESP32-S3.</p>



<p class="wp-block-paragraph" style="font-size:clamp(14px, 0.875rem + ((1vw - 3.2px) * 1.961), 18px);"><strong>Flashing The Machine:</strong></p>



<p class="wp-block-paragraph">Before initiating <a href="https://bitcoinversus.tech/2025/03/12/serial-communication-and-its-role-in-data-transmission/">serial communication</a> with a Bitaxe or NerdAxe machine using a USB connection, you must ensure that a few essential packages and drivers are installed. First, <a href="https://bitcoinversus.tech/2025/03/03/pip-installs-packages-pip-overview/">install <strong>Python</strong></a> (preferably version 3.7 or higher) from the official Python website, making sure to check the box to add Python to your system PATH. </p>



<p class="wp-block-paragraph">Next, install the <code>esptool</code> Python package by running:</p>



<p class="wp-block-paragraph"><code><em>pip install esptool</em></code> </p>



<p class="wp-block-paragraph">Which enables direct flashing and communication with ESP32 chips. </p>



<p class="wp-block-paragraph">For Windows users, it’s also necessary to install the <strong>Silicon Labs CP210x USB to UART Bridge VCP Driver</strong> or the <strong>CH340 driver</strong> (Likely the CH340), depending on your board’s USB interface. </p>



<p class="wp-block-paragraph">Once all drivers and tools are installed, you’ll be able to access and flash the device via serial ports such as <code>COM6</code> using tools like <code>esptool.py</code> or <code>bitaxetool</code>.</p>



<p class="wp-block-paragraph">To flash the NerdAxe firmware onto an ESP32-S3-based device, connect the microcontroller to your machine using a known working USB cable. Identify the correct COM port, and then run the following <a href="https://bitcoinversus.tech/2025/03/14/command-5-man-linux-os/">command</a> from your terminal:</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="952" height="82" data-attachment-id="12632" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/image-198/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?fit=952%2C82&amp;ssl=1" data-orig-size="952,82" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?fit=952%2C82&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?resize=952%2C82&#038;ssl=1" alt="" class="wp-image-12632" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?w=952&amp;ssl=1 952w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?resize=125%2C11&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?resize=300%2C26&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-4.png?resize=768%2C66&amp;ssl=1 768w" sizes="auto, (max-width: 952px) 100vw, 952px" /></figure>



<pre class="wp-block-preformatted"><code>bitaxetool -p COM6 -f C:Usersmatth_fdi14d3Downloadsesp-miner-factory-nerd101–v2.1.5.bin<br></code></pre>



<p class="wp-block-paragraph">In this command:</p>



<ul class="wp-block-list">
<li><code>-p COM6</code> specifies the serial port connected to the ESP32-S3.</li>



<li><code>-f</code> defines the full path to the compiled firmware <code>.bin</code> file.</li>
</ul>



<p class="wp-block-paragraph">After executing the command, <code><a href="https://bitcoinversus.tech/2025/02/25/how-to-fix-a-bricked-suprahex/">bitaxetool</a></code> will automatically invoke <code>esptool.py v4.8.1</code>, detect the ESP32-S3 (QFN56, revision v0.2), and upload the flashing stub. </p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="944" height="370" data-attachment-id="12650" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/screenshot-2025-04-14-201335-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?fit=944%2C370&amp;ssl=1" data-orig-size="944,370" data-comments-opened="1" data-image-title="Screenshot 2025-04-14 201335" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?fit=944%2C370&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?resize=944%2C370&#038;ssl=1" alt="" class="wp-image-12650" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?w=944&amp;ssl=1 944w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?resize=125%2C49&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?resize=300%2C118&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-1-e1744718412335.png?resize=768%2C301&amp;ssl=1 768w" sizes="auto, (max-width: 944px) 100vw, 944px" /></figure>



<p class="wp-block-paragraph">The chip features WiFi, BLE, 8MB Embedded PSRAM, and a 40MHz crystal oscillator. Flash memory is erased from <code>0x00000000</code> to <code>0x00f11fff</code>, and the compressed 15.8MB firmware is written and verified by hash integrity.</p>



<figure class="wp-block-gallery has-nested-images columns-default is-cropped wp-block-gallery-1 is-layout-flex wp-block-gallery-is-layout-flex">
<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="944" height="200" data-attachment-id="12648" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/screenshot-2025-04-14-201335/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?fit=944%2C200&amp;ssl=1" data-orig-size="944,200" data-comments-opened="1" data-image-title="Screenshot 2025-04-14 201335" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?fit=944%2C200&amp;ssl=1" data-id="12648" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?resize=944%2C200&#038;ssl=1" alt="" class="wp-image-12648" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?w=944&amp;ssl=1 944w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?resize=125%2C26&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?resize=300%2C64&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-2025-04-14-201335-e1744718262602.png?resize=768%2C163&amp;ssl=1 768w" sizes="auto, (max-width: 944px) 100vw, 944px" /></figure>
</figure>



<p class="wp-block-paragraph">The process ends with a clean hard reset via the RTS pin, signaling a successful flash cycle. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="471" height="84" data-attachment-id="12634" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/image-199/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?fit=471%2C84&amp;ssl=1" data-orig-size="471,84" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?fit=471%2C84&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?resize=471%2C84&#038;ssl=1" alt="" class="wp-image-12634" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?w=471&amp;ssl=1 471w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?resize=125%2C22&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-5.png?resize=300%2C54&amp;ssl=1 300w" sizes="auto, (max-width: 471px) 100vw, 471px" /></figure>



<p class="wp-block-paragraph"><strong>Congratulations!</strong> You are now ready to connect the NerdAxe to your power supply and configure the setting. </p>



<p class="wp-block-paragraph"></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="367" height="207" data-attachment-id="12656" data-permalink="https://bitcoinversus.tech/2025/04/15/how-to-flash-nerdaxe-firmware-to-esp32-s3-using-bitaxetool/image-200/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?fit=367%2C207&amp;ssl=1" data-orig-size="367,207" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?fit=367%2C207&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?resize=367%2C207&#038;ssl=1" alt="" class="wp-image-12656" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?w=367&amp;ssl=1 367w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?resize=125%2C71&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-6.png?resize=300%2C169&amp;ssl=1 300w" sizes="auto, (max-width: 367px) 100vw, 367px" /></figure>



<p class="wp-block-paragraph"></p>



<p class="wp-block-paragraph">If needed, further configuration can be applied via UART serial or the config CSV before flashing.</p>



<figure class="wp-block-embed is-type-rich is-provider-embed wp-block-embed-embed"><div class="wp-block-embed__wrapper">
<a href="https://bsky.app/profile/bitcoinversus.bsky.social/post/3lfxg2mzcs22l" rel="nofollow">https://bsky.app/profile/bitcoinversus.bsky.social/post/3lfxg2mzcs22l</a>
</div></figure>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/F5Qa7ZSALGs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
