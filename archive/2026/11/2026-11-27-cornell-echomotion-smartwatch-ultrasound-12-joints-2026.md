---
title: "Cornell Turns an Ordinary Smartwatch Into a Full-Body Motion Tracker Using Sound"
date: 2026-11-27
published: "2026-11-27T20:45:03"
modified: "2026-11-27T20:45:03"
wordpress_post_id: 36101
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/27/cornell-echomotion-smartwatch-ultrasound-12-joints-2026/"
featured_media_id: 36097
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Cornell University researchers have demonstrated a way to estimate full-body movement using the speaker and microphone already installed in a smartwatch. Called EchoMotion, the system reconstructs the positions of 12 body joints using reflected ultrasonic signals and a compact machine-learning model. The university <a href="https://news.cornell.edu/stories/2026/11/researchers-track-whole-body-movement-just-smartwatch">announced the findings on November 11, 2026</a>, following presentation of the research at UbiComp/ISWC in October. The system remains a research demonstration rather than an available consumer fitness application.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="800" height="450" data-attachment-id="36093" data-permalink="https://bitcoinversus.tech/saif-mahmud-a-phd-cand/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?fit=800%2C450&amp;ssl=1" data-orig-size="800,450" data-comments-opened="1" data-image-title="Cornell EchoMotion research demonstration" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?fit=800%2C450&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?resize=800%2C450&#038;ssl=1" alt="Research demonstration with a smartwatch and reconstructed pose displayed on a monitor" class="wp-image-36093" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?w=800&amp;ssl=1 800w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/saif-mahmud-a-phd-cand.jpg?resize=768%2C432&amp;ssl=1 768w" sizes="auto, (max-width: 800px) 100vw, 800px" /><figcaption class="wp-element-caption"><em>EchoMotion research demonstration. Credit: Cornell University, via Tech Xplore, November 11, 2026.</em></figcaption></figure>



<h2 class="wp-block-heading">How a smartwatch can sense distant joints</h2>



<p class="wp-block-paragraph">Conventional smartwatch motion sensing depends heavily on inertial measurement. An accelerometer measures specific force, while a gyroscope measures angular velocity. Both instruments provide information about the watch itself. Inferring a knee angle or the position of an ankle from wrist motion alone is considerably more difficult because different body configurations can produce similar wrist trajectories.</p>



<p class="wp-block-paragraph">EchoMotion introduces another source of information. Its speaker transmits sound at ultrasonic frequencies, and its microphone receives reflections from surrounding surfaces, including the wearer&#8217;s body. Moving limbs change the acoustic propagation paths. A trained model interprets the resulting signal patterns to estimate body geometry. Unlike optical motion capture, the operating system does not require a camera pointed at the wearer. Related sensing approaches include <a href="https://bitcoinversus.tech/2026/11/26/skytrak-st-pro-three-cameras-doppler-radar-golf-launch-monitor-2026/">Doppler radar and camera-based sports measurement</a> and <a href="https://bitcoinversus.tech/2026/11/23/washu-one-optical-sensor-nine-touch-points-ai-microresonator-2026/">machine-learning-assisted optical touch sensing</a>.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="772" height="774" data-attachment-id="36094" data-permalink="https://bitcoinversus.tech/echomotion_thumbnail/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?fit=772%2C774&amp;ssl=1" data-orig-size="772,774" data-comments-opened="1" data-image-title="EchoMotion hardware and pose reconstruction" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?fit=772%2C774&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=772%2C774&#038;ssl=1" alt="Custom and commercial watch acoustic configurations and reconstructed exercise poses" class="wp-image-36094" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?w=772&amp;ssl=1 772w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=125%2C125&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=300%2C300&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=768%2C770&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=400%2C400&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/echomotion_thumbnail.png?resize=200%2C200&amp;ssl=1 200w" sizes="auto, (max-width: 772px) 100vw, 772px" /><figcaption class="wp-element-caption"><em>EchoMotion hardware configurations and estimated poses. Source: Catherine Yu, EchoMotion research team, 2026.</em></figcaption></figure>



<h2 class="wp-block-heading">Measuring accuracy and power consumption</h2>



<p class="wp-block-paragraph">The <a href="https://jiwan.kim/blog/21/">researchers&#8217; published abstract</a> reports mean per-joint position errors of 5.36 cm for a custom prototype, 5.99 cm for a commercial smartwatch evaluation and 6.41 cm in a study outside controlled laboratory conditions. The respective groups included 10, 15 and 10 participants. Mean position error describes the average spatial discrepancy between estimated and reference joint locations; it does not imply that every joint stays within that distance. The study is published in <a href="https://doi.org/10.1145/3832001">Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies</a>.</p>



<p class="wp-block-paragraph">According to Cornell, the acoustic sensing prototype required approximately 12 mW. A separate 30-minute Galaxy Watch 6 session consumed 5–6% of its battery. The two measurements describe different system boundaries: sensing power alone cannot establish the complete application&#8217;s energy consumption. <a href="https://www.digitaltrends.com/wearables/researchers-turn-a-galaxy-watch-into-a-full-body-motion-tracking-system-at-zero-cost-its-the-most-exciting-wearable-breakthrough-ive-seen-in-years/">Digital Trends</a> reports that the researchers also demonstrated exercise classification. Small embedded models are an important development direction, as illustrated by <a href="https://bitcoinversus.tech/2026/11/25/arm-cortex-m42-helium-vector-edge-ai-microcontrollers-2026/">Arm&#8217;s vector-processing microcontroller architecture</a>.</p>



<h2 class="wp-block-heading">The next challenge: crowded environments</h2>



<p class="wp-block-paragraph">Acoustic sensing also introduces a distinct challenge: reflections from another person can resemble signals associated with the wearer. Cornell observed reduced performance in a hallway containing other people. Larger and more diverse validation studies would help establish reliability across body types, clothing, watch placement and crowded environments. Potential applications include exercise feedback and avatar control alongside <a href="https://bitcoinversus.tech/2026/11/19/vuzix-ultralite-color-under-40-grams-microled-ai-smart-glasses-2026/">lightweight augmented-reality eyewear</a>. Clinical rehabilitation would require additional validation. EchoMotion demonstrates how existing consumer hardware can acquire a new sensing capability through software without adding dedicated motion-capture equipment.</p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Support independent research with 5,000 satoshis.</em></figcaption></figure>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
