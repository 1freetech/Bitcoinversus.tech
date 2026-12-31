---
title: "Junction Brings Real-Time Multiplayer Editing to Circuit Board Design"
date: 2026-11-25
published: "2026-11-25T20:25:22"
modified: "2026-12-17T11:56:17"
wordpress_post_id: 35507
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/junction-kicad-real-time-collaborative-pcb-design-open-source-2026/"
featured_media_id: 35505
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Designing a printed circuit board with another engineer normally involves exchanging project files, reviewing revisions and resolving competing changes. Junction, an independent open-source fork of KiCad, takes a different approach: multiple people can edit the same schematic or board simultaneously, whether they use a desktop application or a web browser. Version 2.2.2 was reported on November 23, 2026, by <a href="https://blog.adafruit.com/?p=671163">Adafruit</a>.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:500px" ><a href="https://www.reddit.com/r/PCB/comments/1xxwpmw/realtime_collaborative_kicad/">Real-time collaborative KiCad</a><br> by<a href="https://www.reddit.com/user/MinecraftPhd/">u/MinecraftPhd</a> in<a href="https://www.reddit.com/r/PCB/">PCB</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">Original developer discussion, November 16, 2026: the author explains the motivation for creating a collaborative PCB editor. <a href="https://www.reddit.com/r/PCB/comments/1xxwpmw/realtime_collaborative_kicad/">Read on Reddit</a>.</p>



<h2 class="wp-block-heading">How simultaneous circuit design works</h2>



<p class="wp-block-paragraph">A schematic describes electrical connections between components. A PCB layout translates those connections into physical copper traces, footprints, vias and layers. Both representations must remain consistent. If one designer changes a connector while another routes its signals, an outdated copy of the board can create expensive rework.</p>



<p class="wp-block-paragraph">The <a href="https://github.com/JunctionEDA/junction">Junction repository</a> describes live cursors, component selections and edits, as well as named checkpoints, comment threads and an item-level GitHub merge workflow. A desktop client can record changes while disconnected and synchronize them when connectivity returns. The project also documents a limitation: simultaneous changes to the same property resolve in favor of the later value, rather than merging both values.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="640" data-attachment-id="35506" data-permalink="https://bitcoinversus.tech/junction-official-pcb-editor/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?fit=2400%2C1500&amp;ssl=1" data-orig-size="2400,1500" data-comments-opened="1" data-image-title="Junction Official Pcb Editor" data-image-description="" data-image-caption="&lt;p&gt;Junction’s official web PCB editor screenshot. Credit: JunctionEDA.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?fit=1024%2C640&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=1024%2C640&#038;ssl=1" alt="Junction PCB editor showing collaborator cursors on an STM32 board." class="wp-image-35506" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?w=2400&amp;ssl=1 2400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=125%2C78&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=300%2C188&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=768%2C480&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=1024%2C640&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=1536%2C960&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=2048%2C1280&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=1200%2C750&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/junction-official-pcb-editor.webp?resize=1320%2C825&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Junction’s official browser PCB editor screenshot shows named collaborator cursors. Credit: <a href="https://junctioneda.com/">JunctionEDA</a>.</figcaption></figure>



<p class="wp-block-paragraph">Junction is licensed under GPL-3.0 and opens ordinary KiCad project files from versions 6 through 10, according to its developers. It is not a plugin for stock KiCad. The project follows KiCad’s development branch and explicitly states that it is not endorsed by the upstream project.</p>



<h2 class="wp-block-heading">An AI agent becomes another collaborator</h2>



<p class="wp-block-paragraph">Junction also exposes a Model Context Protocol (MCP) interface. An external assistant can work through a Python harness to place parts, connect nets and propose layout changes. The AI service supplies its own model; Junction does not independently select or invoke a foundation model. Project permissions determine whether the connected assistant can make edits.</p>



<p class="wp-block-paragraph">The <a href="https://github.com/JunctionEDA/junction#how-the-demo-video-was-made">developer’s demonstration</a> reconstructs a Raspberry Pi Pico board using real application sessions orchestrated by scripts. It illustrates synchronization, but the maintainers explicitly say the demonstration board has not been fabricated and powered. Electrical rules checks and design rules checks are useful safeguards, not proof that a circuit will operate correctly.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=3NSjzMN1xyc">The Design Graveyard’s KiCad 10 tutorial</a> explains schematic capture, board layout and fabrication output.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/3NSjzMN1xyc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Independent KiCad 10 tutorial from The Design Graveyard: the video explains schematic capture, board layout, rule checks and fabrication output. It predates the Junction release and demonstrates standard KiCad rather than the collaborative fork.</p>



<h2 class="wp-block-heading">What engineering teams still need to verify</h2>



<p class="wp-block-paragraph">Before ordering a board, engineers must review component ratings, power sequencing, grounding, thermal performance and manufacturing limits. Our lessons on <a href="https://bitcoinversus.tech/2026/11/14/ospcb-008-kicad-10-drc-gerber-drill-fabrication-handoff/">design rules and Gerber files</a>, <a href="https://bitcoinversus.tech/2026/11/14/ospcb-007-signal-integrity-controlled-impedance-crosstalk-differential-pairs-kicad/">signal integrity</a>, <a href="https://bitcoinversus.tech/2026/11/20/ospcb-009-pcb-assembly-bom-pick-place-solder-paste-stencil/">PCB assembly</a> and <a href="https://bitcoinversus.tech/2026/11/21/ospcb-010-aoi-xray-in-circuit-functional-testing/">board inspection</a> explain why each stage matters.</p>



<p class="wp-block-paragraph">Junction’s contribution is reducing friction between people and tools during design. Its browser editor may help remote teams review changes without installing software. Self-hosting is also documented, but operators remain responsible for access control, backups and protecting proprietary designs. No independent multiuser stress test or fabricated-board validation was performed for the article.</p>



<p class="wp-block-paragraph">Primary sources: <a href="https://junctioneda.com/">official project website</a>, <a href="https://github.com/JunctionEDA/junction/releases">release history</a> and the project repository.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech research donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
