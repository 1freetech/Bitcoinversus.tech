---
title: "OSDCTC.020: Measuring Rack Heat Removal With Flow and ΔT"
date: 2026-11-21
published: "2026-11-21T09:48:21"
modified: "2026-12-10T17:11:23"
wordpress_post_id: 34265
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/osdctc-020-measuring-liquid-cooling-rack-heat-flow-delta-t/"
featured_media_id: 34263
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Elementary overview</h2>



<p class="wp-block-paragraph"><strong>OSDCTC.020</strong> teaches a fundamental data-center cooling calculation: estimating how much heat a liquid loop removes from a rack using measured coolant flow and temperature rise. The goal is not to declare a cooling system healthy from one number. Instead, technicians learn what a measurement represents, where sensors must sit, and why apparent cooling capacity can differ from the rack&#8217;s electrical power. The lesson follows <a href="https://bitcoinversus.tech/2026/11/16/osdctc-019-coolant-sampling-filter-health-conductivity-contamination-pressure-drop/">OSDCTC.019 on coolant and filter health</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/64GFD_YTw4g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>HFM PHE, “Data Center Cooling EP.2 | The Hidden Trade-Off Between ΔT, Flow Rate &amp; Pressure Drop” (June 2026). Manufacturer explanation of operating-point trade-offs in heat exchangers and CDUs.</em></figcaption></figure>



<h2 class="wp-block-heading">The heat-transfer equation</h2>



<p class="wp-block-paragraph">For steady, single-phase liquid cooling, the relevant relationship is <strong>heat transfer = mass-flow rate × specific heat capacity × temperature rise</strong>. Use the coolant&#8217;s measured density and specific heat, not automatically the values for pure water. When flow is reported in liters per minute and heat in kilowatts, a practical form is <strong>Q (kW) = flow (L/min) × density (kg/L) × specific heat (kJ/kg·K) × ΔT (K) ÷ 60</strong>.</p>



<p class="wp-block-paragraph">Here <strong>ΔT</strong> means return temperature minus supply temperature measured across the same rack-side boundary. A difference of 10°C is also a temperature interval of 10 K. The <a href="https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch20/a23_ch20_si.aspx">ASHRAE data-center handbook</a> describes facility and equipment liquid cooling, including temperature classes, flow networks and pressure-drop requirements. The calculation represents heat entering the measured coolant stream, not necessarily all heat produced by the IT rack.</p>



<h2 class="wp-block-heading">Worked example: a rack moving roughly 84 kW</h2>



<p class="wp-block-paragraph">Suppose an <em>illustrative</em> technology-cooling loop reports <strong>120 L/min</strong> flow, a <strong>25°C</strong> supply and a <strong>35°C</strong> return. Approximate water properties as density 1.00 kg/L and specific heat 4.18 kJ/kg·K. The estimated heat is <strong>120 × 1.00 × 4.18 × 10 ÷ 60 = 83.6 kW</strong>. The example assumes steady operation and representative, calibrated sensors.</p>



<p class="wp-block-paragraph">If the same heat load passed through only 80 L/min, the simple model would require an approximately <strong>15°C temperature rise</strong>. Higher ΔT does not automatically mean a fault; reduced flow can raise temperatures even when the total transferred heat remains similar. The safe limits depend on cold plates, coolant properties, flow distribution and server requirements. <a href="https://bitcoinversus.tech/2026/10/31/osdctc-016-liquid-cooling-monitoring-cdu-telemetry-leak-detection/">OSDCTC.016</a> covers what operators should capture from CDU telemetry.</p>



<h2 class="wp-block-heading">Two loops and two different temperature differences</h2>



<p class="wp-block-paragraph">Many liquid-cooled data centers have a facility-water system and a separate technology-cooling system connected through a coolant distribution unit (CDU). <strong>Rack ΔT</strong> measures coolant warming from IT heat. <strong>CDU approach temperature</strong>, by contrast, compares the facility-side entering temperature with the technology-side coolant supply temperature. Those readings serve different purposes. A manufacturer&#8217;s heat-removal rating applies under stated flow, fluid and temperature conditions; it is not a constant promise at every operating point.</p>



<p class="wp-block-paragraph">For example, <a href="https://www.delta-americas.com/en-US/products/data-center-cooling/liquid-to-liquid-coolant-distribution-unit-1200kw">Delta&#8217;s liquid-to-liquid CDU specification</a> pairs rated kilowatts with approach temperature and loop flows. <a href="https://www.vertiv.com/en-us/products-catalog/thermal-management/high-density-solutions/vertiv-coolphase-cdu/">Vertiv&#8217;s CoolPhase CDU documentation</a> shows that some architectures transfer heat into a refrigerant loop instead of a conventional facility-water loop.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/7pEZgFUdXmU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Vertiv, “Hybrid Liquid Cooling Technology for Rapid AI Deployment | Vertiv CoolPhase CDU” (September 2024). Official manufacturer overview of a liquid-to-refrigerant architecture; not a field commissioning procedure.</em></figcaption></figure>



<h2 class="wp-block-heading">Why real measurements depart from ideal arithmetic</h2>



<p class="wp-block-paragraph">Glycol mixtures change density and specific heat. Sensors with mismatched calibration, different sample times or placement near a mixing bypass can distort results. Flow measured at the CDU outlet may include branches outside the rack being assessed. Pump speed, valve position, clogged filters and air entrainment may affect distribution. Check <a href="https://bitcoinversus.tech/2026/11/15/osdctc-018-quick-disconnect-inspection-liquid-cooled-racks/">OSDCTC.018 on quick disconnects</a> and <a href="https://bitcoinversus.tech/2026/11/07/osdctc-017-condensation-dew-point-monitoring-liquid-cooled-racks/">OSDCTC.017 on dew-point risks</a> before recommending physical intervention.</p>



<h2 class="wp-block-heading">Read-only field exercise</h2>



<p class="wp-block-paragraph">Record the rack identifier, coolant type, sensor locations, operating load, flow, supply and return temperatures, and timestamp. Confirm all three readings describe the same fluid circuit and sampling period. Calculate the heat estimate, compare it with a documented baseline, and inspect alerts or trend changes. Review <a href="https://bitcoinversus.tech/2026/10/05/osdcec-003-data-center-cooling-engineering-airflow-deltat-containment-psychrometrics-economization-liquid-cooling/">OSDCEC.003 on cooling engineering</a> for the larger airflow and facility context. <strong>Worked answer:</strong> If the same water loop remains at 120 L/min but its supply-to-return difference falls from 10°C to 5°C, estimated heat removal falls from 83.6 kW to 41.8 kW. A temperature difference measures the change between two readings, not either absolute temperature. At fixed mass flow and <strong>specific heat</strong>, the energy needed to heat one kilogram of coolant by one degree, halving that difference halves the heat-rate estimate. A reading from a different circuit would not support the comparison.</p>



<p class="wp-block-paragraph">Never defeat leak detection, disconnect a live hose, change pump setpoints or bypass safety controls merely to improve a calculated value. <strong>Lesson conclusion:</strong> flow and ΔT can quantify heat transferred to a liquid stream, but a responsible diagnosis combines the arithmetic with actual system boundaries, manufacturer limits and safe operational evidence.</p>
