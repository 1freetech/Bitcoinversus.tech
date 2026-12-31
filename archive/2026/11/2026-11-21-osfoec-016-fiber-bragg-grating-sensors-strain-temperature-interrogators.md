---
title: "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature"
date: 2026-11-21
published: "2026-11-21T10:26:31"
modified: "2026-12-10T12:14:08"
wordpress_post_id: 34325
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
featured_media_id: 34324
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Elementary overview</h2>



<p class="wp-block-paragraph"><strong>OSFOEC.016</strong> explains how a short patterned section of optical fiber can become a sensor for strain and temperature. A <strong>fiber Bragg grating (FBG)</strong> contains periodic changes in the refractive index of the fiber core. Most wavelengths pass through; a narrow band reflects toward an optical interrogator. When the grating stretches or warms, its reflected wavelength shifts. Engineers measure that change to infer a physical condition, provided the sensor is properly calibrated.</p>



<p class="wp-block-paragraph">The previous <a href="https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/">OSFOEC.015 Brillouin lesson</a> examined distributed strain measurements along fiber. FBGs instead represent identifiable sensing regions, although many gratings with separate wavelengths can share one fiber. <a href="https://www.hbm.com/1629/fiber-bragg-grating-technology-explained/">HBM FiberSensing</a> documents their reflection principle, multiplexing and interrogation methods.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/CJGYVw8WpuQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>HBM FiberSensing, “Fiber Bragg Grating (FBG) Technology” (January 2010). Manufacturer demonstration of grating production, reflected wavelengths and structural-monitoring applications.</em></figcaption></figure>



<h2 class="wp-block-heading">The Bragg wavelength and what changes it</h2>



<p class="wp-block-paragraph">The basic reflection condition is <strong>λ<sub>B</sub> = 2n<sub>eff</sub>Λ</strong>, where λ<sub>B</sub> is the Bragg wavelength, n<sub>eff</sub> is effective core refractive index and Λ is grating period. Mechanical strain changes spacing and refractive index; temperature also changes the index and causes expansion. Both effects can move a peak that an interrogator measures. The <a href="https://smartfibres.com/technology">Smart Fibres technical overview</a> discusses the physics and optical readout.</p>



<p class="wp-block-paragraph">Near 1550 nm, literature commonly cites approximately <strong>1.2 picometers per microstrain (pm/µε)</strong> and approximately <strong>10 pm/°C</strong> for conventional silica FBGs. Those values are illustrative, not universal specifications: fiber composition, encapsulation, bonding, temperature range and calibration affect actual sensitivity. A technical <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC9656723/">peer-reviewed review</a> reports comparable representative coefficients.</p>



<h2 class="wp-block-heading">A worked strain and temperature example</h2>



<p class="wp-block-paragraph">Assume a <em>fictional classroom sensor</em> initially reflects at 1550.000 nm and later at 1550.240 nm. The measured change is <strong>0.240 nm = 240 pm</strong>. If temperature truly remained constant and strain sensitivity were 1.2 pm/µε, the estimated strain change would be <strong>240 ÷ 1.2 = 200 µε</strong>. Microstrain means millionths of relative change in length.</p>



<p class="wp-block-paragraph">Now suppose an independent, properly compensated temperature measurement shows a rise of 10°C and the grating&#8217;s thermal coefficient is 10 pm/°C. Temperature would explain an estimated 100 pm; the residual 140 pm corresponds to approximately <strong>117 µε</strong>. Neither answer should be presented as a measured bridge deformation: the coefficients and readings are hypothetical. HBM describes <a href="https://www.hbm.com/index.php?L=0&amp;id=1629">reference gratings and other temperature-compensation approaches</a>.</p>



<h2 class="wp-block-heading">Interrogators, multiplexing and measurement limits</h2>



<p class="wp-block-paragraph">An interrogator illuminates the fiber and tracks reflected spectral peaks. Several FBGs can occupy one fiber when their wavelength ranges remain distinguishable throughout expected motion and temperature changes. The number of usable sensors depends on source bandwidth, peak spacing, reflected power, losses and interrogator specifications. A drifting peak can be confused with a neighboring grating if the system is designed without enough guard range.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/xBL39LMT870?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Universitat Politècnica de València, “Applications in Sensors (III)” (May 2014). University course video explaining Bragg reflections and the response of gratings to strain and temperature.</em></figcaption></figure>



<p class="wp-block-paragraph">A grating glued to a structural member senses strain transferred through the adhesive, not automatically the full strain in the substrate. Installation quality, orientation, thermal gradients and sensor protection matter. For contrast, <a href="https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/">OSFOEC.014</a> covers Raman distributed temperature sensing; <a href="https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/">OSFOEC.013</a> discusses OTDR event interpretation. Neither instrument is a substitute for an FBG interrogator.</p>



<h2 class="wp-block-heading">Read-only engineering exercise</h2>



<p class="wp-block-paragraph">Review an approved historical dataset containing wavelength, time and independent temperature readings. Identify each grating&#8217;s reference wavelength and calibration coefficients. Calculate wavelength shifts, apply the documented temperature model and chart the remaining inferred strain. Flag overlapping peaks, missing reflections and abrupt baseline jumps rather than silently interpolating. <strong>Checkpoint:</strong> A grating shifts by 60 pm, while its independent temperature reading rises by 6°C. With the lesson’s illustrative coefficients, does the result establish mechanical strain? <strong>Answer:</strong> No. At 10 pm/°C, the temperature change accounts for all 60 pm. Temperature compensation subtracts the part of the wavelength shift explained by temperature; the zero residual means no strain was resolved under the stated model, not that the structure is proven strain-free. Use <a href="https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/">OSFOTC.005</a> to review optical-connector handling and measurement discipline.</p>



<p class="wp-block-paragraph">Never stare into fiber ends or connect unidentified active optical ports; infrared sources may be invisible. Field installation on bridges or machinery requires authorized access and approved mechanical and electrical safety procedures. <strong>Learning conclusion:</strong> an FBG translates local strain and temperature into a wavelength shift, but reliable engineering measurements require calibrated sensitivities, peak tracking and compensation for coupled effects.</p>
