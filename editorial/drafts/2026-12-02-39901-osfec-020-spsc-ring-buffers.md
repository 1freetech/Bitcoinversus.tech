# OSFEC.020: Single-Producer Single-Consumer Ring Buffers — Atomic Indices, Memory Ordering and Backpressure

Status: BLOCKED / draft #39901. forward cursor confirmed in both live curriculum registries. Targeted WordPress multi-status and GitHub indexed search across three repos found no matching curriculum ID before creation. Reviewed root authoring standards, canonical v12.1 (v13.0 path not found), LieTracker README and relevant ledger prevention entries, registered WordPress blocks, 100 chart definitions (40 original + 40 extension + 20 additional). Linux kernel circular buffers (https://origin.kernel.org/doc/html/v6.1/core-api/circular-buffers.html) and Zephyr ring-buffer documentation (https://d25yug97gus487.cloudfront.net/latest/kernel/data_structures/ring_buffers.html); indexed original video Tobias Sung qynVLnXVOPg. Recomputed 63 usable slots in a 64-slot ring, 40 arrivals in 20 ms at 2,000 items/s, 50 offered backlog in 100 ms at 500 items/s net rate, 40 arrivals in 10 ms at 4,000 items/s. Four published internal destinations 24806, 35315, 33116, 39595. Photorealistic style requested. Line plot of idealized offered backlog and capacity, not measured runtime data. Fresh container GCC 14.2.0 and Clang 17.0.0 C17 compilation with -Wall -Wextra -Werror -pedantic -O2 and execution passed empty, full, FIFO and wrap checks; sequential assertions only, not concurrent stress or target ISR testing. Six assessments with answers, safety and objectives. Cover attachment #39910 reports 1200×630; chart #39907 attached. Rendered draft view confirms one video iframe and chart attachment, synced footer and QR; raw source contains ref 33935. Actual playback, spoken language, independent cover/chart pixels, responsive rendering, QR scan, physical target/site tests, exhaustive social discovery and exhaustive incident review not verified. Watermark download failed DNS and original watermark not applied. Chart rendered with QuickChart, not native SmartChart engine; original chart branding not applied. No publication or rotation advance; explicit per-draft exception required by policy.

## Exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Open-Source Firmware Engineer • Intermediate/advanced • Estimated study time: 60 minutes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Firmware producers and consumers often operate at different times. A sensor ISR may deliver events while a task processes them. A bounded ring buffer avoids shifting queued items or allocating memory for every event. Build on <a href="https://bitcoinversus.tech/2026/10/14/osfec-011-rtos-synchronization-concurrency/">RTOS synchronization and concurrency</a> and <a href="https://bitcoinversus.tech/2026/11/25/osfec-017-continuous-adc-sampling-dma-double-buffering-overrun-prevention/">continuous ADC buffering</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Prerequisites and objectives</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Know arrays, unsigned arithmetic, C17, threads and interrupts. Learners will define a bounded FIFO, distinguish full and empty conditions, explain acquire/release publication, calculate backlog capacity, apply backpressure and validate wraparound and overflow behavior.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Ownership and capacity</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A single-producer single-consumer (SPSC) ring uses a fixed array and two positions. The producer alone advances head; the consumer alone advances tail. Head is the next write index and tail the next read index. Reserving one slot avoids ambiguity: equal positions mean empty, while advancing head one position would equal tail when full. An eight-slot ring therefore holds seven items. Wrap uses modulo N, or a bitmask only when N is a power of two. The <a href="https://origin.kernel.org/doc/html/v6.1/core-api/circular-buffers.html">Linux kernel circular buffer documentation</a> describes the ownership and memory-barrier pattern; its kernel macros are not portable C atomics.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Acquire and release memory ordering</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The producer writes the item before publishing a new head using a release store. The consumer reads head using an acquire load before accessing the published item. The consumer then releases tail after reading, so the producer's acquire load of tail prevents premature reuse of the slot. Relaxed loads of the owner's own index suffice in the stated SPSC design. Volatile alone does not create C synchronization. The <a href="https://d25yug97gus487.cloudfront.net/latest/kernel/data_structures/ring_buffers.html">Zephyr ring-buffer documentation</a> describes concurrency limits and the importance of visibility across processors. Multi-producer queues, DMA and noncoherent caches require other designs or target-specific coordination.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=qynVLnXVOPg","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=qynVLnXVOPg
</div><figcaption>Tobias Sung: Implementing a Ring/Circular Buffer in C — reading and writing. Introductory supplemental material; use the tested atomic example below for the concurrency contract. <a href="https://www.youtube.com/watch?v=qynVLnXVOPg">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A bounded C17 example</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The following host example uses two C atomic indices, never overwrites unread data, and exercises empty, full, FIFO and wraparound behavior in a single-threaded test:</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>#include &lt;assert.h&gt;<br>#include &lt;stdbool.h&gt;<br>#include &lt;stdatomic.h&gt;<br>#include &lt;stdio.h&gt;<br>#define N 8u<br>struct ring { unsigned data[N]; atomic_uint head, tail; };<br>static bool push(struct ring *q, unsigned v) {<br>&nbsp;&nbsp;&nbsp;&nbsp;unsigned h = atomic_load_explicit(&amp;q-&gt;head, memory_order_relaxed);<br>&nbsp;&nbsp;&nbsp;&nbsp;unsigned n = (h + 1u) % N;<br>&nbsp;&nbsp;&nbsp;&nbsp;if (n == atomic_load_explicit(&amp;q-&gt;tail, memory_order_acquire)) return false;<br>&nbsp;&nbsp;&nbsp;&nbsp;q-&gt;data[h] = v;<br>&nbsp;&nbsp;&nbsp;&nbsp;atomic_store_explicit(&amp;q-&gt;head, n, memory_order_release);<br>&nbsp;&nbsp;&nbsp;&nbsp;return true;<br>}<br>static bool pop(struct ring *q, unsigned *v) {<br>&nbsp;&nbsp;&nbsp;&nbsp;unsigned t = atomic_load_explicit(&amp;q-&gt;tail, memory_order_relaxed);<br>&nbsp;&nbsp;&nbsp;&nbsp;if (t == atomic_load_explicit(&amp;q-&gt;head, memory_order_acquire)) return false;<br>&nbsp;&nbsp;&nbsp;&nbsp;*v = q-&gt;data[t];<br>&nbsp;&nbsp;&nbsp;&nbsp;atomic_store_explicit(&amp;q-&gt;tail, (t + 1u) % N, memory_order_release);<br>&nbsp;&nbsp;&nbsp;&nbsp;return true;<br>}<br>int main(void) {<br>&nbsp;&nbsp;&nbsp;&nbsp;struct ring q = {0};<br>&nbsp;&nbsp;&nbsp;&nbsp;unsigned v;<br>&nbsp;&nbsp;&nbsp;&nbsp;assert(!pop(&amp;q, &amp;v));<br>&nbsp;&nbsp;&nbsp;&nbsp;for (unsigned i = 0; i &lt; N - 1u; ++i) assert(push(&amp;q, i));<br>&nbsp;&nbsp;&nbsp;&nbsp;assert(!push(&amp;q, 99));<br>&nbsp;&nbsp;&nbsp;&nbsp;for (unsigned i = 0; i &lt; 4u; ++i) { assert(pop(&amp;q, &amp;v)); assert(v == i); }<br>&nbsp;&nbsp;&nbsp;&nbsp;for (unsigned i = 7u; i &lt; 11u; ++i) assert(push(&amp;q, i));<br>&nbsp;&nbsp;&nbsp;&nbsp;for (unsigned i = 4u; i &lt; 11u; ++i) { assert(pop(&amp;q, &amp;v)); assert(v == i); }<br>&nbsp;&nbsp;&nbsp;&nbsp;assert(!pop(&amp;q, &amp;v));<br>&nbsp;&nbsp;&nbsp;&nbsp;puts("Empty, full, FIFO and wrap checks passed");<br>}</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Expected output: Empty, full, FIFO and wrap checks passed. GCC 14.2.0 and Clang 17.0.0 both compiled and executed the example with C17, strict warnings and optimization. These tests validate sequential behavior, not simultaneous execution, interrupt safety or real-time deadlines. Check atomic_is_lock_free for the actual target objects and the toolchain's interrupt rules before use in an ISR.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Sizing and backpressure</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>If a producer emits 2,000 items/s while a consumer is temporarily unable to run for 20 ms, a worst-case periodic backlog is approximately 40 arrivals, allowing additional margin for boundary timing, existing occupancy and jitter. With zero starting backlog, a 64-slot reserved-slot ring holds 63 items. If the producer runs at 2,000 items/s and the consumer at 1,500 items/s for 100 ms, the net backlog grows by approximately 50 items, assuming continuous service. A finite queue cannot absorb an indefinite positive rate mismatch. When full, return failure and choose an explicit policy such as dropping a new telemetry sample with a counter, throttling a producer where possible, or escalating a safety-relevant loss. Never silently overwrite an unread control event. A bounded queue may provide a predictable storage limit, but not a guaranteed latency bound without scheduling analysis.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":39907,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/osfec-020-calculated-line-chart.png" alt="Calculated queue backlog growth at a net 500 items per second and a 63-item usable capacity." class="wp-image-39907" /><figcaption class="wp-element-caption">Calculated offered backlog, initially empty; actual stored backlog saturates at 63 items. Not measured runtime data. SmartChart format: line chart.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Verification and safe integration</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Use deterministic test sequences for empty, full, wraparound and FIFO order; then use a two-thread host stress test, target-specific concurrency checks and overrun counters. Check clock and ISR service latency using the <a href="https://bitcoinversus.tech/2026/11/18/osfec-016-interrupt-latency-jitter-nvic-priority-isr-timing-trace-validation/">interrupt latency and jitter lesson</a>. Validate input bursts, paused consumers, recovery and fault handling against defined deadlines, including <a href="https://bitcoinversus.tech/2026/12/01/osfec-019-task-level-watchdog-supervision-progress-deadlines-fault-latching-timer-wraparound/">task-level watchdog supervision</a>. Use an isolated development board and approved low-voltage setup; do not deploy a demonstration queue into a live control system without engineering review and fault-injection tests.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Exercises and answer key</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A. How many items fit in a 32-slot reserved-slot ring? B. What distinguishes full from empty? C. Why release-store head? D. At 4,000 items/s and a 10 ms service pause, estimate arrivals. E. Why is a positive long-term rate mismatch impossible to solve by sizing alone? F. What additional tests are needed for ISR use?</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Answers: A. 31. B. Empty: head equals tail; full: next head equals tail. C. Publish payload writes before the consumer observes the new index. D. About 40, plus margin. E. Backlog grows without bound until the finite ring fills. F. Verify target lock-free atomic behavior, interrupt semantics, timing, concurrency, and hardware fault response. Host sequential tests do not establish target safety.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
