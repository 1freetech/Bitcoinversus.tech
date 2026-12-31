---
title: "OSPCB.011: Diagnosing PCB Open Circuits and Short Circuits"
date: 2026-11-22
published: "2026-11-22T11:08:37"
modified: "2026-12-17T16:04:09"
wordpress_post_id: 34669
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/ospcb-011-diagnosing-pcb-open-short-circuits-continuity-netlist/"
featured_media_id: 34666
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSPCB.011</strong> advances the printed circuit board (PCB) engineering course from production inspection to systematic fault diagnosis. A PCB that looks undamaged may contain a fractured copper path, an unintended solder bridge, or a failed connection. The correct starting point is an intended circuit and testable hypothesis, not a multimeter beep. Review <a href="https://bitcoinversus.tech/2026/11/21/ospcb-010-aoi-xray-in-circuit-functional-testing/">OSPCB.010, How Circuit Boards Are Inspected and Tested</a>, before proceeding.</p>



<h2 class="wp-block-heading">Objectives and prerequisites</h2>



<ul class="wp-block-list"><li>Distinguish an <strong>open</strong> from a <strong>short</strong> and from legitimately low resistance.</li>
<li>Identify nets and test pads using a schematic or KiCad layout.</li>
<li>Apply a safe, power-off continuity-testing procedure.</li>
<li>Document evidence and explain when a reading remains inconclusive.</li></ul>



<p class="wp-block-paragraph"><strong>Prerequisites:</strong> elementary direct-current (DC) circuits, multimeter functions, schematic symbols, and <a href="https://bitcoinversus.tech/2026/10/24/ospcb-002-pads-vias-through-holes/">OSPCB.002 on pads and vias</a>. Practice with an unpowered isolated training board rather than operational mining or data-center hardware.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=DLO1LMjQN34">DigiKey and Becky Stern’s multimeter tutorial</a> demonstrates continuity checks and meter setup.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/DLO1LMjQN34?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>DigiKey Electronics and Becky Stern, “How To Use a Multimeter,” demonstrate continuity checks and meter setup.</em></figcaption></figure>



<h2 class="wp-block-heading">Open circuits versus short circuits</h2>



<p class="wp-block-paragraph">An <strong>open circuit</strong> interrupts an intended electrical path: a cracked trace, damaged via, lifted solder pad, or broken connector can leave two points disconnected. A <strong>short circuit</strong> adds an unintended conductive path between points that should remain isolated: a solder bridge, metal fragment, or insulation failure may connect two separate nets. A <strong>net</strong> is the set of nodes that the circuit design intends to connect.</p>



<p class="wp-block-paragraph">Low resistance cannot establish a short without context. Ground copper, coil windings, current-sensing resistors, and certain power rails may read low by design. Likewise, a continuity beep represents an instrument-dependent resistance threshold, not proof of correct operation. Fluke explains why <a href="https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-test-for-continuity">beep behavior and resistance values</a> require careful interpretation.</p>



<h2 class="wp-block-heading">Safety: measure resistance only when isolated</h2>



<p class="wp-block-paragraph"><strong>Disconnect every power source before continuity, resistance, or diode measurements.</strong> Stored charge can persist even after disconnection. Follow equipment-specific shutdown, lockout, discharge, and absence-of-voltage procedures; hazardous circuits require authorized qualified personnel. Never treat a disconnected mains supply, power conversion unit, ASIC hashboard, or battery pack as automatically safe. See <a href="https://www.fluke.com/en-us/learn/blog/maintenance-monitoring/how-to-use-a-multimeter-guide">Fluke’s official multimeter guidance</a>.</p>



<h2 class="wp-block-heading">Trace the designed path using a schematic and netlist</h2>



<p class="wp-block-paragraph">Start with the correct board revision and locate the suspected net in the schematic. Follow it through pads, vias, copper traces, connectors, and test points. KiCad&#8217;s <strong>Highlight Net</strong> function illuminates the selected connection, while cross-probing links schematic elements to PCB elements. Its <strong>Design Rules Checker (DRC)</strong> identifies selected layout errors against the configured netlist and design constraints, but cannot prove that a manufactured board has no cracked traces. Consult <a href="https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html">KiCad&#8217;s PCB Editor documentation</a> and <a href="https://bitcoinversus.tech/2026/11/14/ospcb-008-kicad-10-drc-gerber-drill-fabrication-handoff/">OSPCB.008 on fabrication handoff</a>.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=OZhVRyuPJuA">DIY Hideout’s KiCad 9.0 rule-check tutorial</a> illustrates software-based electrical and design checks.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/OZhVRyuPJuA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>DIY Hideout, “Step-by-Step ERC &amp; DRC Checks in KiCad 9.0” (2025), shows software checks; a clean DRC report does not replace physical testing.</em></figcaption></figure>



