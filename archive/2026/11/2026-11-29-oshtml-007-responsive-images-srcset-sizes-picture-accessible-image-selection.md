---
title: "OSHTML.007: Responsive Images — srcset, sizes, picture and Accessible Image Selection"
date: 2026-11-29
published: "2026-11-29T14:54:25"
modified: "2026-12-17T11:05:25"
wordpress_post_id: 37301
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/oshtml-007-responsive-images-srcset-sizes-picture-accessible-image-selection/"
featured_media_id: 48477
categories: [44329,5812,2509703,6]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A webpage may display the same photograph on a 360-pixel-wide phone, a tablet, or a desktop monitor. Sending the largest file to every visitor wastes bandwidth, while sending only a small image can produce blurry results. HTML (HyperText Markup Language) provides native resource selection through img (the image), srcset (candidate source files), sizes (a hint about display width) and picture (a way to select sources for different conditions). Continue from <a href="https://bitcoinversus.tech/2026/11/18/oshtml-006-semantic-html-headers-navigation-main-articles-landmarks/">OSHTML.006: Semantic HTML</a> and apply accessible markup to responsive media.</p>


<p class="wp-block-paragraph"><em>Cover photograph: Laptop code — Negative Space, CC0. <a href="https://creativecommons.org/publicdomain/zero/1.0/">License</a>. Contextual photograph, not the lesson experiment.</em></p>




<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>



<p class="wp-block-paragraph">Use a modern browser, a plain-text editor and a local folder. Review <a href="https://bitcoinversus.tech/2026/10/09/oshtml-001-document-structure-doctype-html-head-body-metadata-first-page/">document structure</a>, <a href="https://bitcoinversus.tech/2026/10/15/oshtml-003-attributes-names-values-global-boolean-element-specific-configuration/">HTML attributes</a> and <a href="https://bitcoinversus.tech/2026/11/19/oscss-003-css-units-responsive-sizing-em-rem-percentages-clamp/">responsive CSS sizing</a>. By completion, learners can write accessible img markup; distinguish intrinsic image width, CSS width and device-pixel ratio; implement srcset and sizes; select art direction or alternative formats with picture; and diagnose the selected resource using browser developer tools.</p>



<h2 class="wp-block-heading">1. Accessible images and intrinsic dimensions</h2>



<p class="wp-block-paragraph">The src attribute names the fallback image resource. The alt attribute supplies equivalent text for informative images, such as “A network switch with four installed optical transceivers.” Decorative imagery that contributes no information uses alt=&#8221;&#8221;. A linked image acting as a button needs an accessible name describing its purpose. Avoid repeating an adjacent caption verbatim. The width and height attributes can reserve space at the image&#8217;s aspect ratio before downloading, reducing layout shifts. For a 1200 by 630 image, use <code>&lt;img src="devices.png" alt="Desktop, tablet and phone displaying landscape imagery" width="1200" height="630"&gt;</code>. CSS can make the image fit its container with <code>img { max-width: 100%; height: auto; }</code>.</p>



<h2 class="wp-block-heading">2. CSS pixels, physical pixels and resolution selection</h2>



<p class="wp-block-paragraph">Intrinsic width is the width of the source file in image pixels. CSS width describes the space occupied in layout. Device-pixel ratio (DPR) relates device pixels to CSS pixels. An image displayed at 400 CSS pixels on a DPR 2 screen may benefit from a source approximately 800 image pixels wide. Browser selection also depends on caching, zoom, available candidates and implementation policy, so the arithmetic is a target rather than a guarantee.</p>



<p class="wp-block-paragraph">The width-descriptor syntax lists actual candidate widths: <code>&lt;img src="landscape-800.jpg" srcset="landscape-400.jpg 400w, landscape-800.jpg 800w, landscape-1200.jpg 1200w" sizes="(max-width: 600px) 100vw, 600px" alt="Mountain landscape" width="1200" height="630"&gt;</code>. The first matching sizes condition describes the anticipated display width; the last value is the fallback. For a viewport of 400 CSS pixels the declared slot is 400 CSS pixels. At 1000 CSS pixels the slot is 600 CSS pixels. The CSS layout must independently match these hints: <code>img { display: block; width: 100%; max-width: 600px; height: auto; }</code>. Width descriptors must equal actual source widths. Density descriptors such as 1x and 2x instead describe alternative pixel densities for a fixed-size image; do not mix descriptor types in one srcset.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=fp9eVtkQ4EA">Web Dev Simplified’s responsive images tutorial</a> introduces image selection for faster page loading.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/fp9eVtkQ4EA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Web Dev Simplified — Make Your Site Lightning Fast With Responsive Images.</figcaption></figure>



<h2 class="wp-block-heading">3. Art direction and format negotiation</h2>



