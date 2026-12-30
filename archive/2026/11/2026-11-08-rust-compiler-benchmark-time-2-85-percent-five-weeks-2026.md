---
title: "Rust Compiler Cuts Benchmark Time 2.85% in Five Weeks"
date: 2026-11-08
published: "2026-11-08T16:22:47"
modified: "2026-11-08T16:22:47"
wordpress_post_id: 31580
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/08/rust-compiler-benchmark-time-2-85-percent-five-weeks-2026/"
featured_media_id: 31565
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Rust compiler contributors achieved a <strong>2.85% average reduction in compilation wall time</strong> and <strong>4.46% less peak memory</strong> across changes measured September 28 through November 2, 2026. In a <a href="https://nnethercote.github.io/2026/11/04/how-to-speed-up-the-rust-compiler-in-november-2026.html">November 4 engineering report</a>, Nicholas Nethercote documented <strong>236 significant benchmark improvements versus four regressions</strong> across 45 benchmark programs. The figures concern the monitored compiler performance suite, rather than a new stable release or a speedup guaranteed for every Rust application.</p>



<p class="wp-block-paragraph">Rust&#8217;s <code>rustc</code> compiler converts code into intermediate representations, checks types and borrow rules, then generates machine code. Long builds affect local development, test feedback and continuous integration. BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/03/rust-1-99-c-variadic-functions-cargo-ci-llvm-23/">Rust 1.99 coverage</a> describes recent language development; compiler optimization has to preserve those features while controlling CPU and memory requirements.</p>



<h2 class="wp-block-heading">Significant improvements outnumber regressions</h2>



<p class="wp-block-paragraph">The official <a href="https://perf.rust-lang.org/">rustc-perf monitoring system</a> identifies changes that exceed a relevance threshold intended to separate meaningful movement from measurement noise. Of <strong>240 material increases or decreases</strong>, 236 improved and four regressed: approximately <strong>98.3%</strong> favored faster compilation. Including results below the threshold changes the comparison to 599 improvements and 90 regressions. Neither ratio establishes performance for all programs, operating systems or machines.</p>



<figure class="wp-block-image size-large" style="max-width:780px;margin:1.25rem auto"><img data-recalc-dims="1" decoding="async" width="1440" height="864" data-attachment-id="31572" data-permalink="https://bitcoinversus.tech/rustc-2026-benchmark-results-236-improved-4-regressed-final/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?fit=1440%2C864&amp;ssl=1" data-orig-size="1440,864" data-comments-opened="1" data-image-title="Rust compiler relevant benchmark results with finalized branding" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Rust compiler benchmark results meeting the relevance threshold: 236 improvements, four regressions. Source: Nicholas Nethercote, November 4, 2026. Chart: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?fit=1024%2C614&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=1440%2C864&#038;ssl=1" alt="Zero-baseline vertical chart of 236 significant Rust compiler benchmark improvements versus four regressions from September 28 to November 2, 2026." class="wp-image-31572" style="width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?w=1440&amp;ssl=1 1440w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=768%2C461&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=1024%2C614&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=1200%2C720&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-benchmark-results-236-improved-4-regressed-final.png?resize=1320%2C792&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Rustc-perf measurements exceeding the relevance threshold: 236 improvements versus four regressions across 45 benchmarks. Source: Nicholas Nethercote, November 4, 2026. Chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">A different, year-to-date comparison reported <strong>560 instruction-count improvements out of 561 observations</strong>, with one regression. Unlike the five-week wall-time measurements, the instruction-count results extend back to the beginning of 2026. CPU instructions, processor cycles and actual elapsed time are not interchangeable, and cannot be combined into a single efficiency statistic.</p>



<h2 class="wp-block-heading">Compact source spans reduce repetitive work</h2>



<p class="wp-block-paragraph">An optimization centered on <strong>source spans</strong>, which track code locations and macro context. A conventional span contains four 32-bit fields, totaling 16 bytes, while compact common cases use eight-byte encodings. Nethercote&#8217;s <a href="https://github.com/rust-lang/rust/pull/163857">revised span representation</a> reduced incremental-build interning to around <strong>1% of spans</strong>, versus roughly 20%–40% before. Fewer table lookups helped lower instruction counts across multiple compiler benchmarks, especially incremental builds.</p>



<p class="wp-block-paragraph">Several changes also reduced redundant operations in the in-development trait solver. On a full check of the Diesel crate, new-solver instruction-count overhead relative to the old solver fell from <strong>49% to 16%</strong>. The comparison involves one workload and does not imply a universal trait-checking improvement. Other optimizations introduced a small cache for repeated parent-span queries and simplified token-stream processing.</p>



