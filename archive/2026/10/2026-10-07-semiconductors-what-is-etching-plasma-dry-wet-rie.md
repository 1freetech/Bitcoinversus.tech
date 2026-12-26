---
post_id: 21671
title: "Semiconductors: What Is Etching? How Chip Fabs Remove Material With Plasma"
date: 2026-10-07T20:30:13
modified: 2026-10-07T20:30:13
permalink: https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-etching-plasma-dry-wet-rie/
categories: [284207]
featured_media: 21669
status: publish
---

<p class="wp-block-paragraph"><strong>Semiconductor etching</strong> is the process of selectively removing material from a wafer to create the tiny holes, trenches, lines, contacts, gates, and other structures that eventually become a working chip. If <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-photoresist-photolithography-wafer/"><strong>photoresist</strong></a> tells the fab <em>where</em> a pattern should go, etching is one of the main processes that actually cuts that pattern into the material underneath.</p>



<p class="wp-block-paragraph">The easiest way to remember it is simple: <strong>deposition adds material; etching removes material.</strong> Modern semiconductor manufacturing repeats both operations many times across a <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-300mm-wafer-12-inch-silicon/"><strong>300 mm silicon wafer</strong></a> while lithography keeps telling the process tools exactly where each new structure belongs.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/1tW_ebhUeIA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Lam Research demonstrates its Sense.i plasma etch platform for advanced semiconductor manufacturing.</em></figcaption></figure>



<h2 class="wp-block-heading">Etching Turns a Lithography Pattern Into a Physical Structure</h2>



<p class="wp-block-paragraph">The patterning flow usually begins with a layer already present on the wafer: silicon, silicon dioxide, silicon nitride, a metal, or another semiconductor material. The wafer is coated with <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-photoresist-photolithography-wafer/"><strong>light-sensitive photoresist</strong></a>, exposed through a <a href="https://bitcoinversus.tech/2026/10/01/asml-tsmc-12-inch-photomasks-high-na-euv-half-field/"><strong>photomask or reticle</strong></a>, and developed so part of the underlying layer is protected while another part is left open.</p>



<p class="wp-block-paragraph">The etch tool then removes material from the unprotected regions. <a href="https://www.appliedmaterials.com/us/en/semiconductor/products/processes/etch.html"><strong>Applied Materials</strong></a> describes etching as the selective removal of material from the wafer surface so additional structures can be created or new materials can later be deposited.</p>



<p class="wp-block-paragraph">After the etch is complete, the temporary masking material can be stripped away. The wafer now contains a permanent physical feature that mirrors the pattern created by lithography.</p>



<h2 class="wp-block-heading">Wet Etching Uses Liquid Chemistry</h2>



<p class="wp-block-paragraph"><strong>Wet etching</strong> uses a liquid chemical solution that reacts with the target material. Depending on the chemistry, the liquid may attack silicon, oxide, metal, or another film while leaving neighboring materials relatively untouched.</p>



<p class="wp-block-paragraph">Wet etching can be highly selective, meaning the chemistry removes one material much faster than another. But it is often <strong>isotropic</strong>: the reaction can move sideways as well as downward. That makes wet processes useful for many cleaning and removal steps, but less ideal when a fab needs extremely vertical sidewalls.</p>



<p class="wp-block-paragraph"><a href="https://newsroom.lamresearch.com/etch-essentials-semiconductor-manufacturing"><strong>Lam Research</strong></a> explains that wet etching commonly relies on chemical reactions in liquid solutions and can have limited control over the final shape compared with advanced dry etch processes.</p>



<h2 class="wp-block-heading">Dry Etching Uses Gases and Plasma</h2>



<p class="wp-block-paragraph"><strong>Dry etching</strong> replaces the liquid bath with gases inside a low-pressure process chamber. In many advanced steps, radio-frequency energy turns those gases into <strong>plasma</strong>, a mixture containing charged ions, electrons, and highly reactive neutral species.</p>



<p class="wp-block-paragraph">The chemistry reacts with exposed material while electrically accelerated ions can strike the wafer in a controlled direction. That combination allows the process to remove material more vertically than a purely isotropic liquid reaction.</p>



