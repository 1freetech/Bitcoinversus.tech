---
title: "OSCSS.004: CSS Flexbox — Main and Cross Axes, Alignment, Wrapping and Flexible Sizing"
date: 2026-11-29
published: "2026-11-29T14:56:24"
modified: "2026-12-12T17:20:11"
wordpress_post_id: 37309
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/oscss-004-css-flexbox-main-cross-axes-alignment-wrapping-flexible-sizing/"
featured_media_id: 52022
categories: [44329,5812,2509703,6]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">CSS (Cascading Style Sheets) Flexbox distributes available space between elements along one primary dimension, called the main axis. The cross axis is perpendicular to it. Following <a href="https://bitcoinversus.tech/2026/11/19/oscss-003-css-units-responsive-sizing-em-rem-percentages-clamp/">OSCSS.003 on responsive units</a>, learners now apply sizing rules to navigation, toolbars and adaptive layouts. Prerequisites: basic HTML structure, <a href="https://bitcoinversus.tech/2026/11/05/oscss-001-css-selectors-types-classes-ids-attributes-relationships/">CSS selectors</a> and the CSS cascade. A browser, plain-text editor and developer tools are sufficient; no installation or production-site edits are required.</p>


<p class="wp-block-paragraph"><em>Cover: Original AI-generated BitcoinVersus.tech editorial illustration of a CSS Flexbox development workspace; not a photograph of the lesson experiment.</em></p>




<h2 class="wp-block-heading">Learning objectives</h2>



<p class="wp-block-paragraph">By completion, learners can: (1) distinguish flex containers, direct flex items and main/cross axes; (2) control alignment, gaps and wrapping; (3) calculate proportional growth and shrinking; (4) implement a responsive component and diagnose overflow without disrupting keyboard navigation.</p>



<h2 class="wp-block-heading">1. Containers and axes</h2>



<p class="wp-block-paragraph">Setting <code>display: flex;</code> on a parent establishes a flex formatting context for its direct, in-flow children. Descendants do not automatically become flex items. In the normal horizontal writing mode, <code>flex-direction: row;</code> arranges items along the horizontal inline axis; <code>column</code> changes the main axis to vertical. The cross axis is perpendicular to the main axis. Writing direction affects which edge is considered the start. Unlike CSS Grid, Flexbox handles one primary dimension at a time, even when items wrap.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/u044iM9xsWU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Kevin Powell: Learn flexbox the easy way. <a href="https://www.youtube.com/watch?v=u044iM9xsWU">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">2. Alignment, spacing and wrapping</h2>



<p class="wp-block-paragraph"><code>justify-content: space-between;</code> distributes remaining space along the main axis. <code>align-items: center;</code> centers items on the cross axis; the default stretch behavior generally fills the available cross-axis size when that size is automatic. <code>align-self</code> can override alignment for one item. <code>gap: 16px;</code> creates consistent internal spacing without adding outer margins. The default <code>flex-wrap: nowrap;</code> keeps items on one line; <code>flex-wrap: wrap;</code> permits new lines. <code>align-content</code> distributes flex lines when wrapping is enabled and extra cross-axis space exists. After changing the direction to column, remember that justification follows the vertical main axis rather than the horizontal screen edge.</p>



<h2 class="wp-block-heading">3. Growth, shrinkage and basis</h2>



<p class="wp-block-paragraph">The shorthand <code>flex: 1 1 160px;</code> sets the grow factor, shrink factor and basis respectively. Basis supplies a starting main-axis size before free space distribution. Grow factors determine shares of positive free space; they do not necessarily define ratios of total widths. Shrink factors are weighted by base sizes. Minimum and maximum size constraints can change the final distribution.</p>



