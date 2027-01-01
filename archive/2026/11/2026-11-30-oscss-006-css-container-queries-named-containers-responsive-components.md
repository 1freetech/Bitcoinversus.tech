---
post_id: 38063
title: "OSCSS.006: CSS Container Queries — Named Containers, Responsive Components and cqi Units"
date: "2026-11-30T18:26:21"
modified: "2026-12-09T07:11:07"
permalink: "https://bitcoinversus.tech/2026/11/30/oscss-006-css-container-queries-named-containers-responsive-components/"
categories: [44329,5812,2509703,6]
featured_media: 38106
status: publish
public_body_sha256: "5325df54935d577a033cde360a7fcd8943a807947449313de53fb0ace70d1a89"
---


<p class="wp-block-paragraph">Open-Source CSS Programming • Intermediate • Estimated study time: 35 minutes</p>



<p class="wp-block-paragraph">A responsive component can occupy a narrow sidebar and a wide main panel within the same browser window. A viewport media query sees one shared viewport size, even when each placement provides different space. Container queries allow the component to respond to the dimensions of an eligible ancestor. Review <a href="https://bitcoinversus.tech/2026/11/29/oscss-005-css-grid-tracks-fractional-units-responsive-auto-placement/">CSS Grid</a> for the underlying track layout. The viewport is the visible area available to the page.</p>



<h2 class="wp-block-heading">Prerequisites and objectives</h2>



<p class="wp-block-paragraph">Use a text editor and a modern browser with developer tools. Know HTML structure, CSS selectors, responsive sizing and Grid. Learners will distinguish viewport and container queries, establish a named query container, adapt a descendant at a specified threshold, use container-relative units and verify computed styles.</p>



<h2 class="wp-block-heading">Select the correct measurement boundary</h2>



<p class="wp-block-paragraph">A media query using width ordinarily measures the viewport. A size container query examines an eligible ancestor container instead. The container-type property establishes the sizing context, while container-name lets a query identify a particular named ancestor. The shorthand container combines both declarations. For horizontal writing modes, inline-size containment supports width queries without requiring block-axis size containment. Consult <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries">MDN container queries</a>. A query cannot restyle its own queried container based on that container’s size; the rule targets descendants.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/2rlWBZ17Wes?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Kevin Powell: Container-query instruction, covering component-level responsive techniques. <a href="https://www.youtube.com/watch?v=2rlWBZ17Wes">Watch at source.</a></figcaption></figure>



<h2 class="wp-block-heading">Build and test a reusable inventory component</h2>



<p class="wp-block-paragraph">The example uses identical component classes in two different ancestor widths. The narrow component starts with a single column. The wider component activates a two-column Grid when its named container reaches 400 CSS pixels. Review <a href="https://bitcoinversus.tech/2026/11/29/oscss-004-css-flexbox-main-cross-axes-alignment-wrapping-flexible-sizing/">Flexbox</a> for another layout method. The <a href="https://github.com/1freetech/opencert.tech/blob/main/archive/2026/11/38063-oscss-006-container-queries.lab.html">archived HTML exercise</a> is available for independent reproduction. Save the following complete example as container-query.html:</p>



<p class="wp-block-paragraph">&lt;!doctype html&gt;<br>
&lt;html lang=&#8221;en&#8221;&gt;<br>
&lt;meta charset=&#8221;utf-8&#8243;&gt;<br>
&lt;meta name=&#8221;viewport&#8221; content=&#8221;width=device-width, initial-scale=1&#8243;&gt;<br>
&lt;title&gt;Container query lab&lt;/title&gt;<br>
&lt;style&gt;<br>
&nbsp;&nbsp;.slot { container: device / inline-size; }<br>
&nbsp;&nbsp;.narrow { width: min(100%, 280px); }<br>
&nbsp;&nbsp;.wide { width: min(100%, 560px); }<br>
&nbsp;&nbsp;.device {<br>
&nbsp;&nbsp;&nbsp;&nbsp;display: grid;<br>
&nbsp;&nbsp;&nbsp;&nbsp;gap: 1rem;<br>
&nbsp;&nbsp;&nbsp;&nbsp;grid-template-columns: 1fr;<br>
&nbsp;&nbsp;&nbsp;&nbsp;font-size: 1rem;<br>
&nbsp;&nbsp;&nbsp;&nbsp;overflow-wrap: anywhere;<br>
&nbsp;&nbsp;}<br>
&nbsp;&nbsp;.device h2 { margin: 0; font-size: clamp(1rem, 5cqi, 1.5rem); }<br>
&nbsp;&nbsp;@container device (min-width: 400px) {<br>
&nbsp;&nbsp;&nbsp;&nbsp;.device { grid-template-columns: 1fr 1fr; }<br>
&nbsp;&nbsp;}<br>
&lt;/style&gt;<br>
&lt;main&gt;<br>
&nbsp;&nbsp;&lt;section class=&#8221;slot narrow&#8221; aria-label=&#8221;Narrow component&#8221;&gt;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&lt;article class=&#8221;device&#8221;&gt;&lt;h2&gt;Switch A&lt;/h2&gt;&lt;p&gt;Ready&lt;/p&gt;&lt;/article&gt;<br>
&nbsp;&nbsp;&lt;/section&gt;<br>
&nbsp;&nbsp;&lt;section class=&#8221;slot wide&#8221; aria-label=&#8221;Wide component&#8221;&gt;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&lt;article class=&#8221;device&#8221;&gt;&lt;h2&gt;Switch B&lt;/h2&gt;&lt;p&gt;Ready&lt;/p&gt;&lt;/article&gt;<br>
&nbsp;&nbsp;&lt;/section&gt;<br>
&lt;/main&gt;<br>
&lt;/html&gt;</p>



