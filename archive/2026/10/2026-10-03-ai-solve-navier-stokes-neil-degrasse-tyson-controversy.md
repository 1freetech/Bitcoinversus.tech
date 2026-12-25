---
post_id: 20353
title: "Did AI Solve Navier-Stokes? Neil deGrasse Tyson Explains the Controversy"
date: 2026-10-03T22:34:22
modified: 2026-10-03T22:34:22
permalink: https://bitcoinversus.tech/2026/10/03/ai-solve-navier-stokes-neil-degrasse-tyson-controversy/
categories: [12374]
featured_media: 20350
status: publish
---


<p class="wp-block-paragraph">OpenAI says an internal AI system has produced a proof resolving the Navier–Stokes existence and smoothness problem, one of mathematics’ most famous open questions. But the more interesting question now is not simply whether a proof checker accepts the argument. It is whether mathematicians and physicists can understand what the proof is actually telling them about fluid motion.</p>



<p class="wp-block-paragraph">That distinction is at the center of a new StarTalk discussion in which Neil deGrasse Tyson and astrophysicist Mordecai-Mark Mac Low break down what the Navier–Stokes equations describe, why turbulence makes the mathematics so difficult, what OpenAI claims to have shown, and what a machine-generated proof can still be missing even if the formal logic survives scrutiny.</p>



<h2 class="wp-block-heading">What are the Navier–Stokes equations?</h2>



<p class="wp-block-paragraph">Navier–Stokes is not one mysterious equation that scientists have been unable to use. Engineers and physicists use versions of the equations constantly to model how fluids move. Air around an aircraft, water through a pipe, weather systems, blood flow, ocean currents, smoke, and many forms of astrophysical gas dynamics all depend on the same basic idea: conserve mass and momentum while accounting for pressure, viscosity, and motion.</p>



<p class="wp-block-paragraph">The unresolved mathematical question is narrower and deeper. If a three-dimensional incompressible fluid begins with smooth, physically reasonable conditions, must the mathematical solution remain smooth forever, or can the equations generate a singularity in finite time?</p>



<p class="wp-block-paragraph">A singularity is where the mathematical description stops behaving normally. In the construction OpenAI announced, velocity becomes unbounded even though the total energy remains finite. That would mean the continuum model itself has reached a limit rather than implying that real water or air literally accelerates to infinite speed.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/s7KhLuc3Mck?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Neil deGrasse Tyson and astrophysicist Mordecai-Mark Mac Low explain the Navier–Stokes problem, OpenAI’s claimed solution, and why human understanding still matters.</em></figcaption></figure>



<h2 class="wp-block-heading">What OpenAI says the AI actually proved</h2>



<p class="wp-block-paragraph">OpenAI announced its result September 8. According to the company, a coordinated system involving roughly 10,000 concurrent AI agents found an analytical construction in which an initially smooth fluid develops a finite-time singularity while being acted on by a smooth external force. OpenAI says the result establishes the breakdown side of the official Millennium formulation.</p>



<p class="wp-block-paragraph">The company summarized the result in a directly relevant <a href="https://twitter.com/OpenAI/status/2097374640582668336">X post</a>, saying its internal system had produced a solution to the Navier–Stokes Millennium Prize Problem and that the proof was also formalized in Lean.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">We’re sharing a solution to the Navier-Stokes Millennium Prize Problem, one of the deepest problems at the frontier of mathematics.<br><br>The proof was produced by a group of agents, using an OpenAI next-generation model significantly more capable than GPT-6 Astra.<br><br>The problem… <a href="https://t.co/8zol3BPTL4">pic.twitter.com/8zol3BPTL4</a></p>&mdash; OpenAI (@OpenAI) <a href="https://x.com/OpenAI/status/2097374640582668336?ref_src=twsrc%5Etfw">September 8, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>OpenAI announces its claimed Navier–Stokes resolution and says the proof was produced by a coordinated group of AI agents.</em></figcaption></figure>



<p class="wp-block-paragraph">This is substantially more serious than an AI chatbot proposing a clever-looking derivation. The proof was converted into a formal system that can mechanically check logical steps. But formal verification and mathematical understanding are not identical.</p>



<h2 class="wp-block-heading">Clay says “apparently settled”—not finished</h2>



