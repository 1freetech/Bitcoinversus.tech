---
title: "OSDCTC.021: Why Liquid-Cooled Racks Need Balanced Coolant Flow"
date: 2026-11-21
published: "2026-11-21T22:01:41"
modified: "2026-12-10T12:13:48"
wordpress_post_id: 34494
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/osdctc-021-coolant-flow-balancing-rack-branch-pressure-drop/"
featured_media_id: 30582
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSDCTC.021</strong> begins with a puzzle: a coolant distribution unit (CDU) reports adequate total flow, yet one liquid-cooled server runs hotter than its neighbors. The pump may be healthy while the rack has a distribution problem. Total liters per minute describe the combined circuit, not every cold plate. After <a href="https://bitcoinversus.tech/2026/11/21/osdctc-020-measuring-liquid-cooling-rack-heat-flow-delta-t/">OSDCTC.020 on measuring heat removal</a>, the next skill is understanding where coolant travels.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/3eLl6kykZ8A?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Open Compute Project CDU Sub-Project meeting, September 8, 2026; published September 9. Covers flushing flow, header losses, and rack distribution. Public video listing located; playback remains unverified.</em></figcaption></figure>



<h2 class="wp-block-heading">Why sufficient CDU flow can hide a starving branch</h2>



<p class="wp-block-paragraph">Parallel server connections share supply and return manifolds. Each branch has resistance from tubing, cold plates, bends, quick-disconnect fittings, and balancing devices. A more restrictive branch generally receives less flow under the same available pressure difference. Flow meters, temperature sensors, and control valves help identify uneven distribution, but readings require known sensor locations. The <a href="https://www.opencompute.org/projects/cooling-environments/">Open Compute Project Cooling Environments program</a> treats cold plates, manifolds, connectors, and CDUs as a connected cooling system.</p>



<p class="wp-block-paragraph">Pressure and pressure drop are not interchangeable. The difference between branch inlet and outlet pressure drives circulation; restrictions consume available pressure. A high CDU discharge reading alone cannot prove adequate flow through the least-favored node. Pump curves, bypass paths, and valve positions matter. <a href="https://bitcoinversus.tech/2026/10/31/osdctc-016-liquid-cooling-monitoring-cdu-telemetry-leak-detection/">OSDCTC.016</a> explains which CDU telemetry fields operators should record.</p>



<h2 class="wp-block-heading">Worked example: two unequal flow paths</h2>



<p class="wp-block-paragraph">For simplified turbulent flow, approximate branch pressure loss as <strong>ΔP = K × q²</strong>, where <em>K</em> represents a branch&#8217;s resistance and <em>q</em> is volumetric flow. Suppose two parallel branches share equal ΔP but one has four times the resistance coefficient. Under the same fluid assumptions, the more restrictive branch carries <strong>half the flow</strong>. If total flow is 120 L/min, the model divides into 80 and 40 L/min, not 60 and 60. Real networks require vendor pressure-flow curves; laminar flow and automatic controls can behave differently.</p>



<h2 class="wp-block-heading">Balanced does not always mean equal</h2>



<p class="wp-block-paragraph">Servers with different heat loads or cold plates may need different flow targets. Balancing means achieving each approved operating range, not enforcing identical L/min. Compare flow, supply temperature, return temperature, differential pressure, and IT load over matching intervals. The <a href="https://handbook.ashrae.org/Handbooks/A23/SI/A23_Ch20/a23_ch20_si.aspx">ASHRAE data-center handbook</a> addresses liquid-loop pressure drop and heat-transfer requirements. A warm return line alone does not prove restricted flow.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/-GFnIVCWRfk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Open Compute Project CDU Sub-Project meeting, July 28, 2026; published July 29. Discusses heat exchangers, pumps, and pressure/flow sensors. Public video listing located; playback remains unverified.</em></figcaption></figure>



<h2 class="wp-block-heading">Read-only troubleshooting sequence</h2>



<p class="wp-block-paragraph">Record rack ID, affected tray, alert, and maintenance history. Capture CDU total flow, coolant supply and return temperatures, pump state, differential pressure, and available branch telemetry, with sensor locations and timestamps. Compare readings with commissioning baselines and manufacturer flow requirements. Falling branch flow combined with rising device temperature is stronger evidence than a single warm reading.</p>



<p class="wp-block-paragraph">Review trends for filter pressure drop, pump-control changes, and approved maintenance events. <a href="https://bitcoinversus.tech/2026/11/16/osdctc-019-coolant-sampling-filter-health-conductivity-contamination-pressure-drop/">OSDCTC.019</a> covers filters; <a href="https://bitcoinversus.tech/2026/11/15/osdctc-018-quick-disconnect-inspection-liquid-cooled-racks/">OSDCTC.018</a> covers connectors. Consult <a href="https://bitcoinversus.tech/2026/11/07/osdctc-017-condensation-dew-point-monitoring-liquid-cooled-racks/">OSDCTC.017</a> when temperature changes may increase condensation risk. Never compare measurements from different fluid-circuit boundaries without qualification.</p>



<h2 class="wp-block-heading">Limits and safe practices</h2>



<p class="wp-block-paragraph">A blockage, trapped air, malfunctioning valve, or incorrect configuration can produce similar symptoms. Never throttle an operating branch, loosen a pressurized connector, bypass a leak sensor, or change pump settings merely to test a theory. Qualified personnel must follow approved isolation, pressure-control, and commissioning procedures before physical work. A calculated flow ratio cannot replace actual measurements.</p>



<h2 class="wp-block-heading">Knowledge check</h2>



<p class="wp-block-paragraph"><strong>Question:</strong> Two branches have resistance coefficients in a 1:4 ratio and the same pressure difference under the square-law model. What is their flow ratio? <strong>Answer:</strong> 2:1, with the lower-resistance branch carrying twice as much coolant. In the square-law approximation, the pressure drop is the pressure lost across a branch, and it equals the branch’s resistance coefficient multiplied by flow squared. At equal pressure drop, flow therefore varies with the inverse square root of resistance. The branch with four times the coefficient gets half the flow, not one quarter. <strong>Takeaway:</strong> Verify the required flow at each cold plate, not only the pump&#8217;s reported total.</p>



<p class="wp-block-paragraph"><em><strong>Editor&#8217;s note:</strong> Example values are classroom assumptions, not measured rack performance or commissioning setpoints. Videos are original-source OCP recordings. The featured image is a stylized editorial illustration, not a facility photograph.</em></p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech optional contribution QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Optional Bitcoin contributions support independent research. Verify the recipient and amount before sending; transfers are generally irreversible.</em></figcaption></figure>
