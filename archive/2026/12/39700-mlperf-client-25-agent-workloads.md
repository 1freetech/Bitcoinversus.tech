<!-- wp:paragraph -->
<p>MLCommons released MLPerf Client 2.5 on December 2 with a broader question for AI PCs: How long does the whole job take, including the work between model responses? The <a href="https://mlcommons.org/2026/12/mlperf-client-v2-5/">release announcement</a> adds a second multi-turn data-analysis scenario and a document research workflow. Those additions give reviewers a way to ask why a PC finishes an AI task faster, rather than relying on a single token generation rate.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A fast model can still leave a slow workflow</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Deep Research ingests local PDFs, HTML, Markdown and text, builds embeddings and retrieves relevant passages. Data Analyst 2 exercises a separate multi-turn analysis workflow. MLCommons lists both as extended inputs on supported configurations. It also adds an experimental camera scenario that calls a vision-language model to analyze frames; reporting separates time spent on those vision calls from other tool time. A PC that streams responses quickly may still wait on document parsing, retrieval or a model invoked by a tool. The <a href="https://mlcommons.org/benchmarks/client/">benchmark documentation</a> defines end-to-end task duration as the total across model turns and tool execution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A single text response provides a narrower measurement. Time to first token captures the initial wait; output tokens per second describes the rate after the first token. At a constant output rate, a response with <em>N</em> tokens takes approximately the first-token wait plus (<em>N</em> − 1) divided by the subsequent rate. The benchmark lists roughly 1,856 input tokens for code analysis, versus 128 for content generation. Those values describe the workload, not measured performance. Our coverage of <a href="https://bitcoinversus.tech/2026/11/30/llamacpp-amd-ryzen-radeon-weekly-gpu-inference-benchmark-dashboard-november-2026/">llama.cpp’s AMD benchmark dashboard</a> offers a complementary view of how an inference backend performs.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":39702,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/mlperf-client-token-lengths.png" alt="Four base workloads show input and expected output counts: code analysis 1,856 and 128; structured text 830 and 256; creative writing 512 and 512; content generation 128 and 256." class="wp-image-39702" /><figcaption class="wp-element-caption">Input and expected output lengths differ across four base prompt categories, as documented by MLCommons. The bars describe test cases, not speed.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Compare the same model, workload and runtime</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Qwen3-8B becomes the base model for language and agent tests in place of Llama 3.1 8B, and Phi-4 Mini Instruct remains in the base language suite. FLUX.2 Klein 4B becomes a base image-generation workload, with images per minute at 1,024 × 1,024 pixels. Qwen3.8-27B, Qwen3.6-35B-A3B and Gemma 4 E4B IT are experimental options, not universal base tests. Some configurations for the new experimental models enable speculative decoding, which proposes tokens and verifies them before committing output. Availability depends on the model and backend. The distinction matters for comparisons with tests advertised around <a href="https://bitcoinversus.tech/2026/11/30/krafton-raon-1-mini-256k-context-24gb-gpu-november-2026/">long context on a single GPU</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The release adds CUDA paths on Linux ARM64, where the benchmark remains experimental, and expands other runtime paths. A useful comparison records the benchmark version, model, workload, backend, memory configuration and whether the run passed the applicable quality checks. Local memory behavior can differ even across machines with similar headline specifications; our <a href="https://bitcoinversus.tech/2026/12/01/ddr5-gddr7-hbm3e-hbm4-hbm4e-ai-infrastructure-memory-bandwidth-2026/">memory bandwidth guide</a> and <a href="https://bitcoinversus.tech/2026/12/01/tsv-hybrid-bonding-silicon-interposers-advanced-ai-memory-packaging-2026/">advanced packaging explainer</a> detail why capacity and data movement are separate constraints. The <a href="https://github.com/mlcommons/mlperf_client/releases/tag/v2.5">tagged release</a> lists downloads and system requirements. Version 2.5 introduces the tests; its release announcement does not establish a fastest PC.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Speed and energy answer different questions</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A shorter run is not necessarily a more energy-efficient run. To compare energy per completed task, measure power over the same timed workload and integrate it over the run. The <a href="https://github.com/mlcommons/mlperf_client/blob/v2.5/tools/power/README_MLPerf-client_Power-measurements.md">MLCommons power-measurement guide</a> describes a separate setup: a power analyzer measures the client system, while a director computer logs the readings. The 2.5 release does not report an energy-per-task winner either.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40075,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/mlperf-client-power-measurement-setup-v25.png" alt="MLCommons power measurement setup: an AC adapter feeds the client laptop, a power analyzer measures voltage and current, and a director computer logs the readings." class="wp-image-40075" /><figcaption class="wp-element-caption">MLCommons’ separate power-measurement setup, not a performance result. Source: <a href="https://github.com/mlcommons/mlperf_client/blob/v2.5/tools/power/ptd_client_server/doc/mlperf-client-power-measurement-setup.png">MLPerf Client v2.5 repository</a>, <a href="https://github.com/mlcommons/mlperf_client/blob/v2.5/LICENSE.md">Apache 2.0</a>. Unmodified.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>For a fair first comparison, run an identical agentic configuration on both systems and check the quality result before interpreting the timer. Then use the timing breakdown to see whether the difference comes from model inference or work done by tools:</p>
<!-- /wp:paragraph -->

<!-- wp:video -->
<figure class="wp-block-video"><video controls playsinline preload="metadata" src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/mlperf-client-agent-measurements.mp4"></video><figcaption class="wp-element-caption">BitcoinVersus.tech explains what an end-to-end agent timer measures. Original narration and English captions; no benchmark run or device ranking is depicted.</figcaption></figure>
<!-- /wp:video -->

<!-- wp:block {"ref":33935} /-->
