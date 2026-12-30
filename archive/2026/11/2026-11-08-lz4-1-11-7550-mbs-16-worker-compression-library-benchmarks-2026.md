---
title: "LZ4 1.11 Reaches 7.55 GB/s on 16 CPU Workers"
date: 2026-11-08
published: "2026-11-08T15:27:06"
modified: "2026-11-08T15:27:06"
wordpress_post_id: 31546
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/08/lz4-1-11-7550-mbs-16-worker-compression-library-benchmarks-2026/"
featured_media_id: 31542
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Open-source compression library <strong>LZ4 1.11.0</strong>, released November 4, 2026, has moved multithreaded compression into its application programming interface. The maintainers report <strong>7,550 megabytes per second</strong> when compressing a 202 MB test archive using 16 workers on an AMD EPYC Genoa server. Against the same test&#8217;s single-worker result of <strong>522 MB/s</strong>, the measured throughput is <strong>14.46 times higher</strong>. The figures are <a href="https://github.com/lz4/lz4/releases/tag/v1.11.0">project-published laboratory benchmarks</a>, not guarantees for everyday software.</p>



<p class="wp-block-paragraph">LZ4 is a lossless compression algorithm designed to reduce data size without changing its decoded contents. Its fast compression and decompression make it useful in data systems that value throughput and low latency. Earlier LZ4 1.10 supported parallelism in the command-line tool, but programs calling the underlying <code>liblz4</code> library lacked the same built-in multithreaded frame-compression option. Version 1.11 introduces experimental <code>LZ4F_preferences_t.nbWorkers</code> support for applications that explicitly request worker threads.</p>



<h2 class="wp-block-heading">How 16 workers reached 7.55 GB/s</h2>



<p class="wp-block-paragraph">Project tests used <strong>AMD EPYC Genoa, GCC 11, a 202 MB Silesia test archive and level 1 compression</strong>. One worker achieved 522 MB/s; four reached 1,921 MB/s; and 16 reached 7,550 MB/s. Relative to one worker, the measured speedups are approximately <strong>3.68× and 14.46×</strong>. The 16-worker result equals roughly 90% of hypothetical perfect linear scaling, but it is a measurement of compression throughput—not full-system efficiency, electric power or elapsed application startup time. <a href="https://bitcoinversus.tech/2026/10/14/cpu-cores-threads-ghz-explained/">CPU core and thread behavior</a> helps explain why adding workers can improve throughput without guaranteeing equal gains.</p>



<figure class="wp-block-image size-large" style="max-width:780px;margin:1.2rem auto"><img data-recalc-dims="1" decoding="async" width="1200" height="720" data-attachment-id="31543" data-permalink="https://bitcoinversus.tech/lz4-v111-multithreading-benchmark/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?fit=1200%2C720&amp;ssl=1" data-orig-size="1200,720" data-comments-opened="1" data-image-title="LZ4 v1.11.0 compression throughput at 1, 4 and 16 workers" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;Developer-measured level 1 LZ4 compression of a 202 MB Silesia archive on AMD EPYC Genoa, GCC 11: 522, 1,921 and 7,550 MB/s at 1, 4 and 16 workers. Source: LZ4 GitHub release v1.11.0 (November 4, 2026). Chart: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?fit=1024%2C614&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?resize=1200%2C720&#038;ssl=1" alt="Bar chart of LZ4 1.11 level 1 compression throughput at 1, 4 and 16 workers: 522, 1921 and 7550 MB per second." class="wp-image-31543" style="display:block;width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?resize=768%2C461&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-multithreading-benchmark.png?resize=1024%2C614&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>LZ4&#8217;s reported 202 MB Silesia-archive benchmark on AMD EPYC Genoa with GCC 11. The 7,550 MB/s result measures level 1 compression with 16 workers, not network or storage throughput. Source: LZ4 maintainers, November 4, 2026. Chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">Compression settings change the result. At level 9, the same project reported <strong>28.5 MB/s</strong> with one worker and <strong>436 MB/s</strong> with 16; at level 12, 10.6 MB/s rose to 154 MB/s. Higher levels generally trade speed for denser output, making direct comparisons across settings misleading. Compressed bytes remain identical across worker counts when data and other compression parameters are held constant, according to the maintainers.</p>



<h2 class="wp-block-heading">Smaller database blocks show separate improvements</h2>



<p class="wp-block-paragraph">A second benchmark compares versions 1.10 and 1.11 on <strong>4 KB blocks</strong> using the same server and compiler. Compression with reused state rose from <strong>388 to 566 MB/s</strong>, a calculated 45.9% increase. Reused frame context improved from 379 to 536 MB/s, up 41.4%, while dictionary-assisted compression rose from 297 to 387 MB/s, up 30.3%. The test focuses on small blocks, not a universal 30%–46% acceleration for applications.</p>