<p class="wp-block-paragraph">Resolution switching preserves the composition. Art direction changes the crop or composition to keep essential detail visible. The picture element lets authors declare alternatives in priority order. For example: <code>&lt;picture&gt;&lt;source media="(max-width: 600px)" srcset="portrait.jpg"&gt;&lt;img src="wide.jpg" alt="Technician inspecting a rack"&gt;&lt;/picture&gt;</code>. Use an img fallback inside every picture. Place alt on img rather than source. When switching aspect ratios, supply appropriate dimensions on source where supported, and test layout stability.</p>



<p class="wp-block-paragraph">Format alternatives use a type hint. For example: <code>&lt;picture&gt;&lt;source type="image/avif" srcset="landscape.avif"&gt;&lt;source type="image/webp" srcset="landscape.webp"&gt;&lt;img src="landscape.jpg" alt="Mountain landscape"&gt;&lt;/picture&gt;</code>. The browser can choose a supported format. Keep the visual meaning equivalent across alternatives. Avoid marking the main above-the-fold image loading=&#8221;lazy&#8221; if it delays important content; lazy loading is useful for below-the-fold imagery.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=Nnst-gK38ow">The advanced HTML image techniques tutorial</a> explains responsive image formats and markup.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Nnst-gK38ow?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Advanced HTML Image Techniques — srcset, picture, WebP and AVIF, preload, figure and figcaption.</figcaption></figure>



<h2 class="wp-block-heading">4. Hands-on browser lab</h2>



<p class="wp-block-paragraph">Open the <a href="https://mdn.github.io/learning-area/html/multimedia-and-embedding/responsive-images/responsive.html">MDN live responsive-images demonstration</a> and its <a href="https://github.com/mdn/learning-area/blob/main/html/multimedia-and-embedding/responsive-images/responsive.html">source markup</a>. The demonstration includes an art-directed picture and a width-based image selection example. Open DevTools, enable the device toolbar, set a narrow viewport and reload with cache disabled in the Network panel. Filter requests to images. Record the selected filenames and their transferred sizes. Repeat at a desktop viewport and at another DPR. In the console, <code>document.querySelector('picture img').currentSrc</code> reports the resolved picture image URL; <code>document.querySelectorAll('img')</code> lets you locate the resolution-switching image. Compare <code>window.devicePixelRatio</code> and the image&#8217;s <code>getBoundingClientRect().width</code> with the source width. A cached larger resource may be reused, so do not assume resizing always causes a new request.</p>



<p class="wp-block-paragraph">For an original local exercise, export the same owned or openly licensed landscape at 400, 800 and 1200 pixels wide, preserving aspect ratio. Save them as landscape-400.jpg, landscape-800.jpg and landscape-1200.jpg. Create index.html using the document skeleton from OSHTML.001, put the markup from section 2 in main, and add the CSS in style within head. Include <code>&lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;</code> in head. Open index.html locally. No accounts, server credentials or production website changes are needed. Confirm all candidate files exist, alt text describes the actual picture and layout remains within the viewport.</p>



<h2 class="wp-block-heading">5. Practice and assessment</h2>



<p class="wp-block-paragraph">Exercise A: a 500 CSS-pixel image at DPR 2 has a nominal target of how many source pixels? Exercise B: for the sizes expression in section 2, determine the slot at viewport widths of 360 and 900 CSS pixels. Exercise C: explain which element carries alt when picture is used. Exercise D: if a portrait crop is required on phones, choose between CSS shrinking, srcset alone and picture. Exercise E: rename one local candidate to create a broken path, observe the failed request, restore the filename and reload. Never alter a production page for the experiment.</p>



<h2 class="wp-block-heading">Answer key</h2>



<p class="wp-block-paragraph">A: About 1000 source pixels: multiply the 500 CSS-pixel display width by the device pixel ratio of 2. The browser can still select a different candidate based on available files and its own policies. B: 360 and 600 CSS pixels. The 360-pixel viewport meets the 600-pixel maximum and uses the whole viewport width; 900 exceeds the maximum and uses the 600-pixel fallback. C: The img element carries alt text. A source supplies a file choice, not a separate accessible description. D: Choose picture for different crops; resizing alone does not change what the picture shows, and width candidates in srcset are meant for alternate resolutions of the same composition. E: Check the Network panel for the failed file and verify the corrected path after reloading. Do not assume the browser will automatically retry another candidate.</p>



<h2 class="wp-block-heading">Glossary and authoritative references</h2>



<p class="wp-block-paragraph">Intrinsic width: source image width in pixels. DPR: device pixels per CSS pixel. Slot size: anticipated rendered width described by sizes. Art direction: selection of alternative compositions. currentSrc: resolved URL of the selected image resource. For normative requirements, see the <a href="https://html.spec.whatwg.org/multipage/images.html">WHATWG HTML image standard</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images">MDN responsive images guide</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img">img reference</a> and <a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture">picture reference</a>.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True.</p>