<h2 class="wp-block-heading">A reproducible seven-step fault-finding workflow</h2>



<ol class="wp-block-list"><li><strong>Identify the assembly:</strong> record board model, revision, serial reference when permitted, symptom, and tested nets.</li>
<li><strong>Inspect under magnification:</strong> look for mechanical damage, solder bridges, corrosion, lifted pads, or residue. Photograph suspect regions.</li>
<li><strong>Confirm the expected topology:</strong> read the schematic or approved test map before deciding which points should connect.</li>
<li><strong>Verify the meter:</strong> select the correct input terminals and mode. Short the tips together to estimate lead and contact resistance.</li>
<li><strong>Check intended continuity:</strong> test separated accessible points on one net. An open reading may indicate a break, incorrect endpoint, or poor contact.</li>
<li><strong>Check intended isolation:</strong> test nets expected to remain separate. Low readings may be caused by components or parallel paths, not necessarily a fault.</li>
<li><strong>Document and escalate:</strong> log units, probe locations, meter model, readings, board condition, and the next permitted inspection. Avoid speculative power injection.</li></ol>



<h2 class="wp-block-heading">Interpret the measurement rather than the beep</h2>



<figure class="wp-block-table"><table><thead><tr><th>Observation</th><th>Possible causes</th><th>Next evidence</th></tr></thead><tbody><tr><td>No continuity across an expected connection</td><td>Open trace, bad probe contact, or wrong test points</td><td>Confirm net and check intermediate exposed pads</td></tr><tr><td>Low resistance from supply to ground</td><td>Designed low impedance or an unintended bridge</td><td>Compare with schematic and equivalent known-good board</td></tr><tr><td>Adjacent pads show continuity</td><td>Same assigned net or solder bridge</td><td>Inspect layout net labels and magnified assembly image</td></tr></tbody></table></figure>



<p class="wp-block-paragraph"><strong>Illustrative calculation:</strong> suppose shorted meter leads read 0.3 Ω, and an unpowered training-board connection reads 0.5 Ω. Subtracting yields an apparent 0.2 Ω contribution from the test path. The estimate is vulnerable to probe pressure, resolution, and parallel conductive paths. No specific component failure threshold follows from an invented example. For a mining-hardware comparison, review <a href="https://bitcoinversus.tech/2026/11/14/oshre-008-hashboard-continuity-resistance-checks-short-circuit-baselines/">OSHRE.008 on hashboard resistance baselines</a>.</p>



<h2 class="wp-block-heading">Hands-on lab: a removable-jumper open fault</h2>



<p class="wp-block-paragraph"><strong>Equipment:</strong> an isolated unpowered practice circuit with two test pads joined by a removable jumper, a digital multimeter, and a hand-drawn connection map. The described exercise is instructional, not an editor-verified hardware test. Never use a plugged-in board.</p>



<ol class="wp-block-list"><li>Predict which two test points should show continuity with the jumper installed.</li>
<li>Check the meter&#8217;s probe-short baseline and record the connection reading.</li>
<li>Remove the jumper to create a controlled open; test the same pair again.</li>
<li>Reinstall the jumper, repeat the check, and document why the changing readings support the hypothesis.</li></ol>



<h2 class="wp-block-heading">Knowledge check with answer key</h2>



<p class="wp-block-paragraph"><strong>Q1:</strong> Does a beep between a supply rail and ground prove a short? <strong>Answer:</strong> No. The meter beeps below its own resistance threshold. A deliberately low-resistance rail or a parallel path through other components can meet that threshold without an unintended bridge. Compare the reading with the schematic and a known-good reference for that board revision.</p>



<p class="wp-block-paragraph"><strong>Q2:</strong> Can a physical PCB fail even after the KiCad design passes DRC? <strong>Answer:</strong> Yes. DRC evaluates the digital layout against configured rules. It cannot observe whether the finished board has a cracked trace or a solder bridge.</p>



<p class="wp-block-paragraph"><strong>Q3:</strong> What supports diagnosis of the training-board open? <strong>Answer:</strong> A repeatable open reading with the jumper removed and restored continuity when it is reinstalled support the diagnosis. Changing only the jumper ties the change in the reading to that known path, assuming there is no parallel route between the pads.</p>



<h2 class="wp-block-heading">References and next steps</h2>



<p class="wp-block-paragraph">Review <a href="https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-resistance">Fluke’s resistance-measurement instructions</a> and <a href="https://bitcoinversus.tech/2026/11/14/ospcb-007-signal-integrity-controlled-impedance-crosstalk-differential-pairs-kicad/">OSPCB.007 on signal integrity</a>. The engineering principle is to correlate test results with circuit intent, not to replace reasoning with a single beep.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech 5,000-sat donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