<figure class="wp-block-image size-large" style="max-width:780px;margin:1.2rem auto"><img data-recalc-dims="1" decoding="async" width="1200" height="720" data-attachment-id="31544" data-permalink="https://bitcoinversus.tech/lz4-v111-4kb-block-compression/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?fit=1200%2C720&amp;ssl=1" data-orig-size="1200,720" data-comments-opened="1" data-image-title="LZ4 1.10 versus 1.11 compression speed for 4KB blocks" data-image-description="" data-image-caption="&lt;p&gt;&lt;em&gt;4 KB block compression speed on AMD EPYC Genoa, GCC 11. Reused state 388→566 MB/s, reused frame context 379→536 MB/s, dictionary compression 297→387 MB/s. Release-author benchmarks, not independent verification. Source: LZ4 GitHub release v1.11.0. Chart: BitcoinVersus.Tech.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?fit=1024%2C614&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?resize=1200%2C720&#038;ssl=1" alt="Paired bar chart: LZ4 1.10 and 1.11 compression in MB/s for 4 KB blocks; reused state 388 to 566, reused frame context 379 to 536, dictionary compression 297 to 387." class="wp-image-31544" style="display:block;width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?resize=125%2C75&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?resize=300%2C180&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?resize=768%2C461&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/lz4-v111-4kb-block-compression.png?resize=1024%2C614&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Project-reported 4 KB compression measurements on AMD EPYC Genoa, GCC 11. Higher throughput varies by API operation, block size and compiler. Source: LZ4 v1.11.0 release notes. Chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">Database pages, cache entries and log records often move through software in small pieces. Reusing buffers or dictionary state reduces repeated setup work. The <a href="https://bitcoinversus.tech/2026/11/04/sql-databases-explained/">SQL database overview</a> discusses how storage engines handle records and pages, while <a href="https://bitcoinversus.tech/2026/11/01/what-is-numa-linux-server-memory-locality-cpu-node-numactl-explained/">NUMA architecture</a> helps explain why thread placement and memory locality may influence server benchmarks. No end-to-end database latency, disk transfer or customer workload speedup was measured in the LZ4 release.</p>



<h2 class="wp-block-heading">What changes for software developers</h2>



<p class="wp-block-paragraph">The library&#8217;s new worker count field is explicitly labeled <strong>experimental</strong>. Multithreading is built into the dynamic library by default, but static library builds remain single-threaded by default unless configured otherwise. Applications must request parallel compression and validate CPU, memory and scheduling costs. The command-line tool also gains a <code>--memory</code> budget and improvements to sequential work such as frame checksums. Additional workers may stop helping when input, output or checksum processing becomes the limiting factor.</p>



<p class="wp-block-paragraph">The maintainers report <strong>more than 850 commits</strong> since 1.10 and over 100 continuous-integration jobs validating changes. Reliability updates address rare corrupted streams, incorrect arguments and safer file handling. Related <a href="https://bitcoinversus.tech/2026/11/01/brotli-cve-2026-111497-nodejs-cloud-memory-corruption-patches/">compression-library security reporting</a> illustrates why deployment requires more than chasing a headline benchmark. LZ4 1.11 appears technically significant, but reproducible application-level tests remain necessary before extrapolating project results into production savings.</p>



<p class="wp-block-paragraph"><strong>Primary source:</strong> <a href="https://github.com/lz4/lz4/releases/tag/v1.11.0">LZ4 version 1.11.0 release notes, November 4, 2026</a>. Supporting technical reference: <a href="https://github.com/lz4/lz4">LZ4 source repository and benchmark methodology</a>. The published performance figures are attributed to the project&#8217;s maintainers.</p>



<p class="wp-block-paragraph"><em><strong>Editor&#8217;s Note:</strong> Benchmark results originate from the LZ4 development project&#8217;s November 4, 2026 release tests. Throughput was measured with specified CPU, compiler, archive and compression parameters, not with independent production workloads. The 14.46× scaling and percentage improvements are calculations from released measurements. The new worker-count interface is experimental and may not be enabled in static builds by default. The featured visual is an original schematic data graphic, not generated photography or a vendor hardware image. No third-party repetition or mobile visual inspection is claimed.</em></p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph">Optional support for research is available through the original approved <strong>5,000-satoshi</strong> donation QR below. If reading on a phone, open the page on another display and scan the code using a compatible Bitcoin wallet, or use a supported wallet image-scanning feature. Check the recipient and amount before sending.</p>



<figure class="wp-block-image size-medium" style="max-width:270px;margin:1.2rem auto"><img data-recalc-dims="1" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original approved BitcoinVersus.Tech donation QR code for 5,000 satoshis." class="wp-image-24043" style="display:block;width:100%;height:auto;max-width:100%" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original approved 5,000-satoshi QR code. Credit: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on this platform is Verifiably True. If you would like to support the research, please scan QR code.</em></p>