<p class="wp-block-paragraph">Lam calls <strong>reactive ion etching</strong>, or <strong>RIE</strong>, a primary semiconductor etch technology. The company explains that charged ions activate the wafer surface and help form features ranging from transistor structures to deep, narrow holes used in memory and <a href="https://bitcoinversus.tech/2026/08/21/2d-vs-3d-semiconductor-packaging/"><strong>3D semiconductor packaging</strong></a>.</p>



<h2 class="wp-block-heading">Why Directionality Matters</h2>



<p class="wp-block-paragraph">Imagine trying to cut a narrow trench straight down through a material stack. If the etch also removes too much material sideways, the opening widens and the final dimensions no longer match the design.</p>



<p class="wp-block-paragraph">A directional, or <strong>anisotropic</strong>, etch removes material primarily downward. That makes it possible to create narrow trenches, contacts, vias, transistor features, and other structures with much straighter sidewalls.</p>



<p class="wp-block-paragraph">This becomes more important as chips move deeper into three-dimensional structures. FinFETs, gate-all-around transistors, stacked memory, and high-aspect-ratio vias require etch profiles that remain controlled from the top of a feature all the way to the bottom.</p>



<h2 class="wp-block-heading">What Does “High Aspect Ratio” Mean?</h2>



<p class="wp-block-paragraph"><strong>Aspect ratio</strong> compares the depth of a feature with its width. A shallow, wide opening has a low aspect ratio. A very deep, narrow hole has a high aspect ratio.</p>



<p class="wp-block-paragraph">High-aspect-ratio etching is especially important in stacked memory. As more memory layers are built vertically, the fab may need to etch very deep channels while keeping the opening narrow and the sidewalls consistent.</p>



<p class="wp-block-paragraph">That is one reason advanced memory manufacturing pushes etch equipment so hard: the process has to deliver reactive species and energetic ions to the bottom of an increasingly deep feature without destroying the material near the top.</p>



<h2 class="wp-block-heading">Conductor Etch and Dielectric Etch Remove Different Materials</h2>



<p class="wp-block-paragraph">Etch tools are often grouped by what they remove. <strong>Conductor etch</strong> shapes electrically active materials such as silicon and metals. <strong>Dielectric etch</strong> removes insulating films used to electrically separate conducting structures.</p>



<p class="wp-block-paragraph"><a href="https://www.appliedmaterials.com/us/en/semiconductor/products/shape.html"><strong>Applied Materials</strong></a> explains that conductor and dielectric etch both commonly use reactive-ion processes, but the required chemistry and ion energy differ because the materials have different atomic bonds and electrical properties.</p>



<p class="wp-block-paragraph">The same principle appears throughout advanced chipmaking: the fab is not just carving “silicon.” It is repeatedly switching among silicon, oxides, nitrides, metals, low-k dielectrics, hard masks, photoresists, and other engineered films.</p>



<h2 class="wp-block-heading">Selectivity Means Remove One Material Without Damaging Another</h2>



<p class="wp-block-paragraph">A good etch process does not simply remove material quickly. It removes the <em>right</em> material while preserving the layers next to it.</p>



<p class="wp-block-paragraph">This property is called <strong>selectivity</strong>. If an etch removes silicon dioxide 50 times faster than the underlying silicon, for example, the chemistry gives the process a useful stopping margin before the silicon is significantly attacked.</p>



<p class="wp-block-paragraph">As device structures become more complex, highly selective removal is increasingly important. Applied Materials describes selective removal as a way to remove target atoms while preserving neighboring materials, even in structures where there is not a direct line of sight.</p>



<h2 class="wp-block-heading">Atomic Layer Etching Pushes Removal Toward the Angstrom Scale</h2>



<p class="wp-block-paragraph">At leading-edge nodes, sometimes even a conventional plasma etch removes too much material at once. <strong>Atomic layer etching</strong>, or <strong>ALE</strong>, breaks material removal into highly controlled reaction cycles so only a few atomic layers can be removed at a time.</p>



<p class="wp-block-paragraph">Lam says advanced ALE processes are capable of removing only a few atomic layers per cycle. This is the subtractive counterpart to the <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-asm-ai-angstrom-atomic-precision/"><strong>angstrom-scale deposition</strong></a> technologies BitcoinVersus.Tech recently covered from ASM.</p>



<p class="wp-block-paragraph">One process adds an extremely controlled layer. The other removes an extremely controlled layer. Together they give chipmakers a way to shape devices that are becoming too small and three-dimensional for older bulk processing methods.</p>



