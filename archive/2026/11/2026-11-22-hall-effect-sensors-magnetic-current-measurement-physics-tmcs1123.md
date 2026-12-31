---
title: "What Is a Hall-Effect Sensor? How Magnetism Measures Electric Current"
date: 2026-11-22
published: "2026-11-22T20:23:45"
modified: "2026-11-22T20:23:45"
wordpress_post_id: 34973
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/hall-effect-sensors-magnetic-current-measurement-physics-tmcs1123/"
featured_media_id: 34972
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong>Hall-effect current sensing</strong> measures electrical current by detecting its magnetic field rather than directly measuring the voltage drop across a resistor. The principle dates to Edwin Hall&#8217;s 1879 discovery, yet modern semiconductor versions operate inside motor drives, battery systems, EV chargers, and industrial power electronics. A Hall sensor can measure steady direct current as well as alternating current, unlike a conventional current transformer.</p>

<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Classification</th><td>Magnetic-field sensor and current transducer</td></tr><tr><th>Discovered</th><td>1879, Edwin H. Hall</td></tr><tr><th>Physical mechanism</th><td>Lorentz force, transverse Hall voltage</td></tr><tr><th>Measured signals</th><td>Magnetic flux density; AC or DC conductor current</td></tr><tr><th>Typical uses</th><td>Motor control, inverters, EV chargers, battery systems</td></tr><tr><th>Key limitations</th><td>Offset, thermal drift, magnetic interference, bandwidth, conductor heating</td></tr></tbody></table><figcaption class="wp-element-caption">Reference summary. Implementation and electrical isolation depend on the selected sensor architecture.</figcaption></figure>

<h2 class="wp-block-heading">Physical principle</h2>

<p class="wp-block-paragraph">Charge carriers moving through a thin conductor experience a sideways <strong>Lorentz force</strong> when a magnetic field acts perpendicular to their motion. Accumulated charge produces a transverse voltage. In the ideal, single-carrier approximation, the magnitude follows <strong>V<sub>H</sub> = I<sub>s</sub>B/(nqt)</strong>, where I<sub>s</sub> is the sensor&#8217;s bias current, B is magnetic flux density, n is carrier density, q is elementary charge, and t is the sensing layer&#8217;s thickness. The <a href="https://www.nist.gov/pml/nanoscale-device-characterization-division/popular-links/hall-effect/hall-effect">U.S. National Institute of Standards and Technology</a> explains the measurement geometry and carrier-sign convention.</p>

<p class="wp-block-paragraph">A power cable generates a surrounding magnetic field related to the cable current. The Hall element measures that field; calibrated electronics convert it into an output voltage or digital value. Importantly, the sensor&#8217;s bias current in the equation is <em>not</em> the load current in the measured cable.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/qK5hDY4B0H8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>

<p class="wp-block-paragraph"><em>Video: Texas Instruments, “Introduction to magnetic current sensing,” explains direct versus magnetic current measurement and Ampère&#8217;s law.</em></p>

<h2 class="wp-block-heading">Sensor architectures</h2>

<p class="wp-block-paragraph"><strong>Open-loop</strong> sensors translate the sensed field directly into an output. <strong>Closed-loop</strong> magnetic transducers use a feedback winding to oppose the measured field, improving some linearity and accuracy characteristics at increased size, cost and power consumption. A magnetic core may concentrate flux around a conductor; coreless integrated sensors instead position Hall elements near an internal copper path.</p>

<p class="wp-block-paragraph">“Contactless” needs qualification. A clamp-style transducer can surround an existing insulated conductor without interrupting it. An <strong>in-package</strong> Hall IC often requires load current to pass through the package&#8217;s dedicated conductor, although its sensing circuitry remains galvanically isolated from that path. Electrical isolation is established by the device&#8217;s rated construction and certification, not by the Hall effect alone.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/F_GUbKJQQug?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>

<p class="wp-block-paragraph"><em>Video: Texas Instruments, “Hall-effect current sensing,” covers integrated devices, isolation, stray fields and thermal limits.</em></p>

<h2 class="wp-block-heading">2026 device example: Texas Instruments TMCS1123</h2>

