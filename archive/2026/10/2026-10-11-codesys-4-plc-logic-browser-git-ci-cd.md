---
title: "CODESYS 4 Brings PLC Logic Into the Browser"
date: 2026-10-11
published: "2026-10-11T20:08:08"
modified: "2026-10-11T20:08:08"
wordpress_post_id: 23721
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/codesys-4-plc-logic-browser-git-ci-cd/"
featured_media_id: 23719
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>CODESYS has released CODESYS 4, a new browser-based PLC engineering environment that brings IEC 61131-3 logic closer to modern software-development workflows. The first production release supports Structured Text and Ladder Diagram, stores projects as ordinary text files, and adds command-line build automation for Git and CI/CD pipelines.</strong></p>



<p class="wp-block-paragraph">The change is important because the PLC runtime itself is not being replaced. <a href="https://www.codesys.com/company/news-center/latest-news/codesys-4-version-1000-is-available/">CODESYS says Version 1.0.0.0</a> uses the same compiler, libraries, and controller runtime as CODESYS 3. What changes is the engineering layer around the logic: where projects live, how teams compare changes, how builds are automated, and which operating systems can host the development environment.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ffG1It16VCA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>CODESYS Group previews the architecture behind CODESYS 4, including the browser interface, platform-independent back end, text-based project storage, and command-line workflows.</em></figcaption></figure>



<h2 class="wp-block-heading">PLC logic is still IEC 61131-3</h2>



<p class="wp-block-paragraph">CODESYS 4 does not invent a new PLC language. It continues to use IEC 61131-3 programming concepts, with Structured Text and Ladder Diagram available in the first release.</p>



<p class="wp-block-paragraph">That continuity matters to controls engineers. Ladder logic still represents contacts, coils, conditions, and Boolean control in a visual form familiar to technicians. Structured Text still provides a higher-level textual language for calculations, state logic, reusable functions, and more complex program structures.</p>



<p class="wp-block-paragraph">The real change is that the source project is no longer trapped inside one large proprietary project file. CODESYS 4 stores projects as folders containing JSON, XML, and other text files that standard version-control tools can compare.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="835" height="500" data-attachment-id="23720" data-permalink="https://bitcoinversus.tech/codesys-development-system-plc-logic/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?fit=835%2C500&amp;ssl=1" data-orig-size="835,500" data-comments-opened="1" data-image-title="CODESYS PLC Logic Development System" data-image-description="&lt;p&gt;Official CODESYS development-system screenshot from codesys.com.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;CODESYS is an IEC 61131-3 development environment used for PLC programming across multiple languages and controller platforms. Image: CODESYS Group.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?fit=835%2C500&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?resize=835%2C500&#038;ssl=1" alt="CODESYS development system showing PLC project hierarchy, structured text, graphical logic, and task configuration." class="wp-image-23720" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?w=835&amp;ssl=1 835w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/codesys-development-system-plc-logic.png?resize=768%2C460&amp;ssl=1 768w" sizes="auto, (max-width: 835px) 100vw, 835px" /><figcaption class="wp-element-caption"><em>CODESYS is an IEC 61131-3 development environment used for PLC programming across multiple languages and controller platforms. Image: CODESYS Group.</em></figcaption></figure>



<h2 class="wp-block-heading">Projects can now behave more like software repositories</h2>



<p class="wp-block-paragraph">Text-based storage changes what engineering teams can do around PLC logic. Git can show which lines changed. Code reviews can happen before a change reaches a machine. Branches can isolate experimental work. Automated pipelines can rebuild libraries after every commit.</p>



<p class="wp-block-paragraph">CODESYS also ships a command-line tool called <code>c4-cli</code>. According to the release documentation, it can generate compiled libraries and boot applications, resolve dependencies, create workspaces, log into control systems, and support automated build processes.</p>



<p class="wp-block-paragraph">This is a significant cultural shift for industrial controls. PLC programs have historically been maintained more like machine documents than software repositories. Git and CI/CD move the workflow closer to the practices already common in application development, cloud infrastructure, and firmware engineering.</p>



<h2 class="wp-block-heading">The browser does not mean the PLC logic runs in the cloud</h2>



<p class="wp-block-paragraph">“Web-based” describes the user interface. It does not require a public-cloud connection. The CODESYS 4 back end can run on a local Windows or Linux workstation, on a server inside the company network, or eventually directly on higher-performance controllers. The browser is simply the front end used to reach the engineering environment.</p>



<p class="wp-block-paragraph">That distinction matters in factories and critical infrastructure where engineering networks may be intentionally isolated from the public internet.</p>



<h2 class="wp-block-heading">Linux becomes a first-class PLC engineering host</h2>



<p class="wp-block-paragraph">The new environment runs on Windows x64, Linux x64, and Linux ARM64. That opens PLC engineering workflows to development servers, industrial PCs, ARM systems, and automated build machines that do not run Windows.</p>



<p class="wp-block-paragraph">BitcoinVersus has followed this convergence from the hardware side. Our <a href="https://bitcoinversus.tech/2024/11/06/how-to-build-an-embedded-system-hardware-edition/">2024 embedded-systems guide</a> showed how controllers increasingly combine general-purpose processors, Linux-capable hardware, I/O, communications, and dedicated control logic inside the same machine architecture.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/PLC/comments/1wp8d22/codesys_4_first_impression/">CodeSys 4 first impression</a><br> by<a href="https://www.reddit.com/user/MStackoverflow/">u/MStackoverflow</a> in<a href="https://www.reddit.com/r/PLC/">PLC</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Early r/PLC reaction has been mixed: engineers like native Linux and Git-friendly text storage, while some argue Version 1.0 is too limited for everyday commissioning work. CODESYS representatives in the thread stressed that the first release deliberately targets only a narrow set of production use cases.</em></figcaption></figure>



