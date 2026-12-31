---
title: "OSSEC.017: Why EUV Chip Masks Need Ultra-Thin Pellicles"
date: 2026-11-21
published: "2026-11-21T10:31:26"
modified: "2026-12-10T12:14:03"
wordpress_post_id: 34332
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/ossec-017-euv-mask-pellicles-transmission-heat-particles/"
featured_media_id: 34327
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSSEC.017</strong> examines a surprisingly demanding part of advanced chipmaking: a protective membrane called the <strong>extreme-ultraviolet (EUV) pellicle</strong>. A pellicle holds particles away from the patterned surface of a lithography mask. Its purpose is to reduce repeated printing defects without substantially blocking the light that forms microscopic chip features. For EUV systems, the barrier must also survive radiation, heat and handling without rupturing.</p>



<p class="wp-block-paragraph">The previous <a href="https://bitcoinversus.tech/2026/11/15/ossec-016-euv-stochastic-defects-line-edge-roughness-inspection/">OSSEC.016</a> covered stochastic line and contact defects. Pellicles address a different source of risk: contamination of the reusable mask itself. <a href="https://www.asml.com/en/company/stories/2022/the-euv-pellicle-indistinguishable-from-magic">ASML&#8217;s account of pellicle development</a> explains why protecting the mask became a key EUV manufacturing challenge.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/itrbtO-tDb0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>ASML, “How ASML machines generate EUV light.” Official manufacturer video showing the 13.5-nanometer illumination system in which EUV mask and pellicle requirements arise.</em></figcaption></figure>



<h2 class="wp-block-heading">Why a particle on the mask is dangerous</h2>



<p class="wp-block-paragraph">A photomask carries the pattern for a chip layer and can expose many wafers. A particle attached directly to the mask may create a recurring defect at corresponding locations. A pellicle is mounted a short distance above the patterned surface, so arriving particles land <strong>outside the imaging plane</strong> rather than at the focused pattern. The <a href="https://www.asml.com/en/company/stories/2022/the-euv-pellicle-indistinguishable-from-magic">ASML explanation</a> describes how the membrane intercepts contamination during scanner operation.</p>



<p class="wp-block-paragraph">Unlike conventional transmissive masks, an EUV mask reflects light from a finely engineered multilayer mirror. EUV illumination has a wavelength near <strong>13.5 nanometers</strong>, and most materials strongly absorb it. A pellicle therefore cannot simply be made thicker for durability. <a href="https://bitcoinversus.tech/2026/10/01/asml-tsmc-12-inch-photomasks-high-na-euv-half-field/">The site&#8217;s High-NA mask story</a> supplies related scanner and mask context.</p>



<h2 class="wp-block-heading">The double-pass transmission calculation</h2>



<p class="wp-block-paragraph">EUV light passes through a pellicle on its way to the reflective mask and passes through again after reflection. Suppose a <em>hypothetical</em> membrane transmits <strong>90%</strong> of the light on each pass. The two-pass factor equals <strong>0.90 × 0.90 = 0.81</strong>: only <strong>81%</strong> remains after traversing the membrane twice, before accounting for other optical losses. The membrane-related reduction is <strong>19%</strong>, not 10%.</p>



<p class="wp-block-paragraph">An improved membrane transmitting 95% per pass yields <strong>0.95² = 90.25%</strong> across both passes. That represents 9.25 percentage points more transmission than the 90%-per-pass example. These figures illustrate optical arithmetic; they are not measurements of a current commercial scanner. Actual throughput also depends on source power, exposure dose and other constraints.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Mbx6lsXSYVE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>SemiSlides, “[EUVL Part 4] EUV Mask” (January 2024). The pellicle section starts around 53:15 and covers thin-membrane challenges, materials and mask mounting; earlier chapters explain EUV mask structure and inspection.</em></figcaption></figure>



<h2 class="wp-block-heading">Heat, durability and inspection trade-offs</h2>



<p class="wp-block-paragraph">Energy not transmitted can be reflected, scattered or absorbed; it should not all be counted as membrane heating. The absorbed portion raises a serious thermal-design challenge in vacuum, where convection is limited. ASML reports development of extraordinarily thin membranes able to tolerate high operating temperatures. Independent <a href="https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/admi.202202489">peer-reviewed pellicle research</a> evaluates alternatives including carbon-based materials for optical and mechanical performance.</p>



<p class="wp-block-paragraph">Pellicles reduce particle-driven risk but do not repair defects already present in the reflective mask or guarantee a perfect wafer. Inspection can become harder when the membrane blocks certain measurement techniques. <a href="https://research.ibm.com/publications/through-pellicle-defect-inspection-of-euv-masks-using-an-arf-based-inspection-tool">IBM&#8217;s through-pellicle inspection study</a> explains the challenge. For earlier process background, see <a href="https://bitcoinversus.tech/2026/11/07/ossec-015-lithography-focus-exposure-process-windows-fem-depth-of-focus/">OSSEC.015 on focus and exposure</a> and <a href="https://bitcoinversus.tech/2026/10/31/ossec-014-lithography-overlay-engineering-alignment-metrology-correction/">OSSEC.014 on overlay alignment</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/sU9KNgQa0Ck?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Frederick Chen, “Explaining Pellicle-Free EUV Yield Loss” (September 2025). A simulation-based explainer, not fab yield data; the video&#8217;s description states that its 20 example wafers represent independent modeled cases.</em></figcaption></figure>



<h2 class="wp-block-heading">Practical engineering review</h2>



<p class="wp-block-paragraph">In a classroom review, compare two pellicle designs using their qualified EUV transmission, heat tolerance, mechanical margin, particle protection and compatible inspection method. Confirm whether numbers are per-pass or double-pass, measured or modeled, and applicable to the same tool conditions. Never infer pellicle suitability from transparency alone. <strong>Checkpoint:</strong> If a membrane transmits 90% of the incident EUV power per pass, what fraction remains after two identical passes? <strong>Answer:</strong> 81% relative to the power before the first pass, neglecting mask reflectivity and other losses. On a reflective mask, the light crosses the membrane on the way in and on the way out, so the two transmission fractions multiply: 0.9 × 0.9 = 0.81. A per-pass number describes just one crossing. Mask handling and scanner maintenance require approved cleanroom procedures and qualified personnel.</p>



<p class="wp-block-paragraph"><strong>Lesson conclusion:</strong> the EUV pellicle is a precision contamination shield. Its value comes from preventing printable particles while keeping optical loss, heating, deformation and inspection limitations within validated manufacturing requirements.</p>
