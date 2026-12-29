---
title: "What a Milk Simulation Taught Me About Electrodynamics"
date: 2026-12-28
published: "2026-12-28T21:39:07"
modified: "2026-12-28T21:39:07"
wordpress_post_id: 63608
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/12/28/milk-coagulation-electrodynamics-course-project/"
featured_media_id: 63607
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">By Matthan Burton | Applied learning project</p>



<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph">“…the physicist plays a game in which the rules are provided by nature…”</p>
<cite>Paul A. M. Dirac, as quoted in the <a href="https://mathshistory.st-andrews.ac.uk/Biographies/Dirac/quotations/">MacTutor History of Mathematics archive</a>.</cite></blockquote>



<p class="wp-block-paragraph">One of the most enjoyable parts of studying physics is finding an unexpected connection between an ordinary observation and a mathematical idea. While working through the <a href="https://www.coursera.org/specializations/electrodynamics">Electrodynamics Specialization</a> offered by the Korea Advanced Institute of Science and Technology (KAIST) on Coursera, I chose a simple question about milk: why does vinegar make it clump, and what role does electric charge play in keeping its particles apart?</p>



<p class="wp-block-paragraph">Rather than presenting a sophisticated laboratory study, I used a browser-based particle simulator, Sandboxels, to construct a small demonstration. I submitted the project as coursework and passed the course. I share it here as an educational exercise, not as a novel scientific discovery or a validation of electrostatic theory.</p>



<h2 class="wp-block-heading">How the Project Helped Me Pass the Course</h2>



<p class="wp-block-paragraph">KAIST’s published applied-learning project description asks learners to connect equations and electrodynamic concepts to a topic of personal or professional interest and communicate that application in a short research paper. My approach was to connect electrostatic screening to the everyday phenomenon of milk coagulation, formulate expectations, create a control and three treatments, repeat each simulation and document the results alongside the limitations.</p>



<p class="wp-block-paragraph">The project demonstrated the reasoning that the assignment was designed to exercise: applying a mathematical principle, identifying measurable variables, comparing results systematically and distinguishing the behavior of a simplified model from the physics of real materials. The course pass is my reported academic outcome; it does not mean the simulator’s rules or my observations received independent scientific validation. I am not presenting a grade or instructor feedback that I have not supplied.</p>



<h2 class="wp-block-heading">Summary</h2>



<p class="wp-block-paragraph">In a simulated milk experiment, vinegar formed curds and salt did not. Stirring determined how far the reaction went: with the larger vinegar dose, the share of milk converted into curds rose from 5.0% without stirring to 25.0% with stirring. The simulator follows fixed reaction rules, so these results illustrate acid coagulation and the importance of mixing; they do not test the electrostatic theory behind it.</p>



<h2 class="wp-block-heading">Background: Electric Charge and Colloidal Stability</h2>



<p class="wp-block-paragraph">Particles in a colloid can stay dispersed when repulsive interactions outweigh their attraction. Each charged particle gathers a cloud of oppositely charged ions, and this cloud limits how far its electrical influence reaches. For small potentials in a simplified, symmetric electrolyte, combining Poisson’s equation with the Boltzmann distribution gives an exponentially decaying potential at distance <em>x</em> from the surface, as discussed in <a href="https://www.feynmanlectures.caltech.edu/II_07.html">The Feynman Lectures on Physics, Volume II, Section 7–4</a>.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1600" height="656" data-attachment-id="63604" data-permalink="https://bitcoinversus.tech/debye-length-equation/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?fit=1600%2C656&amp;ssl=1" data-orig-size="1600,656" data-comments-opened="1" data-image-title="Debye Length — Electrostatic Screening" data-image-description="" data-image-caption="&lt;p&gt;Equation 1. The linearized screening potential and Debye length; source: The Feynman Lectures on Physics, Vol. II, §7–4.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?fit=1024%2C420&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=1600%2C656&#038;ssl=1" alt="Potential phi(x) equals A times e to the negative x over D. Debye length D equals the square root of epsilon k T divided by 2 n zero q squared." class="wp-image-63604" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?w=1600&amp;ssl=1 1600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=300%2C123&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=1024%2C420&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=125%2C51&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=768%2C315&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=1536%2C630&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/debye-length-equation.webp?resize=1320%2C541&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Equation 1. Linearized electrostatic screening. Source: The Feynman Lectures on Physics, Vol. II, §7–4.</em></figcaption></figure>



<p class="wp-block-paragraph">Here, D is the Debye length, ε the permittivity of the liquid, k Boltzmann’s constant, T the absolute temperature, n<sub>0</sub> the bulk number density of each ionic species in the symmetric electrolyte and q the magnitude of the ion charge. A is the surface potential in this idealized expression. The potential falls to approximately 37% of its previous value over each additional Debye length.</p>



<p class="wp-block-paragraph">Two changes can therefore promote aggregation, although real milk is more complex than this simplified electrostatic model:</p>



<ul class="wp-block-list">

