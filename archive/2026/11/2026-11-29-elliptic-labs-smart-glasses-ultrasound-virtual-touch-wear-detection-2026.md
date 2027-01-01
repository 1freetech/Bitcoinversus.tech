---
title: "Smart Glasses Could Detect Taps and Swipes Using Their Existing Microphones and Speakers"
date: 2026-11-29
published: "2026-11-29T02:32:21"
modified: "2026-12-29T22:18:22"
wordpress_post_id: 36802
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/elliptic-labs-smart-glasses-ultrasound-virtual-touch-wear-detection-2026/"
featured_media_id: 64146
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Norwegian embedded AI developer Elliptic Labs is exploring a way to give smart glasses touch and wear-detection functions without adding dedicated sensing components. Its <a href="https://ellipticlabs.com/mfn_news/elliptic-labs-signs-proof-of-concept-agreement-for-smart-glasses/">November 24, 2026 announcement</a> confirms a proof-of-concept agreement with an unnamed eyewear customer. The proposed software would recognize when glasses are put on or removed, as well as taps, double taps and directional swipes on the frame. The company expects to conclude the evaluation in January 2027; the agreement contains no commitment to commercial deployment.</p>

<p class="wp-block-paragraph">Elliptic Labs’ <a href="https://www.youtube.com/watch?v=r3DLEDkYPe8">2018 ultrasound gesture detection demonstration</a> offers historical context for using sound to sense movement.</p>
<p><span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/r3DLEDkYPe8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span></p>

<p class="wp-block-paragraph"><em>An earlier Mobile World Congress 2018 demonstration of Elliptic Labs&#8217; ultrasound gesture detection in smart speakers. Historical context, not footage of the new glasses.</em></p>

<h2 class="wp-block-heading">Turning audio hardware into a virtual sensor</h2>

<p class="wp-block-paragraph">A conventional wearable can use dedicated capacitive, optical or mechanical sensors to identify interactions. Elliptic Labs instead proposes extracting information from existing speakers, microphones and other onboard sensors. Its embedded machine-learning models combine ultrasonic and ambient acoustic information without using camera data. Our coverage of <a href="https://bitcoinversus.tech/2026/11/27/cornell-echomotion-smartwatch-ultrasound-12-joints-2026/">Cornell&#8217;s smartwatch motion-tracking research</a> illustrates a separate application of acoustic sensing in wearables.</p>

<p class="wp-block-paragraph">In an active acoustic sensing system, a transmitted sound can interact with surrounding objects before returning to a microphone. Changes in the received signal can reveal movement or proximity. Physical contact with a frame can also alter its vibration and acoustic characteristics. Signal-processing algorithms must separate relevant patterns from interference, and a classifier can use those patterns to recognize intended actions. Elliptic Labs has not published the exact signal-processing architecture for its prospective customer&#8217;s glasses.</p>

<h2 class="wp-block-heading">The engineering trade-off</h2>

<p class="wp-block-paragraph">Removing separate sensing components could free valuable space inside the narrow arms of a pair of glasses. Weight and packaging are already significant constraints, as illustrated by <a href="https://bitcoinversus.tech/2026/11/19/vuzix-ultralite-color-under-40-grams-microled-ai-smart-glasses-2026/">Vuzix&#8217;s lightweight display eyewear</a> and <a href="https://bitcoinversus.tech/2026/11/26/kaist-cualo2-smart-glasses-polarization-optics-120-times-thinner-2026/">KAIST&#8217;s research into thinner polarization optics</a>. Software-defined sensing still requires electrical power, processing time and compatible acoustic components. Existing speakers and microphones may also be needed simultaneously for conversations and media playback.</p>

<p class="wp-block-paragraph">The Mac Observer’s <a href="https://www.youtube.com/watch?v=iaaqC1HQEzc">2020 interview on smartphone acoustic sensing</a> illustrates the earlier use of existing speakers and microphones.</p>
<p><span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/iaaqC1HQEzc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span></p>

<p class="wp-block-paragraph"><em>The Mac Observer&#8217;s 2020 interview and demonstration covers Elliptic Labs&#8217; earlier use of existing smartphone speakers and microphones for sensing.</em></p>

<p class="wp-block-paragraph">A practical implementation must distinguish intentional gestures from accidental contact, environmental noise and routine adjustment of the glasses. Manufacturers should evaluate false activations, missed gestures, latency, power consumption and performance across different users and frame designs. Local model execution can avoid a network round trip for recognition, but does not establish that every other function of the eyewear operates privately. Our <a href="https://bitcoinversus.tech/2026/11/15/samsung-google-gemini-intelligent-eyewear-warby-parker-gentle-monster-pricing-december-2026/">coverage of Android XR intelligent eyewear</a> explains the broader privacy considerations.</p>

<h2 class="wp-block-heading">From evaluation to a commercial product</h2>

<p class="wp-block-paragraph">Elliptic Labs&#8217; <a href="https://ellipticlabs.com/mfn_news/elliptic-labs-q3-2026-first-wearables-contract-and-full-effect-of-cost-reductions/">November 19 business update</a> identifies a separate commercial smartwatch agreement with an anticipated launch in the second quarter of 2027. That contract should not be confused with the newer glasses evaluation. The November 24 disclosure provides no customer identity, product release date, measured detection accuracy or power consumption results. The next milestone is completion of the evaluation, followed by evidence of reliable operation and a manufacturing commitment.</p>

<p class="wp-block-paragraph">Featured image: Ray-Ban Meta Gen 1 glasses, a separate illustrative product, photographed by <a href="https://commons.wikimedia.org/wiki/File:Ray-Ban_Meta_Gen_1_smart_glasses_with_charging_case.jpg">CCadio via Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, cropped. No affiliation with the unnamed evaluation customer is implied.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech voluntary donation QR code supporting independent technical research" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
