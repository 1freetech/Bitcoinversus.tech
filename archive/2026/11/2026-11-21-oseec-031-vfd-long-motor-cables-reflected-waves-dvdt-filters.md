---
title: "OSEEC.031: Why Long VFD Motor Cables Cause Voltage Spikes"
date: 2026-11-21
published: "2026-11-21T10:19:20"
modified: "2026-12-10T12:14:12"
wordpress_post_id: 34320
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/oseec-031-vfd-long-motor-cables-reflected-waves-dvdt-filters/"
featured_media_id: 34319
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSEEC.031</strong> explains why the cable connecting a variable-frequency drive (VFD) to a motor can affect winding insulation even when the motor operates at the commanded speed. Modern drives synthesize AC from rapid pulse-width-modulated voltage transitions. A long motor lead behaves partly like a transmission line, allowing portions of a fast voltage wave to reflect at impedance changes. The resulting terminal peak can exceed the voltage step launched by the inverter.</p>



<p class="wp-block-paragraph">The preceding <a href="https://bitcoinversus.tech/2026/11/21/oseec-030-vfd-braking-resistors-dc-bus-overvoltage-choppers/">OSEEC.030</a> addressed DC-bus overvoltage during braking. Reflected-wave overvoltage is a <strong>different phenomenon</strong> occurring at the motor end of a PWM cable. <a href="https://bitcoinversus.tech/2026/10/11/oseec-018-variable-frequency-drive-engineering-rectifier-dc-bus-pwm-vector-harmonics/">OSEEC.018</a> reviews how the inverter produces its switching waveform.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/JDkcU9d-SXA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Rockwell Automation, “Reflected Wave and Understanding Motor Lead Length Restrictions” (September 2017). Official manufacturer explanation of cable-length limits and reflected waves on PowerFlex drive installations.</em></figcaption></figure>



<h2 class="wp-block-heading">Why a cable can increase the voltage at a motor</h2>



<p class="wp-block-paragraph">A switching edge travels along the conductor and encounters the motor’s input impedance. When the cable’s surge impedance and the terminating impedance differ, part of the edge reflects. Depending on propagation delay and the edge’s rise time, reflected and incoming voltages can overlap near the motor terminals. ABB’s <a href="https://new.abb.com/drives/branchen-und-applikationen/motors-and-drives-in-potentially-explosive-atmospheres/effects-of-variable-speed-drives-to-motors">motor protection guidance</a> describes steep edges, insulation stress and common-mode effects; Rockwell’s <a href="https://www.rockwellautomation.com/en-pr/company/news/magazines/control-multiple-motors-with-just-1-vfd.html">application explanation</a> lists cable properties, drive rise time and motor impedance among relevant factors.</p>



<p class="wp-block-paragraph">Longer cable increases the opportunity for the returning wave to separate from the incoming edge, but there is no universal safe distance. Actual limits depend on drive model, voltage class, switching characteristics, cable design, insulation rating, grounding arrangement and any output filters. An installation outside manufacturer limits requires engineering review, not a guessed extra safety margin.</p>



<h2 class="wp-block-heading">A numerical example: rise time is not switching frequency</h2>



<p class="wp-block-paragraph">Imagine an <em>illustrative</em> inverter output step changing 600 volts in 0.20 microseconds. Its average edge steepness is <strong>600 V ÷ 0.20 µs = 3,000 V/µs</strong>, or <strong>3 kV/µs</strong>. The calculation describes the rising edge; it does not establish the motor’s peak reflected voltage. The switching frequency instead counts how many switching events occur per second. Both quantities can matter, but they are not interchangeable.</p>



<p class="wp-block-paragraph">In a simplified ideal model, a strongly positive reflection can cause the instantaneous motor-terminal voltage change to approach twice the incident step. Real motors, cable loss, termination impedance and repeated edges complicate that approximation. ABB warns that certain applications can produce terminal stresses well above the motor’s nominal voltage; a calculated pulse is not a substitute for a qualified insulation assessment.</p>



<h2 class="wp-block-heading">Output reactor, dV/dt filter or sine-wave filter?</h2>



<p class="wp-block-paragraph">An <strong>output reactor</strong> adds impedance and can moderate some switching effects, but cannot guarantee sufficient insulation protection for every long cable. A <strong>dV/dt filter</strong> is designed to reduce voltage-edge steepness and reflected-wave stress under specified conditions. A <strong>sine-wave filter</strong> attenuates PWM components more extensively so the motor sees a smoother waveform. All options require compatible ratings, placement, thermal management and approval from the drive and filter manufacturers.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/pa5ahqXBaPg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>IREM SpA, “Passive filters for motor protection: how to protect motors with VFD inverters” (February 2026). Manufacturer overview of output filters, voltage spikes and long-cable protection.</em></figcaption></figure>



<p class="wp-block-paragraph">Do not confuse motor-side filtering with an input harmonic or electromagnetic-interference filter. They solve different problems. Common-mode bearing currents may also require dedicated mitigation. <a href="https://new.abb.com/motors-generators/iec-low-voltage-motors/articles">ABB’s bearing-current guidance</a> cautions against assuming one corrective measure works for every installation.</p>



<h2 class="wp-block-heading">Read-only field assessment</h2>



<p class="wp-block-paragraph">Record the drive model and voltage class, motor nameplate and inverter-duty rating, actual installed lead length, cable type, shield termination, and presence of a manufacturer-approved output filter. Compare the complete configuration against the drive manual and motor insulation requirements. Document prior motor failures, abnormal cable heating and maintenance history. <strong>Checkpoint:</strong> Two installations have the same motor-lead length and drive voltage. Must they produce the same terminal voltage peak? <strong>Answer:</strong> No. A voltage step can reflect where the cable and motor have different impedances, meaning they oppose the fast-changing signal differently. Cable construction, switching-edge speed and the output filter also affect the result. Compare each complete drive–cable–motor combination against manufacturer guidance rather than treating cable length as sufficient. <a href="https://bitcoinversus.tech/2026/10/09/oseec-017-motor-starting-engineering-inrush-voltage-dip-dol-soft-starters-vfds-starter-selection/">OSEEC.017</a> explains drive selection, while <a href="https://bitcoinversus.tech/2026/11/20/oseec-029-safe-torque-off-sto-vfd-motor-safety-isolation/">OSEEC.029</a> distinguishes Safe Torque Off from electrical isolation.</p>



<p class="wp-block-paragraph">Never attach an ordinary grounded oscilloscope probe to an energized VFD output, disconnect motor leads under power or bypass enclosure interlocks. High-energy switching circuits require qualified personnel, approved differential instrumentation and documented isolation procedures. <strong>Learning conclusion:</strong> motor-lead length is an engineering variable, not a stand-alone filter specification. Evaluate the entire drive–cable–motor system before selecting protection.</p>
