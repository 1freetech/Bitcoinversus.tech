---
title: "OSEEC.033: How VFD Line Reactors and DC Chokes Reduce Harmonics"
date: 2026-11-26
published: "2026-11-26T12:05:57"
modified: "2026-12-09T23:11:03"
wordpress_post_id: 35791
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/oseec-033-vfd-line-reactors-dc-link-chokes-harmonics/"
featured_media_id: 34319
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Open Source Electrical Engineering | Intermediate | 30–40 minutes</strong></p>

<p class="wp-block-paragraph">Variable frequency drives (VFDs) adjust a motor’s speed by varying the frequency of the electricity supplied to it. They can deliver smooth motor torque while drawing highly distorted current from the electrical supply. Harmonics are frequency components at whole-number multiples of the supply frequency. Input reactors and direct-current (DC) link chokes are inductors placed on different sides of the rectifier; both can reduce distortion, but their location determines which components they protect and what trade-offs they introduce.</p>

<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="600" height="396" data-attachment-id="35789" data-permalink="https://bitcoinversus.tech/rl-soutions-page-600x396/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?fit=600%2C396&amp;ssl=1" data-orig-size="600,396" data-comments-opened="1" data-image-title="OSEEC.033 — MTE line and load reactors" data-image-description="" data-image-caption="&lt;p&gt;Manufacturer product photograph: MTE Corporation RL series line and load reactors.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?fit=600%2C396&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?resize=600%2C396&#038;ssl=1" alt="Industrial three-phase reactors" class="wp-image-35789" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?w=600&amp;ssl=1 600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rl-soutions-page-600x396-1.png?resize=300%2C198&amp;ssl=1 300w" sizes="auto, (max-width: 600px) 100vw, 600px" /><figcaption class="wp-element-caption">MTE Corporation: <a href="https://mtecorp.com/products/reactors/rl-reactors/">RL line and load reactor product photograph</a>.</figcaption></figure>

<h2 class="wp-block-heading">Prerequisites</h2>

<p class="wp-block-paragraph">Review <a href="https://bitcoinversus.tech/2026/10/11/oseec-018-variable-frequency-drive-engineering-rectifier-dc-bus-pwm-vector-harmonics/">VFD fundamentals</a>, <a href="https://bitcoinversus.tech/2026/10/07/oseec-015-power-quality-engineering-harmonics-thd-voltage-sags-swells-transients-measurement/">power quality</a>, <a href="https://bitcoinversus.tech/2026/11/21/oseec-031-vfd-long-motor-cables-reflected-waves-dvdt-filters/">reflected waves</a> and <a href="https://bitcoinversus.tech/2026/11/22/oseec-032-vfd-motor-shaft-voltage-bearing-currents-edm-fluting/">motor bearing currents</a>.</p>

<h2 class="wp-block-heading">Learning objectives</h2>

<ul class="wp-block-list"><li>Explain why a six-pulse rectifier draws harmonic current.</li><li>Distinguish AC input reactors from DC-link chokes and output filters.</li><li>Calculate current total harmonic distortion and approximate reactor inductance.</li><li>Evaluate component selection and verification without unsafe energized work.</li></ul>

<h2 class="wp-block-heading">Why the rectifier distorts current</h2>

<p class="wp-block-paragraph">A conventional three-phase six-pulse diode bridge is a rectifier: it converts alternating current (AC) into a unidirectional output with six pulses per supply cycle. The bridge charges a DC-link capacitor. Without sufficient series impedance, charging current concentrates around portions of the supply waveform when rectified voltage exceeds capacitor voltage. The narrow current pulses contain harmonic components. Under balanced ideal six-pulse operation, characteristic harmonic orders are 6k ± 1, including the fifth, seventh, eleventh and thirteenth. At 60 Hz, the fifth and seventh occur at 300 and 420 Hz. Actual spectra depend on supply imbalance, source impedance, loading and drive topology.</p>

<p class="wp-block-paragraph">Inductance resists rapid current changes according to v = L × di/dt. Additional series inductance broadens conduction and can reduce peak current and harmonic distortion. It does not make a conventional diode rectifier equivalent to an active front end.</p>

<h2 class="wp-block-heading">AC input reactor versus DC-link choke</h2>

<p class="wp-block-paragraph">An AC line reactor places inductance in each incoming phase before the rectifier. It can buffer certain supply disturbances and limit rapid current changes through the input bridge. A DC-link choke sits in the intermediate DC circuit, after rectification; it smooths DC current ripple and indirectly improves the AC input waveform. Its position means it cannot provide the same upstream bridge protection as an AC reactor. Neither input component directly addresses reflected-wave motor-terminal overvoltage, which requires evaluation of the output cable and appropriate output-side mitigation.</p>