<p class="wp-block-paragraph">The <a href="https://www.claymath.org/news/navier-stokes-announcement/">Clay Mathematics Institute</a>, which created the Millennium Problems, issued an unusually positive statement three days after OpenAI’s announcement. Clay said the Navier–Stokes problem had “apparently been settled,” while emphasizing that its evaluation process is deliberately unhurried and that the mathematical community still needs to analyze and interrogate the work.</p>



<p class="wp-block-paragraph">Clay’s current Navier–Stokes problem page still labels the problem <strong>Active</strong>. That is why “AI solved Navier–Stokes” is simultaneously understandable shorthand and still too absolute as a final historical verdict.</p>



<p class="wp-block-paragraph"><a href="https://www.sciencenews.org/article/ai-math-puzzle-navier-stokes-openai">Science News</a> similarly described the result as appearing to solve the problem while noting the controversy and the need for expert scrutiny. The important point is that serious mathematical institutions are treating the work as potentially historic, not dismissing it as a hallucination, while formal recognition remains a separate process.</p>



<h2 class="wp-block-heading">What Tyson and Mac Low say is missing</h2>



<p class="wp-block-paragraph">StarTalk’s most useful contribution is explaining why a formally correct proof can still leave scientists unsatisfied. Mathematics is not only a certificate that a conclusion follows from a set of assumptions. A great proof often exposes a mechanism: why something happens, which structures matter, which ideas generalize, and what another researcher should try next.</p>



<p class="wp-block-paragraph">Mac Low’s concern is especially relevant because fluid dynamics is not merely abstract mathematics. Navier–Stokes is a continuum model. Real fluids are made of particles. If the equations produce a singularity, the physical interpretation may be that the continuum approximation has been pushed beyond the scale where it remains the right description. At smaller scales, kinetic descriptions such as the Boltzmann equation become more fundamental.</p>



<p class="wp-block-paragraph">So the result does not mean engineers suddenly need to stop using Navier–Stokes. It means there may exist mathematically valid conditions under which the smooth continuum description can break down.</p>



<h2 class="wp-block-heading">The controversy is also about how AI does science</h2>



<p class="wp-block-paragraph">The proof arrived amid a dispute over nearby unpublished work by mathematicians Levent Alpöge and Tristan Buckmaster. OpenAI says an internal investigation found that Buckmaster’s earlier Codex prompts could not have influenced the model and that the relevant proofs differ. The broader concern is larger than one priority dispute: researchers now have to decide how unpublished scientific work, AI tools, provenance, credit, and machine-generated discovery should interact.</p>



<p class="wp-block-paragraph">BitcoinVersus has been following that transition across technical fields. <a href="https://bitcoinversus.tech/2026/09/30/openai-synopsys-gpt-synopsys-ai-chip-design/">OpenAI and Synopsys are using AI inside chip-design workflows</a>, <a href="https://bitcoinversus.tech/2026/09/29/openai-launches-dots-always-on-ai-agents-that-work-across-apps/">OpenAI’s Dots push agents toward persistent multi-step work</a>, and <a href="https://bitcoinversus.tech/2026/10/03/d-wave-gate-model-quantum-simulator-error-aware-developers/">D-Wave is exposing error-aware quantum simulation to developers</a>. The common thread is that advanced computation is increasingly moving from answering questions to participating directly in the research process.</p>



<h2 class="wp-block-heading">The real milestone may be bigger than one equation</h2>



<p class="wp-block-paragraph">If the Navier–Stokes proof survives the long process of expert examination, the historic result will be more than the resolution of a famous mathematical problem. It will be evidence that AI systems can coordinate at enormous scale, explore unfamiliar mathematical territory, produce formally checkable research, and reach results at the edge of human knowledge.</p>



<p class="wp-block-paragraph">But StarTalk’s warning is worth keeping. Science advances fastest when a result gives us both an answer and a way to think. A machine may be able to find a road before humans do. The next challenge is turning that road into a map people can understand, critique, teach, and extend.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em>Advertisement</em></p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech advertisement.</em></figcaption></figure>



<h3 class="wp-block-heading">Editor’s Note</h3>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True.</p>



<p class="wp-block-paragraph">If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
