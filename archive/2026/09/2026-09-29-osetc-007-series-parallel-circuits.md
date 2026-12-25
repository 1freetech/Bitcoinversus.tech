---
post_id: 19514
title: "OSETC.007: Series and Parallel Circuits"
date: "2026-09-29T22:27:15"
modified: "2026-10-15T21:32:51"
permalink: "https://bitcoinversus.tech/2026/09/29/osetc-007-series-parallel-circuits/"
categories: [547916683, 2509703]
featured_media: 25750
status: "publish"
---

<p class="wp-block-paragraph"><strong>OSETC.007</strong> introduces two basic ways electrical components can be connected: <strong>series</strong> and <strong>parallel</strong>. The easiest difference to remember is the number of paths available for current.</p>
<h2 class="wp-block-heading">Series means one path</h2>
<p class="wp-block-paragraph">In a simple series circuit, components are connected one after another. Current has one path through the circuit. If that path opens, current stops through the series circuit.</p>
<p class="wp-block-paragraph">For resistors in series, total resistance is simple: <strong>R total = R1 + R2 + R3</strong>.</p>
<h2 class="wp-block-heading">Parallel means multiple paths</h2>
<p class="wp-block-paragraph">In a parallel circuit, branches provide more than one path for current. Components connected across the same two nodes have the same voltage across those nodes.</p>
<p class="wp-block-paragraph">Parallel paths also matter during meter testing. Fluke notes that other components connected in parallel can affect an in-circuit resistance reading, usually lowering the measured total resistance. <a href="https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-resistance">See Fluke’s resistance-measurement guide.</a></p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/8lMO7VAyEkY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Video reference: SparkFun demonstrates the basic difference between series and parallel circuits and shows how resistor connections change total resistance.</em></figcaption></figure>
<h2 class="wp-block-heading">Simple example</h2>
<p class="wp-block-paragraph">Put two 10 Ω resistors in series and their resistance adds: <strong>10 Ω + 10 Ω = 20 Ω</strong>.</p>
<p class="wp-block-paragraph">Put two equal 10 Ω resistors in parallel and the total resistance becomes <strong>5 Ω</strong>. At this stage, the important idea is simply that adding parallel paths can reduce total resistance.</p>
<h2 class="wp-block-heading">Quick practice</h2>
<ol class="wp-block-list"><li>Three resistors of 2 Ω, 3 Ω, and 5 Ω are in series. Total resistance = <strong>10 Ω</strong>.</li><li>A circuit has one continuous path. It is a <strong>series</strong> circuit.</li><li>A circuit has several branches across the same two nodes. It is a <strong>parallel</strong> circuit.</li><li>Before measuring resistance, de-energize the circuit and consider whether parallel paths could affect the reading.</li></ol>
<h2 class="wp-block-heading">OSETC takeaway</h2>
<p class="wp-block-paragraph">Remember: <strong>series = one path</strong> and <strong>parallel = multiple paths</strong>. Recognizing the circuit arrangement helps a technician understand measurements and find opens, branches, and unexpected resistance readings.</p>