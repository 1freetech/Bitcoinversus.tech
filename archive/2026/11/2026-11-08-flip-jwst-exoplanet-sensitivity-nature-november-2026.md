---
title: "FLIP Reveals Exoplanet Signal Hidden in Webb Data"
date: 2026-11-08
published: "2026-11-08T07:50:19"
modified: "2026-11-08T07:50:19"
wordpress_post_id: 31282
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/08/flip-jwst-exoplanet-sensitivity-nature-november-2026/"
featured_media_id: 31271
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Photographing a planet outside our solar system is difficult because its host star can be <strong>100,000 times brighter</strong> in near-infrared light. Astronomers use a <strong>coronagraph</strong> to mask much of the star, then process residual glare to find the faint planetary signal. Telescope instabilities, tiny pointing errors and thermal drift can leave misleading patterns in an image. New software called <strong>Physics-based Learning for Imaging Planets (FLIP)</strong> addresses the problem by reconstructing the telescope’s optics in software.</p>



<p class="wp-block-paragraph">In a <a href="https://www.nature.com/articles/s41586-026-11213-z">peer-reviewed Nature paper published November 4, 2026</a>, scientists report that FLIP made exoplanet detection <strong>roughly 2–15 times more sensitive</strong> than conventional processing in tested James Webb Space Telescope observations. The method recovered a signal from <strong>51 Eridani b</strong> at <strong>4.3 micrometers</strong> where earlier analysis of the same observations had failed. The giant planet was previously discovered with ground-based telescopes; the finding is a new wavelength-specific image, not a newly discovered world.</p>



<h2 class="wp-block-heading">How physics-based learning removes starlight</h2>



<p class="wp-block-paragraph">Webb’s <a href="https://science.nasa.gov/mission/webb/nircam/">Near-Infrared Camera (NIRCam)</a> includes coronagraphic observing modes. Traditional processing estimates the star’s point-spread function—a characteristic pattern of light—from reference exposures. When telescope conditions change between exposures, the reference may leave bright residuals that obscure neighboring objects. FLIP takes a different route: it simulates the star, telescope optics and detector, then adjusts model parameters with automatic differentiation and iterative optimization.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1400" height="660" data-attachment-id="31272" data-permalink="https://bitcoinversus.tech/flip-jwst-computational-imaging-workflow/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?fit=1400%2C660&amp;ssl=1" data-orig-size="1400,660" data-comments-opened="1" data-image-title="How FLIP models and subtracts starlight — workflow" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Conceptual FLIP workflow reconstructed from Ferrer-Chavez et al., Nature (2026). Graphic: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?fit=1024%2C483&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=1400%2C660&#038;ssl=1" alt="Workflow diagram showing Webb observation, simulation of stellar point-spread function, optical optimization, subtraction and planet signal inspection." class="wp-image-31272" loading="lazy" style="max-width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?w=1400&amp;ssl=1 1400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=125%2C59&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=300%2C141&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=768%2C362&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=1024%2C483&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=1200%2C566&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-computational-imaging-workflow.png?resize=1320%2C622&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original explanatory diagram based on Ferrer-Chavez et al., Nature (2026). Design and credit: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">Calibration starts with a reference exposure and continues with fine-tuning on the science observation. The computed stellar pattern can then be subtracted, leaving a better opportunity to isolate a planetary signal. Researchers did not describe a generative image system inventing an exoplanet: instrument physics constrains the process. Computational astronomy already extends to other tasks, including <a href="https://bitcoinversus.tech/2026/10/09/claude-maps-the-entire-sky/">AI-assisted analysis of large sky surveys</a>.</p>



<h2 class="wp-block-heading">Four observations, four important limits</h2>



<p class="wp-block-paragraph">The study evaluated <strong>four datasets from three star systems</strong>: HIP 65426, 51 Eridani in two filters, and TYC 5899. For TYC 5899, which has no known planetary companion, the team injected simulated planets to measure recovery performance. Those simulated targets must not be counted as actual discoveries.</p>