<p class="wp-block-paragraph">The <a href="https://www.ti.com/product/TMCS1123">TMCS1123</a> is an active, coreless Hall-effect current sensor whose published specifications include <strong>250 kHz small-signal bandwidth</strong>, a maximum continuous-current listing of <strong>80 A</strong>, reinforced isolation, and circuitry designed to reject external magnetic fields. Its <strong>May 12, 2026</strong> datasheet revision provides variant-specific limits. The 80 A figure must not be treated as an unconditional rating at every ambient temperature or PCB layout.</p>

<p class="wp-block-paragraph">For a hypothetical linear sensor with <strong>50 mV/A sensitivity</strong>, a positive 12 A reading shifts the output <strong>0.60 V</strong> above its zero-current reference: 12 × 0.050 = 0.60. The final indicated current depends on reference voltage, polarity, calibration, gain error and temperature. The example is an illustrative calculation, not a laboratory measurement.</p>

<h2 class="wp-block-heading">Comparison with other current sensors</h2>

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Technology</th><th>DC sensing</th><th>Key tradeoff</th></tr></thead><tbody><tr><td>Hall-effect sensor</td><td>Yes</td><td>Magnetic interference and drift require attention</td></tr><tr><td>Shunt resistor</td><td>Yes</td><td>Direct electrical connection and I²R loss</td></tr><tr><td>Conventional current transformer</td><td>No steady DC</td><td>Measures changing flux; suitable for AC</td></tr></tbody></table><figcaption class="wp-element-caption">Capabilities are generic; specific bandwidth, insulation and accuracy are device-dependent.</figcaption></figure>

<h2 class="wp-block-heading">Engineering limitations and applications</h2>

<p class="wp-block-paragraph">Designers must check offset error near zero current, temperature-dependent sensitivity, overcurrent transients, thermal rise in the primary conductor, common-mode immunity and magnetic crosstalk from adjacent phases. A 250 kHz bandwidth specification does not imply accurate measurement of arbitrarily fast switching edges; filters, propagation delay and the data-acquisition chain also matter. Manufacturer guidance from <a href="https://www.allegromicro.com/en/insights-and-innovations/allegro-technology/hall-effect-sensor-technology">Allegro MicroSystems</a> discusses Hall-sensor layouts and their practical magnetic response.</p>

<p class="wp-block-paragraph">Current feedback is essential to the <a href="https://bitcoinversus.tech/2026/10/11/oseec-018-variable-frequency-drive-engineering-rectifier-dc-bus-pwm-vector-harmonics/">PWM and vector-control systems used by variable-frequency drives</a>, while related sensor choices affect <a href="https://bitcoinversus.tech/2026/11/22/what-is-ev-onboard-charger-ac-dc-charging-explained/">EV onboard chargers</a>. For a broader electrical context, compare <a href="https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/">transformer-based electrical isolation</a> and <a href="https://bitcoinversus.tech/2026/11/22/wits-transverse-faraday-effect-magnets-optical-fiber-2026/">magneto-optical Faraday effects in fiber</a>, which involve different physical phenomena.</p>

<h2 class="wp-block-heading">Primary references</h2>

<ul class="wp-block-list"><li><a href="https://www.nist.gov/pml/nanoscale-device-characterization-division/popular-links/hall-effect/hall-effect">NIST: The Hall Effect</a>, semiconductor transport physics and carrier-density formula.</li><li><a href="https://www.ti.com/product/TMCS1123">Texas Instruments: TMCS1123 product specifications</a>, active product page and 2026 datasheet links.</li><li><a href="https://www.ti.com/document-viewer/lit/html/SSZTCY8/GUID-2CA6D4A4-EC52-4658-A66B-947ABAEE291D">Texas Instruments: High-voltage Hall-current sensing design</a>, drift, accuracy and isolation considerations.</li><li><a href="https://www.allegromicro.com/en/insights-and-innovations/allegro-technology/hall-effect-sensor-technology">Allegro MicroSystems: Hall-effect sensor technology</a>.</li></ul>

<hr class="wp-block-separator has-alpha-channel-opacity" />

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.tech research support donation QR code" class="wp-image-24593" style="width:180px" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>