<p class="wp-block-paragraph">Example: an 800 px row contains three items with 160 px bases and two 16 px gaps. Free space = 800 − 480 − 32 = 288 px. Grow factors of 1, 2 and 1 allocate 72, 144 and 72 px. Final widths are 232, 304 and 232 px, assuming no padding, borders or limiting constraints.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="630" data-attachment-id="37307" data-permalink="https://bitcoinversus.tech/oscss-004-flexbox-growth-ratios-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?fit=1200%2C630&amp;ssl=1" data-orig-size="1200,630" data-comments-opened="1" data-image-title="OSCSS.004 — CSS Flexbox growth distribution" data-image-description="" data-image-caption="&lt;p&gt;Original instructional diagram: growth shares of 72, 144 and 72 pixels. Example assumes 288 pixels of remaining space.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?fit=1024%2C538&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?resize=1200%2C630&#038;ssl=1" alt="Final item sizes 232, 304 and 232 pixels after distributing positive free space" class="wp-image-37307" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?resize=768%2C403&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscss-004-flexbox-growth-ratios-original.png?resize=1024%2C538&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Original instructional chart showing the 160 px bases and proportional growth shares.</figcaption></figure>



<p class="wp-block-paragraph">For shrinkage, suppose two items have bases of 200 px and 100 px with equal shrink factors of 1. A 240 px container without gaps leaves a 60 px deficit. The scaled weights are 200 and 100, so the items lose 40 and 20 px respectively, resulting in 160 and 80 px if minimum sizes permit. See <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Controlling_flex_item_ratios">MDN&#8217;s flex sizing reference</a> for the underlying rules.</p>



<h2 class="wp-block-heading">4. Practical browser lab: responsive resource list</h2>



<p class="wp-block-paragraph">Create a local HTML file containing a parent element with class <code>resources</code> and three child elements with class <code>resource</code>. Give each child a heading and a short description. Add a style element in the document head. For the parent, enter <code>.resources { display: flex; flex-wrap: wrap; gap: 16px; align-items: stretch; }</code>. For the children, enter <code>.resource { flex: 1 1 160px; min-width: 0; overflow-wrap: anywhere; }</code>. Open the file in a browser and resize the viewport. The items should share available width and wrap when their combined bases and gaps no longer fit. Change the second child&#8217;s growth factor to 2 using <code>.resource:nth-child(2) { flex-grow: 2; }</code> and inspect the resulting widths. Growth is recalculated independently on each flex line.</p>



<p class="wp-block-paragraph">Use the browser&#8217;s flex inspector to check computed sizes. If long text causes overflow, confirm that the item&#8217;s automatic minimum size is not preventing shrinkage, then test <code>min-width: 0</code> in a row layout and appropriate text wrapping. Use responsive image techniques from <a href="https://bitcoinversus.tech/2026/11/29/oshtml-007-responsive-images-srcset-sizes-picture-accessible-image-selection/">OSHTML.007</a> when adding images. Keep reading and keyboard focus order consistent with the HTML source; do not use <code>order</code> or reversed directions to repair incorrect semantic ordering.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Ns12ALe8aqI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Kevin Powell: How to take control of Flexbox. <a href="https://www.youtube.com/watch?v=Ns12ALe8aqI">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">Practice and answer key</h2>



<p class="wp-block-paragraph">Exercise 1: In a column-direction container, which property centers items horizontally? Answer: <code>align-items: center</code> in the assumed horizontal writing mode. Column layout makes the main axis vertical and the cross axis horizontal; align-items controls the cross axis.</p>



<p class="wp-block-paragraph">Exercise 2: Two 100 px items have grow factors 1 and 3. A 420 px row has one 20 px gap. Find final widths. Answer: Subtract the two 100 px bases and one 20 px gap from 420 px, leaving 200 px. Split that surplus in the ratio 1:3: the items gain 50 and 150 px and finish at 150 and 250 px.</p>



<p class="wp-block-paragraph">Exercise 3: Explain why a long URL may overflow a shrinking item and propose a correction. Answer: the automatic minimum size can constrain shrinking; inspect the computed width, allow a zero minimum where appropriate and permit long text to wrap. These are separate checks: the item must be able to shrink, and the long string must be able to break across lines.</p>



<p class="wp-block-paragraph">Exercise 4: Verify that resizing the local resource list preserves visual usability and keyboard navigation. Answer: items wrap without horizontal scrolling; headings and links remain readable, and keyboard focus follows source order. Resize the viewport and use Tab to confirm the visual layout has not hidden a focusable item or made the reading sequence confusing. Review the <a href="https://bitcoinversus.tech/2026/11/08/oscss-002-css-cascade-specificity-layers-importance-inheritance/">CSS cascade lesson</a> if declarations are unexpectedly overridden. Further reading: <a href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Flexbox">MDN Flexbox tutorial</a>.</p>
