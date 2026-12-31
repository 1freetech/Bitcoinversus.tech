---
title: "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR"
date: 2026-11-23
published: "2026-11-23T20:24:58"
modified: "2026-12-09T23:11:30"
wordpress_post_id: 35168
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
featured_media_id: 34902
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">A fiber-optic connector can hide a defect only a fraction of a millimeter from another reflection. Optical frequency-domain reflectometry (OFDR) turns a swept laser into a precision instrument for locating such closely spaced events. Engineers use the technique to characterize short fiber assemblies, photonic components and distributed sensors.</p>

<p class="wp-block-paragraph"><strong>Track:</strong> Fiber Optic Engineering | <strong>Level:</strong> Intermediate–advanced | <strong>Estimated study:</strong> 35 minutes. Prerequisites: optical power, interference, frequency and basic Fourier transforms.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/xbrwHX9kbzc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<h2 class="wp-block-heading">Key learning objectives</h2>

<p class="wp-block-paragraph">1. Explain how a swept laser and interferometer encode distance. 2. Calculate theoretical spatial resolution. 3. Distinguish resolution, sampling interval and sensing gauge length. 4. Select an appropriate instrument and diagnose measurement artifacts safely.</p>

<h2 class="wp-block-heading">1. From optical frequency to distance</h2>

<p class="wp-block-paragraph">An OFDR system splits coherent light, meaning the light waves keep a predictable phase relationship, between a reference path and a measurement path. Reflections and Rayleigh backscatter (weak light scattered back by microscopic variations in the glass) return from the fiber and interfere with reference light. As the source sweeps optical frequency, each reflector produces a fringe pattern whose oscillation rate depends on optical delay. A Fourier transform separates those fringe components into delay bins. After reference-path calibration, distance is z = cτ/(2n<sub>g</sub>), where τ is round-trip delay and n<sub>g</sub> is the group index. The factor of two accounts for outward and return propagation.</p>

<h2 class="wp-block-heading">2. Calculate ideal spatial resolution</h2>

<p class="wp-block-paragraph">For an ideal frequency sweep of bandwidth B, the nominal distance resolution is Δz ≈ c/(2n<sub>g</sub>B). Use c = 299,792,458 m/s and n<sub>g</sub> = 1.468 for the following illustrative calculation.</p>

<p class="wp-block-paragraph">At B = 100 GHz, Δz ≈ 1.02 mm. At B = 1 THz, Δz ≈ 0.102 mm. A tenfold wider sweep yields a tenfold smaller ideal resolution. Actual separation of nearby events also depends on windowing, signal-to-noise ratio, calibration and the instrument response. See the <a href="https://link.springer.com/article/10.1186/s41476-021-00165-8">experimental OFDR study</a> and <a href="https://doi.org/10.3390/s18041072">technical review</a>.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ew3iKO_EN3E?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<h2 class="wp-block-heading">3. Resolution is not gauge length</h2>

<p class="wp-block-paragraph">Sampling interval is the distance between reported points. Resolution describes the ability to distinguish adjacent events. Zero-padding a Fourier transform can produce more closely spaced samples without adding independent resolving power. Distributed strain sensing introduces a third quantity, gauge length: the fiber segment used to estimate a local spectral shift. Longer gauge lengths can improve correlation robustness but average sharp gradients. Temperature and strain may both shift Rayleigh spectral fingerprints, so independent compensation or calibration is necessary when both vary.</p>

<h2 class="wp-block-heading">4. Instrument selection and safe diagnostics</h2>

<p class="wp-block-paragraph">A conventional optical time-domain reflectometer (OTDR) launches pulses and measures return time; OFDR uses coherent frequency sweeps. Choose OFDR when closely spaced faults in short assemblies demand fine spatial detail, and an OTDR when long outside-plant spans, field range and established acceptance procedures dominate. Commercial OFDR capabilities vary; consult the <a href="https://www.lunainc.com/product/obr-4600">Luna OBR 4600 specifications</a> rather than assuming theoretical resolution equals guaranteed performance.</p>

<p class="wp-block-paragraph">On an isolated, authorized training fiber, record a baseline with the correct group index. Inspect and clean connectors using approved procedures, then repeat the scan. Peaks that move or broaden with sweep settings may indicate calibration or coherence problems. A stable localized reflection may indicate an interface, while a drop in backscatter may indicate loss. Confirm suspected events with a repeat measurement and an independent loss test when required. Never view an energized fiber, disconnect production links without authorization or exceed cable bend-radius limits.</p>

<h2 class="wp-block-heading">Practice exercise and answer key</h2>

<p class="wp-block-paragraph"><strong>Q1:</strong> Why does the distance equation divide delay by two? <strong>A:</strong> The measured delay covers the trip to the reflector and back. Divide the total distance traveled by two to report the one-way distance from the instrument.</p>

<p class="wp-block-paragraph"><strong>Q2:</strong> Estimate resolution for a 500 GHz sweep at group index 1.468. <strong>A:</strong> Approximately 0.204 mm. Substitute 500 × 10⁹ Hz and group index 1.468 in c/(2n<sub>g</sub>B). The result is 0.000204 m, and it is the ideal resolution, not a guarantee.</p>

<p class="wp-block-paragraph"><strong>Q3:</strong> Does a 10 μm sampling interval establish 10 μm sensing gauge length? <strong>A:</strong> No. The sampling interval spaces plotted points; resolution describes the separation needed to tell two features apart. Gauge length determines the fiber length averaged in a local sensing estimate.</p>

<p class="wp-block-paragraph"><strong>Q4:</strong> Which tool suits two nearby events in a short photonic assembly? <strong>A:</strong> OFDR, provided the instrument can cover the assembly and resolve the expected separation. The swept-frequency technique is appropriate for fine spatial detail at short distances. Isolate the test fiber and repeat measurements before declaring a defect.</p>

<h2 class="wp-block-heading">Continue studying</h2>

<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2026/11/22/osfoec-017-distributed-acoustic-sensing-rayleigh-fiber-vibration/">OSFOEC.017: Distributed acoustic sensing</a> · <a href="https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/">Bidirectional OTDR</a> · <a href="https://bitcoinversus.tech/2026/10/27/osfoec-012-optical-reflectance-return-loss-engineering/">Optical reflectance and return loss</a> · <a href="https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/">OTDR field testing</a>.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>