<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="893" height="688" data-attachment-id="35790" data-permalink="https://bitcoinversus.tech/imgtemp2kh/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?fit=893%2C688&amp;ssl=1" data-orig-size="893,688" data-comments-opened="1" data-image-title="OSEEC.033 — MTE DC link chokes" data-image-description="" data-image-caption="&lt;p&gt;Manufacturer product photograph: MTE Corporation DC link chokes.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?fit=893%2C688&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?resize=893%2C688&#038;ssl=1" alt="DC link chokes in several sizes" class="wp-image-35790" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?w=893&amp;ssl=1 893w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?resize=125%2C96&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?resize=300%2C231&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/imgtemp2kh.png?resize=768%2C592&amp;ssl=1 768w" sizes="auto, (max-width: 893px) 100vw, 893px" /><figcaption class="wp-element-caption">MTE Corporation: <a href="https://mtecorp.com/products/link-chokes/">DC-link choke product photograph</a>.</figcaption></figure>

<p class="wp-block-paragraph">For further instruction, watch Eaton’s <a href="https://www.youtube.com/watch?v=U36ywxWHIy8">line reactor and DC choke explanation</a> and <a href="https://www.youtube.com/watch?v=Xi66DL0xF9w">THD and TDD calculation lesson</a>. Videos are linked, not embedded, because playback could not be independently tested.</p>

<h2 class="wp-block-heading">Worked example: sizing and measuring</h2>

<p class="wp-block-paragraph">Consider a hypothetical 480 V line-to-line, 60 Hz, 40 A three-phase drive input. For a 3% reactor, the nominal per-phase reactance is X = 0.03 × (480/√3)/40 ≈ 0.208 Ω. With X = 2πfL, inductance is approximately 0.551 mH per phase. The 3% rating describes the impedance drop at rated current, not a guaranteed 3% reduction in measured terminal voltage or distortion. Actual voltage depends on waveform, phase angle and load.</p>

<p class="wp-block-paragraph">For a hypothetical measured spectrum with fundamental current 40 A and fifth, seventh and eleventh harmonic currents of 12 A, 8 A and 4 A, current THD = √(12² + 8² + 4²)/40 × 100 ≈ 37.4%. If corresponding harmonic currents become 6 A, 4 A and 2 A while the fundamental remains 40 A, THD is approximately 18.7%. The numbers illustrate calculation, not measured reactor performance. Total demand distortion uses a demand-current reference instead of the instantaneous fundamental; point-of-common-coupling requirements cannot be inferred from drive-terminal THD alone.</p>

<h2 class="wp-block-heading">Engineering selection and safe verification</h2>

<p class="wp-block-paragraph">Check the drive&#8217;s installed choke, rated input current, voltage, frequency, allowable voltage drop, thermal rating, enclosure and manufacturer-approved combinations. Consider source impedance, loading and harmonic limits at the relevant measurement boundary. A larger reactor can reduce distortion but may compromise voltage headroom. Review the manufacturer&#8217;s data before selecting either component.</p>

<p class="wp-block-paragraph">Use historical power-quality records or supplied laboratory data to compare harmonic spectra at equivalent loads. Live electrical measurements and modifications require qualified personnel, approved procedures and site-specific electrical safety controls. Isolate equipment, account for stored DC-bus energy and follow the manufacturer&#8217;s discharge and verification requirements. Do not open an energized drive for the exercise.</p>

<h2 class="wp-block-heading">Practice and knowledge check</h2>

<ul class="wp-block-list"><li>Calculate the fifth harmonic frequency on a 50 Hz supply.</li><li>Explain why a DC choke cannot offer identical input-bridge protection.</li><li>Calculate THD for a 20 A fundamental and harmonic currents of 6 A and 2 A.</li><li>Explain why an input reactor does not replace a motor-output dV/dt filter.</li></ul>

<p class="wp-block-paragraph"><strong>Answers:</strong> 1. <strong>250 Hz.</strong> Multiply the 50 Hz fundamental by the harmonic order, five. 2. <strong>The choke sits after the rectifier.</strong> It smooths the current in the DC link, but it is not in the incoming AC phases where a line reactor limits disturbances before the bridge. 3. <strong>About 31.6%.</strong> Combine harmonic currents by root-sum-square: √(6² + 2²) ≈ 6.32 A. Divide by the 20 A fundamental and multiply by 100. 4. <strong>The filters address different waveforms.</strong> An input reactor acts on supply current; a motor-side dV/dt filter limits how fast inverter output voltage changes and reduces cable-related reflected-wave stress.</p>

<h2 class="wp-block-heading">Primary references</h2>

<ul class="wp-block-list"><li><a href="https://literature.rockwellautomation.com/idc/groups/literature/documents/wp/drives-wp016_-en-p.pdf">Rockwell Automation: Line Reactors and AC Drives</a></li><li><a href="https://productinfo.se.com/vsd_data_bulletins/viewer/5ae0db5146e0fb00019a64fe/5ae0db6846e0fb00019a6642/r/ACLineReactorOrDCChokeUsedWithDrive-0F0526A7">Schneider Electric: AC line reactor or DC choke used with drives</a></li><li><a href="https://mtecorp.com/products/link-chokes/">MTE DC-link choke application information</a></li></ul>

<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech research support QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
