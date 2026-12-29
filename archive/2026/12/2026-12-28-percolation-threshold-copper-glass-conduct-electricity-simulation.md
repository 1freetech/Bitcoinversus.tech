---
title: "The Tipping Point: How Much Metal Makes Glass Conduct Electricity?"
date: 2026-12-28
published: "2026-12-28T21:36:32"
modified: "2026-12-28T21:37:05"
wordpress_post_id: 63603
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/12/28/percolation-threshold-copper-glass-conduct-electricity-simulation/"
featured_media_id: 63602
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Picture crossing a river on stepping stones. With only a few stones in place, the far bank is out of reach. Add more, and it is still out of reach, until one last stone completes a path and the crossing becomes possible. Electricity behaves in much the same way inside a mixture of metal and insulator. The metal particles are the stones, and the current is the traveler. Physicists call this tipping point the percolation threshold.</p>



<p class="wp-block-paragraph">The threshold matters well beyond theory. Engineers rely on it when they blend conductive particles into plastics, which become conductive once the filler reaches a <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11397789">critical concentration</a>. To see the effect directly, we ran a simple simulation of copper mixed into glass. The tipping point, where half of the test blocks conducted, came at 59.4% copper. Percolation theory puts it at about 59.3%.</p>



<h2 class="wp-block-heading">A random mix of copper and glass</h2>



<p class="wp-block-paragraph">The experiment used <a href="https://sandboxels.r74n.com/">Sandboxels</a>, a browser-based particle simulator by R74n. Each test block measured 36 by 36 pixels, and every pixel was randomly assigned to be copper or glass. A column of batteries ran along the left edge. A block counted as conducting if electric charge reached the right edge within 200 simulation steps.</p>



<p class="wp-block-paragraph">A script tested 963 blocks in random order at 14 copper levels, from 40% to 80%. We had planned 1,400 blocks and stopped early because of the run time. As a cross-check, a separate path-tracing routine looked for an unbroken copper route through every block.</p>



<h2 class="wp-block-heading">The switch is sudden</h2>



<p class="wp-block-paragraph">No block conducted at 50% copper or below. Every block conducted at 66% or above. The entire change from insulator to conductor happened in the narrow band between them.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="640" data-attachment-id="63600" data-permalink="https://bitcoinversus.tech/copper-glass-percolation-results/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?fit=1200%2C640&amp;ssl=1" data-orig-size="1200,640" data-comments-opened="1" data-image-title="Copper and glass percolation results" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?fit=1024%2C546&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?resize=1200%2C640&#038;ssl=1" alt="Chart of the share of simulated blocks that electricity crossed. It rises from 0 percent at 50 percent copper to 100 percent at 66 percent copper, passing the halfway point at 59.4 percent, next to a theoretical value of 59.3 percent." class="wp-image-63600" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?resize=300%2C160&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?resize=1024%2C546&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?resize=125%2C67&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/copper-glass-percolation-results.webp?resize=768%2C410&amp;ssl=1 768w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Share of simulated blocks that electricity crossed at each copper level. Dots are results from 963 blocks, and the line is a fitted curve. Original BitcoinVersus.tech chart based on simulations in Sandboxels v1.16.1 by R74n.</em></figcaption></figure>



<p class="wp-block-paragraph">A fitted curve puts the halfway point at 59.4% copper, with a 95% range of 59.0% to 59.8%. The accepted threshold for a square grid, where current moves only between side-by-side neighbors, is <a href="https://arxiv.org/pdf/1103.3243">about 59.27%</a>. The path-tracing check agreed with the simulation on all 963 blocks.</p>



<h2 class="wp-block-heading">Why the match matters</h2>



<p class="wp-block-paragraph">The simulator has no built-in rule that sets a 59% threshold. Its electrical rules cover only how charge passes from one pixel to the next. The tipping point emerges from the random arrangement of the copper, as percolation theory predicts. The comparison also gave the experiment a real chance to fail. A result of 50% or 70% would have shown that the simulation and the theory disagreed.</p>



<h2 class="wp-block-heading">What the result does not show</h2>



<p class="wp-block-paragraph">The 59% figure applies to a flat, square grid of idealized particles. It is not a recipe for mixing real copper and glass. In three dimensions, current has <a href="https://www.ocw.mit.edu/courses/10-626-electrochemical-energy-systems-spring-2014/4de0d8a281b0e24b8da33f99eba89f9d_MIT10_626S14_S11lec32.pdf">more ways around an obstacle</a>, so a connected path can form with less metal. The structure and shape of the conductive particles also shift the threshold in real composites.</p>



<p class="wp-block-paragraph">Simulation remains a practical tool in this field. Researchers use <a href="https://mdpi.com/2073-4360/16/4/545/htm">Monte Carlo models</a>, which also rely on repeated random trials, to estimate percolation thresholds in carbon-filled polymers. Mixing in metal is not the only route, either. Cornell engineers recently made a near-insulator conduct by <a href="https://bitcoinversus.tech/2026/11/22/cornell-7ev-bandgap-alphafet-oxide-transistor-2026/">adding silicon atoms during crystal growth</a>.</p>



<h2 class="wp-block-heading">Try it yourself</h2>



<p class="wp-block-paragraph">The setup is easy to repeat. Open Sandboxels, fill a square with a random mix of copper and glass, place batteries along one side and watch where the yellow charge travels. Start near 50% copper, then try 70%. The difference is hard to miss.</p>



<h2 class="wp-block-heading">Further Reading</h2>



<ul class="wp-block-list">
<li>Robert M. Ziff, <a href="https://arxiv.org/pdf/1103.3243">Results for a critical threshold, the correction-to-scaling exponent and susceptibility amplitude ratio for 2d percolation</a>, arXiv:1103.3243</li>



<li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11397789">A Review of the Establishment of Effective Conductive Pathways of Conductive Polymer Composites and Advances in Electromagnetic Shielding</a>, Polymers, 2024</li>



<li><a href="https://mdpi.com/2073-4360/16/4/545/htm">Advances in Monte Carlo Method for Simulating the Electrical Percolation Behavior of Conductive Polymer Composites with a Carbon-Based Filling</a>, Polymers, 2024</li>



<li><a href="https://www.ocw.mit.edu/courses/10-626-electrochemical-energy-systems-spring-2014/4de0d8a281b0e24b8da33f99eba89f9d_MIT10_626S14_S11lec32.pdf">Lecture 32: Percolation</a>, MIT OpenCourseWare</li>
</ul>