<h2 class="wp-block-heading">Etching and EUV Lithography Work Together</h2>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2026/09/26/asml-high-na-euv-chip-production/"><strong>EUV and High-NA EUV lithography</strong></a> can project smaller and more precise patterns onto resist, but lithography alone does not create the final silicon structure. The image still has to be transferred through photoresist or a hard mask and then etched into the underlying film stack.</p>



<p class="wp-block-paragraph">That means the minimum feature a fab can manufacture depends on an entire patterning chain: the light source, optics, <a href="https://bitcoinversus.tech/2026/10/01/asml-tsmc-12-inch-photomasks-high-na-euv-half-field/"><strong>photomask</strong></a>, resist chemistry, overlay control, etch profile, deposition quality, metrology, and defect control all have to work together.</p>



<p class="wp-block-paragraph">A perfect lithography exposure followed by a poor etch can still produce a bad chip.</p>



<h2 class="wp-block-heading">Etch Errors Eventually Become Yield Problems</h2>



<p class="wp-block-paragraph">If the etch goes too deep, stops too early, widens a trench, leaves residue, damages a neighboring layer, or produces different results across the wafer, the electrical behavior of the finished device can change.</p>



<p class="wp-block-paragraph">Those process variations ultimately show up in <a href="https://bitcoinversus.tech/2026/10/06/semiconductors-what-is-wafer-yield-good-dies-chip-cost/"><strong>wafer yield</strong></a>. A die that contains an open circuit, short, malformed transistor, or defective interconnect may fail testing even if every other manufacturing step was successful.</p>



<p class="wp-block-paragraph">That is why modern etch tools tightly control gas flow, chamber pressure, RF power, ion energy, wafer temperature, endpoint detection, chamber cleanliness, and uniformity across the wafer.</p>



<h2 class="wp-block-heading">Etching Also Matters in Advanced Packaging</h2>



<p class="wp-block-paragraph">Etch is not limited to front-end transistor fabrication. Lam notes that deep etch processes can also form <strong>through-silicon vias</strong>, or TSVs, used to create vertical electrical connections in advanced packaging and stacked devices.</p>



<p class="wp-block-paragraph">That connects etching to the broader <a href="https://bitcoinversus.tech/2026/08/13/semiconductor-packaging-process/"><strong>semiconductor packaging flow</strong></a> and the shift toward <a href="https://bitcoinversus.tech/2026/08/21/2d-vs-3d-semiconductor-packaging/"><strong>2.5D and 3D packages</strong></a>, where multiple dies, interposers, and stacked memories communicate through increasingly dense vertical connections.</p>



<h2 class="wp-block-heading">The Simple Way to Remember It</h2>



<p class="wp-block-paragraph"><strong>Lithography draws the pattern. Photoresist protects the areas that should stay. Etching removes the exposed material.</strong></p>



<p class="wp-block-paragraph">Wet etching uses liquids. Dry etching uses gases and often plasma. Reactive-ion etching gives the process direction. Selective etching protects neighboring materials. Atomic layer etching pushes control toward only a few atomic layers at a time.</p>



<p class="wp-block-paragraph">On a modern <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-300mm-wafer-12-inch-silicon/"><strong>300 mm wafer</strong></a>, those removal steps happen again and again. Alongside lithography, <a href="https://bitcoinversus.tech/2026/10/07/semiconductors-what-is-photoresist-photolithography-wafer/"><strong>photoresist</strong></a>, deposition, cleaning, implantation, inspection, and packaging, etching is one of the core processes that turns a blank silicon disc into billions of microscopic working devices.</p>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">Actual etch chemistries, chamber conditions, plasma powers, pressures, temperatures, selectivities, and endpoint methods are process-specific and proprietary. This article explains the general semiconductor etch concepts rather than a fabrication recipe.</p>



<p class="wp-block-paragraph"><em>Featured image: UC Davis Center for Nano-MicroManufacturing cleanroom, including dry-etch equipment. Photo by UC Davis College of Engineering / Lucy Knowles, via Wikimedia Commons, CC BY 2.0; cropped to 1200×630 for BitcoinVersus.Tech.</em></p>



<p class="wp-block-paragraph">Support and donation options are available through BitcoinVersus.Tech.</p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. Content is provided for informational purposes.</p>