<li><strong>Reducing the surface charge:</strong> Adding acid lowers the pH. Casein approaches its isoelectric point near pH 4.6, reducing electrostatic stabilization and facilitating coagulation.</li>


<li><strong>Shortening the Debye length:</strong> Adding salt raises ionic concentration and screens electrostatic repulsion over a shorter distance. Milk is a particularly complex colloid because casein micelles also have a protruding protein layer that provides steric stabilization; salt alone does not necessarily produce coagulation.</li>

</ul>



<h2 class="wp-block-heading">Method</h2>



<p class="wp-block-paragraph">The experiment was modeled in <a href="https://sandboxels.r74n.com/">Sandboxels v1.16.1</a> (R74n), a browser-based particle simulator. Four virtual glass cups each contained 600 milk pixels:</p>



<ul class="wp-block-list">

<li><strong>Control:</strong> Milk only.</li>


<li><strong>A little vinegar:</strong> 25 vinegar pixels, approximately 4% relative to the quantity of milk.</li>


<li><strong>More vinegar:</strong> 150 vinegar pixels, 25% relative to the quantity of milk.</li>


<li><strong>Salt:</strong> 25 salt pixels, approximately 4% relative to the quantity of milk.</li>

</ul>



<p class="wp-block-paragraph">A script ran each setup five times without stirring and five times with stirring, for 40 runs in total. Each run lasted 1,800 game steps, or about 60 seconds of simulated game time. Stirred cups were shuffled every 10 steps for the first 300 steps. The measured outcome was the share of the original milk pixels converted into curds, which the game labels “cheese.”</p>



<h2 class="wp-block-heading">Results</h2>



<p class="wp-block-paragraph">Only vinegar produced curds. All five runs of each of the eight treatment-and-stirring conditions gave the same result. At the larger dose, stirring increased the measured yield by 20 percentage points, or fivefold.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1490" height="848" data-attachment-id="63601" data-permalink="https://bitcoinversus.tech/vinegar-curd-simulation/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?fit=1490%2C848&amp;ssl=1" data-orig-size="1490,848" data-comments-opened="1" data-image-title="Milk and Vinegar Simulation — Sandboxels" data-image-description="" data-image-caption="&lt;p&gt;Figure 1. Four simulated milk samples without stirring (top) and with stirring (bottom). Screenshots: Sandboxels v1.16.1 by R74n, with attribution under the R74n Content License.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?fit=1024%2C583&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=1490%2C848&#038;ssl=1" alt="Eight screenshots showing control, 25 vinegar pixels, 150 vinegar pixels, and salt, in unstirred and stirred conditions. Results are labeled 0, 4.2, 5.0, 0 and 0, 4.2, 25.0, 0 percent." class="wp-image-63601" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?w=1490&amp;ssl=1 1490w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=300%2C171&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=1024%2C583&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=125%2C71&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=768%2C437&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/vinegar-curd-simulation.png?resize=1320%2C751&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Figure 1. Four cups at the end of a run, without stirring (top) and with stirring (bottom). Screenshots from Sandboxels v1.16.1 by R74n, reproduced with credit under the <a href="https://github.com/R74nCom/sandboxels/blob/main/license.txt">R74n Content License</a>.</em></figcaption></figure>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1600" height="960" data-attachment-id="63605" data-permalink="https://bitcoinversus.tech/milk-coagulation-smartchart/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?fit=1600%2C960&amp;ssl=1" data-orig-size="1600,960" data-comments-opened="1" data-image-title="Milk Coagulation — SmartChart" data-image-description="" data-image-caption="&lt;p&gt;SmartChart: fraction of simulated milk pixels converted to curds, comparing unstirred and stirred runs.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?fit=1024%2C614&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=1600%2C960&#038;ssl=1" alt="Grouped bars show milk only zero percent, small vinegar 4.2 percent both, large vinegar 5 percent unstirred and 25 percent stirred, and salt zero both." class="wp-image-63605" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?w=1600&amp;ssl=1 1600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=1024%2C614&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=768%2C461&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=1536%2C922&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/12/milk-coagulation-smartchart.webp?resize=1320%2C792&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>SmartChart 1. The larger vinegar dose yielded five times as many curd pixels when stirred. Data are simulation outputs, not physical measurements.</em></figcaption></figure>



<p class="wp-block-paragraph">Without stirring, six times more vinegar increased the yield only from 4.2% to 5.0%. A simulated curd layer formed at the surface, separating the remaining vinegar from the milk. Stirring dispersed that barrier, allowing the entire larger vinegar dose to react within the modeled conditions.</p>



<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Simulated cup</th><th>Curds, not stirred (% of milk)</th><th>Curds, stirred (% of milk)</th></tr></thead><tbody><tr><td>Control</td><td>0%</td><td>0%</td></tr><tr><td>A little vinegar</td><td>4.2%</td><td>4.2%</td></tr><tr><td>More vinegar</td><td>5.0%</td><td>25.0%</td></tr><tr><td>Salt</td><td>0%</td><td>0%</td></tr></tbody></table><figcaption class="wp-element-caption"><em>Table 1. Reported share of 600 milk pixels converted into curds; five runs per condition produced identical outcomes.</em></figcaption></figure>