<p class="wp-block-paragraph">Compared with the established KLIP algorithm, FLIP improved sensitivity in TYC 5899 data by approximately <strong>15× at 0.5 arcsecond</strong> and <strong>5× at 1 arcsecond</strong>. For the 51 Eridani F430M dataset, the comparable improvements were approximately <strong>5× and 2.5×</strong>. An arcsecond describes an angular separation in the sky, not a physical planet-to-star distance. The ratios depend on star system, filter and angular position; none represents a universal processing-speed increase.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1200" height="700" data-attachment-id="31273" data-permalink="https://bitcoinversus.tech/flip-jwst-sensitivity-comparison/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?fit=1200%2C700&amp;ssl=1" data-orig-size="1200,700" data-comments-opened="1" data-image-title="FLIP versus KLIP detection sensitivity chart" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Approximate improvements at selected angular separations. Source: Ferrer-Chavez et al., Nature (2026), Figure 3. Visualization: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?fit=1024%2C597&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?resize=1200%2C700&#038;ssl=1" alt="Bar chart of approximate sensitivity improvement versus KLIP: fifteen and five times for TYC 5899, five and two-point-five times for 51 Eridani." class="wp-image-31273" loading="lazy" style="max-width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?resize=125%2C73&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?resize=300%2C175&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?resize=768%2C448&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flip-jwst-sensitivity-comparison.png?resize=1024%2C597&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Reported approximate sensitivity ratios at two separations, Ferrer-Chavez et al., Nature (2026), Figure 3. Visualization: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">For the previously hidden <strong>51 Eridani b</strong> detection in the F430M filter, the authors measured a <strong>signal-to-noise ratio of 6.3</strong>. A 4.3-micrometer observation overlaps a carbon-dioxide absorption band, potentially helping scientists study atmospheric properties. The detected signal is not, by itself, a completed chemical-abundance measurement. Earlier <a href="https://bitcoinversus.tech/2026/10/15/top-7-largest-reported-exoplanets/">BitcoinVersus.Tech reporting on known exoplanets</a> highlights the wide variety of worlds under investigation.</p>



<h2 class="wp-block-heading">Better analysis, not unlimited telescope capability</h2>



<p class="wp-block-paragraph">The researchers envision FLIP improving searches for fainter or cooler planets and possibly contributing to future observatories such as the proposed Habitable Worlds Observatory. No Earth analogue was discovered in the study, however, and improved processing cannot eliminate photon noise, uncertain calibration or every false positive. Repeated application across more datasets will test robustness, scalability and computing cost.</p>



<p class="wp-block-paragraph">Different space instruments also solve different problems. <a href="https://bitcoinversus.tech/2026/10/02/nasa-prima-far-infrared-probe-explorer-beyond-webb/">NASA’s planned PRIMA mission</a> concerns far-infrared astronomy, whereas <a href="https://bitcoinversus.tech/2026/11/01/uc-berkeley-cosi-gamma-ray-telescope-cleanroom-video-antimatter-2026/">COSI focuses on gamma rays</a>. FLIP does not replace either instrument. Its significance lies in extracting previously inaccessible information from existing Webb observations without claiming a universal improvement for every target.</p>



<p class="wp-block-paragraph">The next research task is applying physical-model subtraction to larger surveys while checking sensitivity gains, false detections and computational demands. A genuine improvement in recorded data can be important even when no new telescope hardware is involved.</p>



<p class="wp-block-paragraph"><strong>Primary sources:</strong> <a href="https://www.nature.com/articles/s41586-026-11213-z">Ferrer-Chavez et al., Nature, November 4, 2026</a>; <a href="https://www.caltech.edu/about/news/erasing-the-stars-to-find-exoplanets">Caltech report</a>; <a href="https://news.northwestern.edu/stories/2026/11/hidden-planet-emerges-from-the-glare">Northwestern University report</a>; <a href="https://jwst-docs.stsci.edu/jwst-near-infrared-camera/nircam-operations/nircam-coronagraphic-psf-subtraction-operations">Space Telescope Science Institute technical documentation</a>.</p>



<p class="wp-block-paragraph"><em><strong>Editor’s Note:</strong> All measurements are attributed to the peer-reviewed research and participating institutions. BitcoinVersus.Tech has not independently reproduced the analysis. The original in-story diagrams are educational visualizations, not actual telescope observations; the 1200 × 630 cover is AI-assisted conceptual artwork, not a scientific image of 51 Eridani b. No unverified video embeds were used.</em></p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph">To support independent technology reporting, scan the original donation QR below for an optional <strong>5,000-satoshi</strong> contribution. On a phone, display the code on another screen and scan with a compatible Bitcoin wallet, or import the saved QR image if supported. Verify the destination and amount before confirming payment.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original approved BitcoinVersus.Tech 5,000-satoshi donation QR code." class="wp-image-24043" loading="lazy" style="max-width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original approved BitcoinVersus.Tech donation QR. Credit: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on this platform is Verifiably True. If you would like to support the research, please scan QR code.</em></p>