<h2 class="wp-block-heading">Version 1.0 is intentionally limited</h2>



<p class="wp-block-paragraph">CODESYS is unusually explicit about what the first release does <em>not</em> do. Version 1.0 is approved primarily for two scenarios: Structured Text library development with automated compilation, and relatively small controller projects using limited digital or analog I/O through Modbus TCP.</p>



<p class="wp-block-paragraph">For commissioning and deeper online troubleshooting, CODESYS 3 remains the stronger tool. CODESYS 4 does not yet include the full set of online functions controls engineers expect, including Online Change, breakpoints, writing and forcing variables, and some live controller-monitoring capabilities.</p>



<p class="wp-block-paragraph">That makes the release closer to a new engineering foundation than a complete replacement for the mature V3 environment.</p>



<h2 class="wp-block-heading">Modbus TCP is one of the first practical device paths</h2>



<p class="wp-block-paragraph">The first CODESYS 4 release includes a Modbus configurator aimed at small applications. Modbus TCP moves the familiar Modbus register model across Ethernet/IP networking instead of the two-wire RS-485 physical layer used by Modbus RTU.</p>



<p class="wp-block-paragraph">That connects directly to our older <a href="https://bitcoinversus.tech/2024/09/20/how-to-read-modbus-rtu-rs-485-communication-linux-os-edition/">2024 Modbus RTU and RS-485 guide</a>. The register concepts remain recognizable, but the transport changes from serial communication to TCP/IP networking.</p>



<h2 class="wp-block-heading">Ladder logic is moving into software-development workflows</h2>



<p class="wp-block-paragraph">CODESYS is not alone. Siemens introduced XLad ladder programming inside Simatic AX earlier this year, pairing graphical ladder logic with Git and CI/CD workflows. The direction is increasingly clear: vendors are trying to preserve the readability controls technicians expect while making PLC projects easier to version, review, automate, and integrate with modern software tools.</p>



<p class="wp-block-paragraph"><a href="https://press.siemens.com/global/en/pressrelease/siemens-expands-accessibility-software-defined-automation-simatic-ax">Siemens says XLad</a> can switch between graphical and human-readable textual representations, with the text representation intended to support future AI-assisted control-logic development.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/zv4qQ-dH-IM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Instrumentation Tools demonstrates practical CODESYS ladder logic, showing why graphical PLC programming remains useful even as the surrounding engineering workflow becomes more software-like.</em></figcaption></figure>



<h2 class="wp-block-heading">Why version control matters more than it sounds</h2>



<p class="wp-block-paragraph">A PLC program can stop a conveyor, open a valve, start a motor, enable a robot, or change an interlock. Knowing exactly what changed between revisions is therefore an operational issue, not merely a software-development convenience.</p>



<p class="wp-block-paragraph">Text-based projects can make reviews more granular. A team can see that one rung, variable, function, or configuration file changed instead of comparing entire binary project archives manually.</p>



<p class="wp-block-paragraph">The networking side remains equally important. Our <a href="https://bitcoinversus.tech/2025/03/08/understanding-network-ports-and-their-importance-in-the-it-industry/">2025 network-port explainer</a> provides the foundation for understanding how engineering tools, PLC runtimes, Modbus TCP devices, gateways, and remote services communicate across industrial Ethernet networks.</p>



<h2 class="wp-block-heading">What changes for a controls technician today?</h2>



<ul class="wp-block-list"><li><strong>Ladder and Structured Text remain relevant.</strong> CODESYS 4 changes the development architecture more than the PLC languages.</li><li><strong>Git becomes easier to use.</strong> Projects are stored as text files instead of one opaque binary project.</li><li><strong>Linux can host the engineering environment.</strong> Windows is no longer the only practical development host.</li><li><strong>Builds can be automated.</strong> <code>c4-cli</code> supports headless compilation and CI/CD pipelines.</li><li><strong>CODESYS 3 still matters.</strong> Most full commissioning, debugging, forcing, and mature online workflows remain there for now.</li><li><strong>Small Modbus TCP applications are an early production target.</strong> Larger or more complex device projects may still be better served by V3.</li></ul>



<h2 class="wp-block-heading">Bottom line</h2>



<p class="wp-block-paragraph"><strong>CODESYS 4 does not replace PLC logic with conventional software development. It brings conventional software-development practices around PLC logic.</strong></p>



<p class="wp-block-paragraph">Ladder Diagram and Structured Text remain at the center. The news is that those programs can increasingly live in Git, build from a command line, run through automated pipelines, and be edited from a browser on Windows or Linux.</p>



<p class="wp-block-paragraph">The first release is narrow enough that many plant technicians will stay in CODESYS 3 for daily commissioning. But the architecture points toward a future where PLC logic is reviewed and maintained much more like the rest of a modern software stack.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> CODESYS 4 Version 1.0.0.0 is a production release for a deliberately limited set of use cases. It should not be described as a full replacement for CODESYS 3. Features, licensing, and supported workflows may expand in later releases.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for PLC logic, SCADA, industrial networking, Modbus, robotics, firmware, data centers, and emerging automation technology.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology reporting:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology news and education for informational purposes only.</em></p>
