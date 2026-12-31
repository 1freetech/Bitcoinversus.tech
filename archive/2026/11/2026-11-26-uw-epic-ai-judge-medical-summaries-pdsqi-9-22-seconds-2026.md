---
title: "An AI Judge Can Review AI-Written Medical Summaries in 22 Seconds"
date: 2026-11-26
published: "2026-11-26T20:37:42"
modified: "2026-12-09T08:40:10"
wordpress_post_id: 35943
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/uw-epic-ai-judge-medical-summaries-pdsqi-9-22-seconds-2026/"
featured_media_id: 35942
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Artificial intelligence can condense lengthy electronic medical records into readable summaries. Determining whether those summaries faithfully represent the underlying records presents a separate engineering problem. On November 25, the <a href="https://www.med.wisc.edu/news/uw-researchers-build-ai-judge-to-grade-ai-written-patient-summaries/">University of Wisconsin School of Medicine and Public Health</a> announced that a collaborative evaluation system developed with UW Health and Epic is available to other health systems. Rather than generating another summary, the software grades the quality of the first one.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/zRvdpZuvmg8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Health AI Partnership, December 18, 2025: research presentation on PDSQI-9 and medical LLM-as-a-judge evaluation.</figcaption></figure>



<h2 class="wp-block-heading">A nine-part quality inspection</h2>



<p class="wp-block-paragraph">The Provider Documentation Summarization Quality Instrument, or PDSQI-9, provides a structured method for assessing generated clinical documentation. Its criteria include factual fidelity, completeness, organization, usefulness, clarity, concision, synthesis, attribution and potentially stigmatizing wording. Errors can arise through invented information or through the omission of important information already present in the source. Our <a href="https://bitcoinversus.tech/2026/05/19/ai-engineering-llm-hallucination/">AI engineering coverage of hallucinations</a> explains why a fluent answer is not necessarily a reliable answer.</p>



<p class="wp-block-paragraph">Epic’s <a href="https://github.com/epic-open-source/evaluation-instruments">open-source evaluation repository</a> documents a workflow that accepts a generated summary, its underlying clinical notes and the relevant medical specialty. A configured model receives an evaluation prompt, returns a structured response and has its output processed into scores. The repository provides evaluation infrastructure rather than an independently hosted medical AI service.</p>



<h2 class="wp-block-heading">What 22 seconds actually means</h2>



<p class="wp-block-paragraph">In a <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC12589481/">peer-reviewed study published in November 2025</a>, researchers compared automated grading against physician assessments. OpenAI’s o3-mini achieved an intraclass correlation coefficient (ICC) of 0.818 with five examples in its prompt; the reported 95% confidence interval was 0.772 to 0.854. A corresponding zero-shot configuration achieved 0.803. A multi-agent o3-mini configuration reached 0.768. The leading configuration completed its evaluation in 22 seconds, compared with approximately 10 minutes for a physician review.</p>



<p class="wp-block-paragraph">Converting 10 minutes into 600 seconds gives a nominal evaluation-time ratio of 600 ÷ 22 = 27.3. For 100 sequential evaluations, the respective times would be about 16 hours and 40 minutes versus 36 minutes and 40 seconds. The arithmetic is illustrative, not a hospital productivity trial; it excludes human escalation, infrastructure delays, model charges, privacy controls and other operational overhead.</p>



<h2 class="wp-block-heading">Agreement is not the same as clinical accuracy</h2>



<p class="wp-block-paragraph">The ICC measures agreement between ratings, not the percentage of correct clinical facts. An ICC of 0.818 therefore must not be reported as 81.8% diagnostic accuracy. The study also found weaker agreement on a separate diagnosis-summarization task, where the same five-example approach reached 0.710. Generalization across clinical settings remains an important limitation. Our <a href="https://bitcoinversus.tech/2026/11/26/deepmind-humanitys-first-exam-ai-reliability-18-model-heatmap-smartchart-26/">coverage of AI reliability testing</a> examines a related distinction between performance on a benchmark and consistent performance in practice.</p>



<p class="wp-block-paragraph">UW Health reports using the instrument within its oversight process, and Epic has incorporated the scorecard into its evaluation tools. A defensible deployment would still require approved data-handling infrastructure, testing on local documentation patterns, clinical review of high-risk failures and monitoring after model updates. Open software does not make sensitive patient information appropriate for submission to an unapproved external service.</p>



<h2 class="wp-block-heading">From generating information to auditing it</h2>



<p class="wp-block-paragraph">Medical AI illustrates a broader architectural shift: the system that produces information need not be the same system responsible for evaluating it. Independent assessment, source verification and structured escalation can make errors more visible, but correlated mistakes between models remain possible. The approach complements other efforts to improve reliability, including <a href="https://bitcoinversus.tech/2026/10/07/coding-google-ai-assistants-live-official-docs-developer-knowledge-api-mcp/">grounding AI assistants in official documentation</a> and <a href="https://bitcoinversus.tech/2026/11/07/anthropic-flashprove-zero-knowledge-proof-ai-model-inference-2026/">verifying model provenance</a>. The key advance is the ability to scale quality inspection, not the elimination of professional judgment.</p>



<p class="wp-block-paragraph">Featured image: University of Wisconsin School of Medicine and Public Health news illustration, November 25, 2026. It is conceptual artwork, not a screenshot of the deployed system.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