<h2 class="wp-block-heading">The Results in Plain Words</h2>



<ul class="wp-block-list">

<li><strong>Why milk stays smooth:</strong> Its microscopic protein particles repel one another, somewhat like magnets with matching poles facing each other. A protein layer also helps keep the particles dispersed.</li>


<li><strong>Why more vinegar barely helped at first:</strong> The first curds formed a lid, and the leftover vinegar remained above it. Stirring broke up the barrier.</li>


<li><strong>Why every run matched:</strong> The game follows a preset reaction recipe: vinegar plus milk produces cheese. It represents what happens, but does not calculate why.</li>

</ul>



<h2 class="wp-block-heading">Clumping Is Not the Same as Expiring</h2>



<p class="wp-block-paragraph">Electric charge helps keep milk smooth, but it does not keep milk fresh. Milk spoils primarily through microbial growth and biochemical changes; some bacterial spores survive pasteurization. <a href="https://www.news.cornell.edu/stories/2012/07/scientists-find-new-culprits-spoil-milk">Cornell University’s dairy research</a> describes bacterial contributors to spoilage. Keeping milk cold slows the growth of many microorganisms.</p>



<p class="wp-block-paragraph">The two ideas do connect. Some bacteria produce lactic acid, reducing charge-related stability much as vinegar does, so spoiled milk may become lumpy. The lumps are a symptom, not the underlying cause of spoilage. Milk can also spoil while it still appears smooth.</p>



<p class="wp-block-paragraph">This experiment did not measure shelf life. The runs included no bacteria, and each lasted only about 60 seconds of game time.</p>



<h2 class="wp-block-heading">Limitations</h2>



<p class="wp-block-paragraph">The game applies a fixed rule in which one vinegar pixel converts one milk pixel to curd. It does not calculate electric charge, pH or the Debye length. It also has no reaction rule for salt and milk, so the salt result reflects the game design and is not evidence about real milk.</p>



<p class="wp-block-paragraph">The results illustrate the acid-coagulation reaction rule and the significance of mixing within this model, but do not test electrostatic theory. Five identical runs indicate reproducibility within these particular scripted conditions, not physical accuracy. A kitchen experiment with corresponding controls, measured acid and salt concentrations, and pH measurements could test the real-world behavior; a physics-based simulation that calculates interparticle forces could more directly explore the electrostatic mechanism.</p>



<h2 class="wp-block-heading">Conclusion</h2>



<p class="wp-block-paragraph">What made this project rewarding was not the complexity of the simulator, but the opportunity to approach a familiar phenomenon with a new scientific perspective. A glass of milk became a starting point for discussing electric fields, screening, colloidal stability, experimental controls and the limits of a computational model. Completing the coursework was encouraging, but there is still much more to learn. I am grateful to the KAIST course team and the creators of the educational resources that made this small exercise possible.</p>



<h2 class="wp-block-heading">Credits and Sources</h2>



<p class="wp-block-paragraph">The simulation runs were scripted, and the original report was drafted, with assistance from Claude, an AI assistant. The original simulated results and screenshots are retained. The cover is an AI-generated illustration, not a photograph of an actual experiment. A separate chart and equation graphic were prepared for this publication.</p>



<ul class="wp-block-list">

<li>KAIST. <a href="https://www.coursera.org/specializations/electrodynamics">Electrodynamics Specialization</a> (Coursera), applied learning project description.</li>


<li>Paul A. M. Dirac. <a href="https://mathshistory.st-andrews.ac.uk/Biographies/Dirac/quotations/">Quotations by Paul Dirac</a>, MacTutor History of Mathematics archive.</li>


<li>R74n. <a href="https://sandboxels.r74n.com/">Sandboxels</a>, v1.16.1. Screenshots used with credit under the <a href="https://github.com/R74nCom/sandboxels/blob/main/license.txt">R74n Content License</a>.</li>


<li>Feynman, R. P., Leighton, R. B., and Sands, M. <a href="https://www.feynmanlectures.caltech.edu/II_07.html">The Feynman Lectures on Physics, Volume II, Chapter 7</a>.</li>


<li><a href="https://arxiv.org/pdf/1703.08555">Montecarlo simulation study of acid coagulation in casein suspensions</a>. arXiv:1703.08555.</li>


<li>University of Guelph. <a href="https://books.lib.uoguelph.ca/dairyscienceandtechnologyebook/chapter/milk-proteins-caseins-casein-micelles-whey-proteins-enzymes/">Dairy Science and Technology eBook: Milk Proteins—Caseins; Casein Micelles; Whey Proteins; Enzymes</a>.</li>


<li>Cornell University. <a href="https://www.news.cornell.edu/stories/2012/07/scientists-find-new-culprits-spoil-milk">Dairy researchers identify bacterial spoilers in milk</a> (2012).</li>

</ul>
