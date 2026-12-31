---
title: "A 6502 Computer You Can Take Apart, One Circuit Board at a Time"
date: 2026-11-22
published: "2026-11-22T17:25:05"
modified: "2026-12-17T09:01:49"
wordpress_post_id: 34800
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/20c-open-source-modular-6502-computer-bus-arduino-learning-2026/"
featured_media_id: 34799
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Before computers became sealed laptops and single-board systems, their fundamental parts were easier to see: a processor, memory, a clock, and wires carrying addresses and data. Argentine electronics creator Carlinho Rienzi is reviving that hands-on experience with <strong>the 20c</strong>, an open-hardware, modular computer built around the classic MOS 6502 processor family. The project gained fresh attention when Adafruit featured it on <strong>November 20, 2026</strong>. The goal is education and experimentation, not a new commercial home-computer launch.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=6RXvpinVuIY">OsoLabs’ first 6502 project episode</a> introduces the processor pins and dedicated CPU board.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6RXvpinVuIY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>OsoLabs.tech, Episode 1, explores the 6502 CPU, its pins and a dedicated processor circuit board. Original project video in Spanish with English captions.</em></p>



<h2 class="wp-block-heading">A computer divided into visible components</h2>



<p class="wp-block-paragraph">Rather than soldering every part onto one motherboard, the 20c separates functions onto interchangeable circuit boards. The project describes modules for 6502-family CPUs, read-only memory (ROM), random-access memory (RAM), clock generation, bus connections, address-decoding glue logic, and peripheral input/output devices. Each module is approximately <strong>6 × 6 inches</strong>, providing physical room for test points and a nearby breadboard.</p>



<p class="wp-block-paragraph">The design is motivated by a real frustration of electronics labs: dozens of loose jumper wires can make breadboard experiments unreliable and debugging slow. A dedicated connector system joins address, data and expansion buses without rebuilding an entire tangle of cables for every lesson. Students can isolate one module, observe its signals, and then change the configuration while keeping the rest of the experiment recognizable.</p>



<h2 class="wp-block-heading">Why the 6502 remains a good teaching chip</h2>



<p class="wp-block-paragraph">The 6502 has an <strong>8-bit data bus</strong> and a <strong>16-bit address bus</strong>. Sixteen address signals can select 2¹⁶, or <strong>65,536 addresses</strong>, corresponding to a 64 KiB address space for a byte-addressed machine. A clock coordinates each operation; read/write control signals indicate whether the CPU is fetching or storing data. The design reveals where software becomes electrical activity, an idea also covered in our lessons on <a href="https://bitcoinversus.tech/2026/10/26/transistors-and-logic-gates/">transistors and logic gates</a> and <a href="https://bitcoinversus.tech/2026/10/24/ospcb-000-what-is-a-printed-circuit-board/">printed circuit boards</a>.</p>



<p class="wp-block-paragraph">OsoLabs documents the CPU board with a 40-pin socket, reset control, and headers exposing address, data and expansion lines. The published files include editable circuit designs, bills of materials and Gerber manufacturing data. Those are valuable engineering assets, but a board design file is not a guarantee that every student build will operate without soldering, electrical testing or troubleshooting.</p>



<h2 class="wp-block-heading">Turn an Arduino into a bus observer</h2>



<p class="wp-block-paragraph">An especially useful module connects an <strong>Arduino Mega</strong> so the microcontroller can function as a simple protocol analyzer. Instead of guessing why a program fails, a learner can inspect the CPU&#8217;s address lines, data values and control transitions. The creator&#8217;s third episode demonstrates the analyzer with the processor and clock modules. The Arduino observes signals; it is not a replacement for the original 6502 CPU in the experiment.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=kvjKdjx_K9g">OsoLabs’ third project episode</a> demonstrates the Arduino-based protocol analyzer and buses.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kvjKdjx_K9g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>OsoLabs.tech, Episode 3, demonstrates the Arduino Mega protocol-analyzer module and the 20c buses. Original project video in Spanish with English captions.</em></p>



<h2 class="wp-block-heading">Rebuild the ideas behind classic game machines</h2>



<p class="wp-block-paragraph">The modular approach can help explain differences between related processors. The project discusses 6502, 6510, 8502 and 6507 options, as well as peripheral chips associated with the Commodore 64 and Atari 2600. A corresponding CPU-and-I/O arrangement can teach how those machines were organized, although swapping a few boards does <strong>not</strong> create a fully compatible console with its original graphics, sound, timing and software.</p>



<p class="wp-block-paragraph">Our coverage of the <a href="https://bitcoinversus.tech/2026/10/08/gaming-atari-800xl-returns-mechanical-keyboard-hdmi-basic/">revived Atari 800XL</a> looks at retro computing from the modern product side, while the <a href="https://bitcoinversus.tech/2026/10/08/what-is-raspberry-pi-tiny-computer-linux-coding-electronics/">Raspberry Pi introduction</a> explains a more integrated learning computer. The 20c goes in the opposite direction: it deliberately exposes the pieces modern machines hide.</p>



<h2 class="wp-block-heading">Open design does not mean a finished boxed product</h2>



<p class="wp-block-paragraph">The creator’s <a href="https://github.com/osolabstech/The20c">public GitHub repository</a> contains episode-based hardware design files, including CPU, clock, analyzer, ROM and glue-logic materials, under a CERN open-hardware license. The creator’s <a href="https://en.osolabs.tech/home">project site</a> supplies English articles and Spanish-language demonstrations. Neither source establishes broad commercial availability, a standardized kit price, or independently certified performance.</p>



<p class="wp-block-paragraph">The 20c is worth watching because it transforms abstract computer architecture into something that can be probed, modified and understood. The most meaningful next steps are additional documented modules, reproducible builds and verified example programs, not raw clock-speed claims.</p>



<p class="wp-block-paragraph"><strong>Primary references:</strong> <a href="https://blog.adafruit.com/2026/11/20/the-20c-is-a-6502-modular-learning-computer/">Adafruit, November 20 feature</a>; <a href="https://en.osolabs.tech/the20c/the-20c-episode-1-cpu-6502">OsoLabs Episode 1 technical documentation</a>; <a href="https://en.osolabs.tech/the20c/the-20c-episode-3-duino-protocol-analyzer">OsoLabs Episode 3</a>; <a href="https://github.com/osolabstech/The20c">20c hardware source repository</a>.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech voluntary QR code supporting independent research" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