<h2 class="wp-block-heading">Memory and elapsed time measure different gains</h2>



<p class="wp-block-paragraph">Nethercote reported average reductions of <strong>2.85% in compilation wall time</strong> and <strong>4.46% in peak resident-set size</strong> over the stated period. Adding those percentages would misrepresent the data. Another change using sparse metadata encoding cut some metadata sizes by up to 37% and peak memory by up to 7%, with little overall elapsed-time change.</p>



<figure class="wp-block-image size-large" style="max-width:780px;margin:1.25rem auto"><img data-recalc-dims="1" decoding="async" width="1440" height="864" data-attachment-id="31573" data-permalink="https://bitcoinversus.tech/rustc-2026-average-walltime-memory-final/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?fit=1440%2C864&amp;ssl=1" data-orig-size="1440,864" data-comments-opened="1" data-image-title="Rust compiler mean wall-time and peak-memory reductions with finalized branding" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Mean benchmark reductions: wall time 2.85%; max RSS 4.46%. Different performance measures; source: Nicholas Nethercote, November 4, 2026. Chart: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?fit=1024%2C614&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=1440%2C864&#038;ssl=1" alt="Two vertical bars show 2.85 percent mean compilation wall-time reduction and 4.46 percent mean peak memory reduction in Rust benchmarks." class="wp-image-31573" style="width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?w=1440&amp;ssl=1 1440w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=768%2C461&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=1024%2C614&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=1200%2C720&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/rustc-2026-average-walltime-memory-final.png?resize=1320%2C792&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Separate benchmark-suite averages, September 28–November 2: 2.85% less elapsed compilation time and 4.46% lower peak memory. Source: Nicholas Nethercote; chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">The lesson extends across software engineering: better memory layouts, fewer allocations and less recomputation can improve performance without altering application code. Earlier coverage of <a href="https://bitcoinversus.tech/2026/11/08/lz4-1-11-7550-mbs-16-worker-compression-library-benchmarks-2026/">LZ4 benchmark scaling</a>, <a href="https://bitcoinversus.tech/2026/11/02/perry-native-typescript-compiler-per-unit-analysis-richards-proofs-october-2026/">native TypeScript compiler testing</a> and <a href="https://bitcoinversus.tech/2026/10/08/ts-rust-typescript-7-compiler-rust-181711-tests-ai-agents/">Rust-based TypeScript compiler work</a> illustrates distinct performance tradeoffs.</p>



<p class="wp-block-paragraph">Rust&#8217;s <a href="https://blog.rust-lang.org/2025/09/10/rust-compiler-performance-survey-2025-results/">2025 developer survey</a> shows that incremental rebuilds, type-checking and clean CI builds cause different frustrations. Representative workstation testing must therefore hold hardware, compiler revision, target profile, cache state and project dependencies constant. Gains within rustc-perf are substantive engineering evidence, but not proof of faster builds for every commercial workload.</p>



<p class="wp-block-paragraph"><strong>Primary sources:</strong> <a href="https://nnethercote.github.io/2026/11/04/how-to-speed-up-the-rust-compiler-in-november-2026.html">Nicholas Nethercote, November 4, 2026</a>; <a href="https://github.com/rust-lang/rustc-perf">Rust compiler performance collector</a>; <a href="https://perf.rust-lang.org/">Rust performance dashboard</a>.</p>



<p class="wp-block-paragraph"><em><strong>Editor&#8217;s Note:</strong> Figures come from Rust compiler engineer Nicholas Nethercote&#8217;s November 4, 2026 performance report. Five-week benchmark averages and year-to-date instruction-count changes use different observation windows. Measurements are not guarantees for individual Rust projects or proof of inclusion in a particular stable release. The featured cover is conceptual, and original charts reproduce the reported figures. No independent replication or video playback is claimed.</em></p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph">To support independent reporting, use the original approved <strong>5,000-satoshi</strong> QR below. Mobile users can open the story on a second device to scan with a Bitcoin wallet, or use a supported scan-from-image function. Verify the recipient and amount before paying.</p>



<figure class="wp-block-image size-medium" style="max-width:270px;margin:1.25rem auto"><img data-recalc-dims="1" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original approved BitcoinVersus.Tech donation QR for 5000 satoshis." class="wp-image-24043" style="width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original approved 5,000-satoshi donation QR. Credit: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on this platform is Verifiably True. If you would like to support the research, please scan QR code.</em></p>
