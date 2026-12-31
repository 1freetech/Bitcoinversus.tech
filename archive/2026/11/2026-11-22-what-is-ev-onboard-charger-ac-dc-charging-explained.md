---
title: "What Is an EV Onboard Charger? AC vs. DC Charging Explained"
date: 2026-11-22
published: "2026-11-22T18:00:34"
modified: "2026-12-17T06:35:25"
wordpress_post_id: 34920
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/what-is-ev-onboard-charger-ac-dc-charging-explained/"
featured_media_id: 34918
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>An electric vehicle’s onboard charger (OBC)</strong> is the power-electronics assembly that converts incoming <strong>alternating current (AC)</strong> into controlled <strong>direct current (DC)</strong> for the high-voltage traction battery. The OBC operates when an EV charges from a household outlet or an AC charging station. It is not the same component as the wall-mounted charging equipment, and DC fast charging normally bypasses it. The <a href="https://afdc.energy.gov/vehicles/how-do-all-electric-cars-work.html">U.S. Department of Energy’s vehicle-component guide</a> identifies the OBC as a distinct part of a battery-electric vehicle.</p>



<h2 class="wp-block-heading">Definition: onboard charger versus EVSE</h2>



<p class="wp-block-paragraph"><strong>EVSE</strong> means <em>electric vehicle supply equipment</em>. A typical home wall box provides a controlled, protected electrical connection and communicates available current to the car. The OBC sits <strong>inside the vehicle</strong> and performs the AC-to-DC conversion. Calling every wall box a “charger” is convenient everyday language, but it hides where the high-power conversion happens. The accompanying footage provides context for <a href="https://www.youtube.com/watch?v=Wlov77GCEzU">onboard chargers and high-voltage DC/DC converters</a>.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Wlov77GCEzU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>EE Journal’s 2025 Chalk Talk discussion with an Infineon engineer explains onboard chargers and high-voltage DC/DC converters. Technical background, not a new product test.</em></p>



<h2 class="wp-block-heading">How AC charging works</h2>



<p class="wp-block-paragraph">During AC charging, the electricity passes through the charge connector to protection and filtering circuits. A common OBC uses a <strong>power-factor-correction (PFC)</strong> stage to shape input current and build a controlled DC bus. An <strong>isolated DC/DC converter</strong> then regulates the voltage and current needed by the battery. Semiconductors switch power rapidly, while inductors, transformers, capacitors and cooling hardware manage energy conversion, electrical isolation, heat and interference.</p>



<p class="wp-block-paragraph">The battery-management system coordinates permitted charge voltage and current according to battery state, temperature and safety limits. An OBC is therefore more than a passive rectifier. Power-device suppliers describe silicon, silicon-carbide and gallium-nitride designs for improving conversion density and efficiency. Related reporting examines <a href="https://bitcoinversus.tech/2026/11/09/infineon-first-functional-300mm-silicon-carbide-power-wafer-november-2026/">manufacturing larger silicon-carbide power wafers</a>.</p>



<h2 class="wp-block-heading">Why DC fast charging bypasses the OBC</h2>



<p class="wp-block-paragraph">A <strong>DC fast charging station</strong> contains its own high-power AC/DC converters. The station supplies regulated DC through the vehicle’s DC charging path, coordinated with the vehicle and its battery-management system. High-power roadside units do not need the car’s smaller OBC to process their entire output. DC charging is still subject to vehicle voltage, battery temperature, state of charge and station limits. The accompanying footage provides context for <a href="https://www.youtube.com/watch?v=FhAT_SG0o8w">Level 1, Level 2 and DC charging</a>.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/FhAT_SG0o8w?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>State of Charge’s November 2025 explainer compares Level 1, Level 2 and DC charging, including how charging curves alter real-world power.</em></p>



<h2 class="wp-block-heading">Why a 12 kW wall box may charge a car more slowly</h2>



<p class="wp-block-paragraph">Charging power is constrained by the electrical supply, EVSE setting, connector, OBC rating and battery limits. For example, <strong>240 volts × 32 amperes = 7,680 watts</strong>, or <strong>7.68 kW</strong> of theoretical AC input. Adding <strong>30 kWh</strong> of stored battery energy would take at least about <strong>3.9 hours</strong> at that rate, even with impossible zero conversion loss. Real charging takes longer, and a 6.6 kW onboard unit cannot use the full 7.68 kW supply.</p>



<p class="wp-block-paragraph">AC charge-rate limits help explain why installing a higher-rated wall box does not automatically accelerate every EV. Compare those constraints with <a href="https://bitcoinversus.tech/2026/11/22/byd-abu-dhabi-solar-storage-flash-robotic-ev-charging-2026/">automated EV charging systems</a> and <a href="https://bitcoinversus.tech/2026/11/19/bmw-lumissil-gen6-800v-battery-power-line-communication-no-extra-wires-2026/">BMW’s work on 800-volt battery communications</a>, which address different engineering problems.</p>



<h2 class="wp-block-heading">Is the onboard charger also the motor inverter?</h2>



<p class="wp-block-paragraph">No. The <strong>traction inverter</strong> controls electricity flowing between the battery and drive motor, while an auxiliary <strong>high-voltage-to-low-voltage DC/DC converter</strong> supports lower-voltage vehicle circuits. Some vehicles combine multiple functions into one housing, but the electrical jobs remain distinct. See our explainer on <a href="https://bitcoinversus.tech/2026/10/09/what-is-regenerative-braking/">regenerative braking</a> for the reverse energy flow through a drive motor.</p>



<h2 class="wp-block-heading">Can an OBC send energy back to a house?</h2>



<p class="wp-block-paragraph">A <strong>bidirectional onboard charger</strong> may support battery-to-load or grid-facing power conversion, depending on its design. Grid export additionally requires compatible vehicle software, power electronics, external equipment and electrical protections. Many EVs charge only in one direction. Our coverage of <a href="https://bitcoinversus.tech/2026/11/01/ford-fathom-2027-bidirectional-home-backup-inverter-10kw-28350/">vehicle-to-home backup inverter designs</a> explains why bidirectional capability cannot be inferred from a charging plug alone.</p>



<p class="wp-block-paragraph"><strong>Key takeaway:</strong> AC charging uses a converter carried by the car. DC fast charging shifts most conversion hardware into the station. Understanding the distinction makes charger ratings, actual charging speeds and future vehicle-to-grid features easier to evaluate.</p>



<p class="wp-block-paragraph"><strong>Primary references:</strong> <a href="https://afdc.energy.gov/vehicles/how-do-all-electric-cars-work.html">U.S. DOE, electric-vehicle components</a>; <a href="https://afdc.energy.gov/fuels/electricity-stations">DOE, EV charging infrastructure</a>; <a href="https://www.onsemi.com/company/newsroom/blog/automotive/key-design-considerations-for-on-board-charger">onsemi, OBC design</a>; <a href="https://www.ti.com/document-viewer/lit/html/sbaa819">Texas Instruments, AC/DC charging architecture (2026)</a>; <a href="https://www.epa.gov/greenvehicles/plug-electric-vehicle-charging-basics">U.S. EPA, charging basics</a>.</p>



<p class="wp-block-paragraph"><em><strong>Editor’s note:</strong> The featured colored-pencil illustration is conceptual and not a photograph of a commercial OBC. Both embedded videos predate publication and are used for technical explanation rather than as evidence of a new product release.</em></p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech Bitcoin donation QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
