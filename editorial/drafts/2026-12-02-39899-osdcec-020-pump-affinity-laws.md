# OSDCEC.020: Variable-Speed Pump Engineering — Affinity Laws, Differential Pressure and Cooling Resilience

Status: BLOCKED / draft #39899. reverse cursor confirmed in both live curriculum registries. Targeted WordPress multi-status and GitHub indexed search across three repos found no matching curriculum ID before creation. Reviewed root authoring standards, canonical v12.1 (v13.0 path not found), LieTracker README and relevant ledger prevention entries, registered WordPress blocks, 100 chart definitions (40 original + 40 extension + 20 additional). ASHRAE centrifugal pumps (https://handbook.ashrae.org/Handbooks/S20/SI/S20_Ch44/S20_ch44_si.aspx) and supervisory control (https://handbook.ashrae.org/handbooks/A23/SI/A23_Ch43/a23_ch43_si.aspx); indexed original video The Engineering Mindset U8iWNaDuUek. Recomputed 7.2 kW hydraulic power, 10.285714 kW electric input, 5.266286 kW ideal 80% input, 836 and 668.8 kW thermal transport, 49% head and 34.3% power at 70% speed, 6.25 kW exercise. Four published internal destinations 36247, 22813, 34265, 21867. Oil painting style requested. Line plot of calculated speed/flow/head/power ratios, not measured savings. Six assessments with answers, safety and objectives. Cover attachment #39908 reports 1200×630; chart #39904 attached. Rendered draft view confirms one video iframe and chart attachment, synced footer and QR; raw source contains ref 33935. Actual playback, spoken language, independent cover/chart pixels, responsive rendering, QR scan, physical target/site tests, exhaustive social discovery and exhaustive incident review not verified. Watermark download failed DNS and original watermark not applied. Chart rendered with QuickChart, not native SmartChart engine; original chart branding not applied. No publication or rotation advance; explicit per-draft exception required by policy.

## Exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Open-Source Data Center Engineer • Intermediate • Estimated study time: 45 minutes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A cooling loop must deliver sufficient fluid to every heat-removal device while avoiding unnecessary pumping work. Following <a href="https://bitcoinversus.tech/2026/11/28/osdcec-019-heat-exchanger-approach-lmtd-thermal-capacity/">heat exchanger engineering</a>, the next design problem is moving coolant efficiently without compromising thermal resilience.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Prerequisites and objectives</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Review pressure, flow, power, heat transfer and <a href="https://bitcoinversus.tech/2026/10/09/osdcec-008-data-center-water-systems-cooling-loops-towers-water-quality-blowdown-wue/">data center water systems</a>. Learners will interpret pump and system curves, apply affinity laws within their assumptions, calculate hydraulic power, explain differential-pressure reset and verify minimum flow and redundancy.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Pump curves and system resistance</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A centrifugal pump converts shaft work into fluid energy. Head H is energy per unit weight, expressed in metres of fluid. For an incompressible liquid, the corresponding pressure rise is approximately Δp = ρgH when elevation and velocity differences at the measurement points are negligible. The pump operating point is the intersection of its head-flow characteristic and the system resistance curve. In a closed loop, elevation head cancels around the circuit, although fill pressure and suction conditions remain important. For predominantly turbulent fixed-geometry friction, the variable pressure drop is approximately proportional to flow squared. Valve changes and minimum pressure requirements alter the actual system curve. Consult <a href="https://handbook.ashrae.org/Handbooks/S20/SI/S20_Ch44/S20_ch44_si.aspx">ASHRAE's centrifugal pump chapter</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=U8iWNaDuUek","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=U8iWNaDuUek
</div><figcaption>The Engineering Mindset: Pump Chart Basics Explained — pump curves, head, flow and operating speed. <a href="https://www.youtube.com/watch?v=U8iWNaDuUek">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Affinity laws and their limits</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>For the same centrifugal pump, impeller diameter and approximately similar operating points, the speed ratio s = n₂/n₁ gives Q₂/Q₁ ≈ s, H₂/H₁ ≈ s² and shaft-power ratio P₂/P₁ ≈ s³, assuming approximately constant efficiency. At 80% speed, ideal flow is 80%, head 64% and shaft power 51.2% of their baseline values. At 60%, the respective values are 60%, 36% and 21.6%. These are calculated similarity relationships, not measured site savings. Motor and drive efficiency, minimum differential pressure, fluid properties and equipment limits can change the actual result. Never use the cubic law as a substitute for the selected pump manufacturer's performance map.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":39904,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/osdcec-020-calculated-line-chart.png" alt="Calculated flow, head and power versus pump speed." class="wp-image-39904" /><figcaption class="wp-element-caption">Calculated similarity ratios Q ∝ n, H ∝ n², P ∝ n³ under stated assumptions. Not measured savings. SmartChart format: line chart.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Hydraulic power and heat transport</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Hydraulic power is QΔp, with Q in m³/s and pressure in pascals. A water loop at 0.040 m³/s and 180 kPa requires 7.2 kW of hydraulic power. Assuming combined wire-to-water efficiency of 0.70, electrical input is about 10.29 kW. At the ideal 80% speed point and unchanged efficiency, calculated input is 5.27 kW. With a 5 K water temperature rise, approximate heat removal is ρQcpΔT = 1,000 × 0.040 × 4,180 × 5 = 836 kW; at 80% flow and the same temperature rise, 668.8 kW. Real temperature rise changes with heat load and flow. See <a href="https://bitcoinversus.tech/2026/11/21/osdctc-020-measuring-liquid-cooling-rack-heat-flow-delta-t/">rack heat-flow measurement</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Differential-pressure control and redundancy</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A VFD changes motor speed in response to a control signal. A differential-pressure controller measures supply-to-return pressure across a selected critical portion of the distribution loop. As terminal valves open, the controller may increase speed; as valves close, it may reduce speed. A supervisory reset can reduce the setpoint when terminal valves have sufficient authority and raise it when demand is unmet. Respect the chiller, CDU and pump minimum flow limits, pressure ratings, sensor reliability and pump stable operating range. Pump staging must consider measured demand, available head, redundancy, reverse-flow prevention and the consequences of a failed pump or drive. ASHRAE's <a href="https://handbook.ashrae.org/handbooks/A23/SI/A23_Ch43/a23_ch43_si.aspx">supervisory control chapter</a> explains the interaction of pumping and cooling-plant energy. A variable-speed arrangement is not automatically N+1: verify remaining capacity at the actual worst credible failure.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Commissioning and safety</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Use approved design documents, manufacturer curves and the facility change-control process. Confirm sensor calibration, flow-meter orientation, minimum-flow protection, alarm behavior and valve positions. Trend flow, differential pressure, speed, motor input power and temperatures at authorized test points. Compare results with the design envelope and investigate unstable control, low suction pressure, cavitation indications or excessive differential pressure. Never override interlocks, open a pressurized loop or access energized VFD terminals to conduct a lesson. Qualified personnel must follow site isolation and lockout procedures, including pressure release and stored electrical energy. Review <a href="https://bitcoinversus.tech/2026/10/08/osdcec-006-data-center-commissioning-l1-l5-functional-testing-ist-turnover/">integrated commissioning and turnover</a> before failure-mode tests.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Exercises and answer key</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A. Identify the pump operating point. B. Calculate ideal head at 70% speed. C. Calculate ideal shaft-power ratio at 70% speed. D. Find input power at 0.025 m³/s, 200 kPa and 0.80 overall efficiency. E. Explain why real savings may differ from cubic-law estimates. F. Explain how to verify N+1 pumping capacity.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Answers: A. Intersection of pump and system curves. B. 49% of baseline head. C. 34.3% of baseline shaft power. D. 6.25 kW. E. Changing efficiency, system geometry, pressure setpoint and minimum flow affect the operating point. F. Compare the capacity of remaining pumps and piping under the credible failure with design cooling requirements; execute only approved, supervised commissioning tests. All numerical examples are illustrative calculations.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