<p class="wp-block-paragraph">Open the file locally. At a 1000-pixel viewport, Switch A uses one column and Switch B uses two. Both share the same viewport, demonstrating that the parent’s width drives the different result. If the viewport becomes narrow enough that both wrappers are below the threshold, both use the base single-column layout.</p>



<h2 class="wp-block-heading">Container query units and fallbacks</h2>



<p class="wp-block-paragraph">The cqi unit represents one percent of the eligible query container’s inline size. The heading uses clamp to set minimum and maximum font sizes around a container-relative preferred value. The base declaration uses one column outside the query, so a browser that ignores the container rule still has a usable layout. The rem units remain relative to the root font size, as explained in <a href="https://bitcoinversus.tech/2026/11/19/oscss-003-css-units-responsive-sizing-em-rem-percentages-clamp/">responsive CSS units</a>. Consult <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type">MDN container-type</a> for containment details.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/gCNMyYr7F6w?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Google Developers: Container queries — Designing in the Browser. Historical introduction; consult current documentation for supported syntax. <a href="https://web.dev/shows/designing-in-the-browser/gCNMyYr7F6w?hl=en">Official episode page</a>. <a href="https://www.youtube.com/watch?v=gCNMyYr7F6w">Watch at source.</a></figcaption></figure>



<h2 class="wp-block-heading">Verification and troubleshooting</h2>



<p class="wp-block-paragraph">The sample passed five automated layout assertions in Chromium 144.0.7559.96: one column in the narrow container and two in the wide container at a 1000-pixel viewport; one column at 399 pixels; two columns at 400 pixels; and one column in the wide component after shrinking the viewport to 320 pixels. These results describe the local test, not every browser. Inspect the grid-template-columns computed value in DevTools, following <a href="https://developer.chrome.com/docs/devtools/css/container-queries/">Chrome’s debugging guide</a>. If the query does not activate, verify the container name, eligible ancestor and actual content-box width. Review <a href="https://bitcoinversus.tech/2026/11/08/oscss-002-css-cascade-specificity-layers-importance-inheritance/">the cascade</a> when other rules override a declaration.</p>



<h2 class="wp-block-heading">Exercises</h2>



<p class="wp-block-paragraph">1. Change the wide wrapper to 399 pixels and predict its layout. 2. Set it to 400 pixels and compare. 3. Remove the named containment declaration and explain the outcome. 4. Change the threshold to 600 pixels and predict both layouts at a wide viewport. 5. Explain why a viewport media query alone cannot distinguish two component widths on one page.</p>



<h2 class="wp-block-heading">Answer explanations</h2>



<p class="wp-block-paragraph">1. At 399 CSS pixels, the component keeps one column. The named container is below the 400-pixel minimum, so the two-column rule does not apply. 2. At 400 CSS pixels, the two-column rule applies. A minimum-width condition includes the threshold itself, not just values above it. 3. Without the named containment declaration, the rule cannot find an eligible named ancestor in the example. The component keeps its base single-column layout. 4. With a 600-pixel threshold, both components stay single-column. The wider wrapper is capped at 560 CSS pixels and the narrower one at 280, regardless of how far the viewport is widened. 5. A viewport media query sees the same page width for both components. A container query can distinguish them because it measures each component&#8217;s eligible ancestor.</p>



<h2 class="wp-block-heading">Elementary conclusion</h2>



<p class="wp-block-paragraph">A component can change its layout according to the space available inside its parent, rather than relying on the entire screen width. Combine container queries with <a href="https://bitcoinversus.tech/2026/11/29/oscss-005-css-grid-tracks-fractional-units-responsive-auto-placement/">CSS Grid</a> to build reusable components, and verify their behavior at the threshold and at narrow widths.</p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on the platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional 5,000-satoshi contribution QR" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Optional 5,000-satoshi contribution. Independently confirm the wallet address 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb and payment amount before sending.</figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. The media platform reports on financial subjects purely for informational purposes.</em></p>
