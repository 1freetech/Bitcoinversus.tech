---
title: "OSSTC.018: Optical Emission Spectroscopy for Plasma Etch Endpoint Detection"
date: 2026-11-21
published: "2026-11-21T09:58:32"
modified: "2026-12-10T12:14:25"
wordpress_post_id: 34291
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/osstc-018-optical-emission-spectroscopy-plasma-etch-endpoint/"
featured_media_id: 34290
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSSTC.018</strong> teaches how a semiconductor fabrication tool can recognize when a plasma etch has reached an intended material boundary. <strong>Optical emission spectroscopy (OES)</strong> collects light emitted by excited atoms, molecules and ions in a plasma. Changes in selected spectral signals can indicate an etch endpoint or a change in chamber conditions. A spectrometer observes plasma chemistry indirectly; it does not measure wafer thickness by looking through solid silicon.</p>



<p class="wp-block-paragraph">The chapter follows <a href="https://bitcoinversus.tech/2026/11/15/osstc-017-residual-gas-analyzer-mass-peaks-outgassing-air-leaks/">OSSTC.017 on residual-gas analyzers</a>. Both instruments support process diagnosis, but an RGA analyzes mass-to-charge signals in sampled gas while OES analyzes emitted light. <a href="https://www.horiba.com/int/semiconductor/process/deposition/optical-sensors/">HORIBA&#8217;s OES overview</a> describes endpoint monitoring and chamber-to-chamber spectral comparisons.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/RoQgnC0Oz2k?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Sam Zeloof, “Etching Silicon with Plasma — Reactive Ion Etching (RIE)” (2021). The video demonstrates a plasma etch setup and covers endpoint detection beginning at 5:40; an accessible, practical introduction to the lesson’s monitoring concepts.</em></figcaption></figure>



<h2 class="wp-block-heading">How plasma light becomes a process signal</h2>



<p class="wp-block-paragraph">A chamber viewport and optical fiber guide plasma light to a spectrometer. The instrument separates wavelengths and reports relative intensity over time. Each emission feature depends on the emitting species and its excitation conditions. A falling by-product line might indicate depletion of the film being removed; a rising reactant line can indicate less consumption. Neither direction is universal. The <a href="https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors">Oxford Instruments endpoint reference</a> describes both the mechanism and practical sensitivity limits.</p>



<p class="wp-block-paragraph">Endpoint detection works best after process engineers validate a relevant wavelength, a baseline and a decision rule against known wafer results. A larger exposed etch area often produces stronger by-product signals; tiny patterned regions can yield weak or ambiguous changes. Review <a href="https://bitcoinversus.tech/2026/10/15/osstc-010-plasma-etch-equipment-basics-rie-icp-selectivity-endpoint-chamber-condition-troubleshooting/">OSSTC.010 on plasma etch fundamentals</a> for the role of ions, chemistry and selectivity.</p>



<h2 class="wp-block-heading">An illustrative endpoint trace</h2>



<p class="wp-block-paragraph">Imagine a <em>fictional classroom trace</em> where a chosen emission line averages 5,000 detector counts before a transition and 3,200 counts afterward. Its relative change is <strong>(5,000 − 3,200) ÷ 5,000 × 100 = 36%</strong>. The arithmetic describes a measured change, not a qualified endpoint setting. A real detector could change for other reasons, including plasma power drift, gas-composition changes, window coating or a sensor problem.</p>



<p class="wp-block-paragraph">One robust method evaluates signal trends over several samples and, where supported, compares multiple wavelengths or their ratios. False positives and false negatives must be checked against approved metrology. The <a href="https://www.epfl.ch/research/facilities/cmi/process/etching/end-pointing-capabilities/">EPFL microfabrication center</a> distinguishes OES from laser reflectometry and interferometry, which track signals related more directly to optical changes at the wafer.</p>



<h2 class="wp-block-heading">The machine behind the measurement</h2>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6k6QUyDKQQc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>DTU Nanolab, “Dry Etch tool training lecture 0: Introduction to dry etch equipment” (June 2024). An institutional demonstration of a plasma etcher and its major subsystems; complementary equipment context for optical monitoring.</em></figcaption></figure>



<p class="wp-block-paragraph">OES performance depends on stable process conditions. Chamber wall films, viewport deposits, altered gas flows and changes in RF coupling can affect the spectrum without a matching change in film thickness. Compare the wavelength trace with RF power, pressure, gas-flow and run-history records. <a href="https://bitcoinversus.tech/2026/10/31/osstc-015-chamber-pressure-control-vacuum-gauges-throttle-valves-pumpdown/">OSSTC.015</a> covers pressure control; <a href="https://bitcoinversus.tech/2026/10/29/osstc-014-mass-flow-controller-setpoint-tracking-zero-drift-response-time/">OSSTC.014</a> covers gas-flow tracking.</p>



<h2 class="wp-block-heading">Read-only troubleshooting exercise</h2>



<p class="wp-block-paragraph">Inspect an authorized historical trend with an established process baseline. Record the recipe revision, chosen wavelength or ratio, signal sampling interval, endpoint timestamp and any associated alarms. Compare several successful runs with the suspect run, noting whether the change appeared at a plausible time. Check maintenance records and metrology, meaning independent measurement of the processed wafer, before concluding that the film cleared. <strong>Checkpoint:</strong> Several optical lines fade together immediately after a viewport change, but the other process readings remain stable. Is that sufficient evidence of an endpoint? <strong>Answer:</strong> No. The viewport is the window between the plasma and the optical instrument. Changed light transmission can weaken multiple lines without a change at the wafer. Compare the trace with approved baseline and wafer measurements before deciding whether the endpoint was real. <a href="https://bitcoinversus.tech/2026/10/27/osstc-013-particle-contamination-process-chambers/">OSSTC.013</a> explains how chamber condition can affect process results.</p>



<p class="wp-block-paragraph">Do not open plasma chambers, defeat interlocks, clean viewports, change gas recipes or override endpoint thresholds as part of a read-only exercise. Vacuum, RF energy, hazardous gases and stored energy require trained personnel and controlled procedures. <strong>Learning conclusion:</strong> OES provides valuable real-time evidence about plasma behavior, but a trustworthy endpoint requires a validated signal, stable operating conditions and confirmation from the broader process record.</p>
