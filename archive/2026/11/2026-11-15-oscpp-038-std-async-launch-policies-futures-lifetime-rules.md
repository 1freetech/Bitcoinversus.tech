---
title: "OSC++.038 — std::async Launch Policies, Futures, and Lifetime Rules"
date: 2026-11-15
published: "2026-11-15T18:42:53"
modified: "2026-12-11T18:16:22"
wordpress_post_id: 32801
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/15/oscpp-038-std-async-launch-policies-futures-lifetime-rules/"
featured_media_id: 32800
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSC++.038</strong> explains <code>std::async</code>, the C++ standard-library function that starts or defers callable work and returns a <code>std::future</code> for its result or exception. The preceding <a href="https://bitcoinversus.tech/2026/11/06/oscpp-037-std-packaged-task-move-only-futures-exceptions/">OSC++.037 packaged-task lesson</a> required the application to schedule and invoke a task. <code>std::async</code> instead combines task submission and future creation, while the launch policy determines when execution occurs.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/2eJm6tA4y2U?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Mike Shah, “std::async” follow-up lesson, November 21, 2021. An independent C++ concurrency tutorial demonstrates background loading, launch policies, future status and retrieval. Credit: Mike Shah / YouTube.</em></p>



<h2 class="wp-block-heading">Choose between async and deferred execution</h2>



<p class="wp-block-paragraph">The <a href="https://eel.is/c++draft/futures.async">C++ working draft</a> specifies two standard launch flags. <code>std::launch::async</code> executes a callable asynchronously, as if on a separate thread, and stores its result in shared state. <code>std::launch::deferred</code> postpones invocation until a non-timed waiting function or <code>get()</code> first requests the result. A deferred task might never run if the future is abandoned without a qualifying wait.</p>



<p class="wp-block-paragraph">Omitting an explicit policy effectively permits <em>either</em> mode. For work that must overlap with another computation, state <code>std::launch::async</code> explicitly. For lazy computation, choose <code>std::launch::deferred</code>. <a href="https://en.cppreference.com/cpp/thread/async">Cppreference</a> documents the policy selection and explains why a default-policy call does not promise concurrent execution. <a href="https://bitcoinversus.tech/2026/10/24/oscpp-033-std-invoke-functions-lambdas-member-pointers/">OSC++.033 on callable invocation</a> provides background on how function objects and lambdas are called.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1280" height="853" data-attachment-id="32799" data-permalink="https://bitcoinversus.tech/oscpp038_authentic_programming_laptop_cc0_negative_space/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?fit=1280%2C853&amp;ssl=1" data-orig-size="1280,853" data-comments-opened="1" data-image-title="Authentic programming laptop photograph — Negative Space (CC0)" data-image-description="&lt;p&gt;Original photograph by Negative Space, CC0 1.0, via Wikimedia Commons File:Laptop Programmcode.jpg. It shows generic source code, not the lesson&amp;#8217;s std::async program.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?fit=1024%2C682&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=1280%2C853&#038;ssl=1" alt="Authentic photograph of a laptop showing source code on a desk with another computer" class="wp-image-32799" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?w=1280&amp;ssl=1 1280w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=300%2C200&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=768%2C512&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=1024%2C682&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/oscpp038_authentic_programming_laptop_cc0_negative_space.jpg?resize=1200%2C800&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Authentic programming workstation photo by Negative Space, <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:Laptop_Programmcode.jpg">Wikimedia Commons</a>. The visible code is unrelated to the locally verified <code>std::async</code> example.</em></figcaption></figure>



<h2 class="wp-block-heading">Compile an example and inspect the results</h2>



<p class="wp-block-paragraph">The example uses two explicit policies and prints the deferred status before calling <code>get()</code>. Compile using <code>g++ -std=c++20 -Wall -Wextra -Werror -pthread main.cpp</code> on a supported GCC installation. The code was executed locally with <strong>GCC 14.2</strong>; it printed a deferred-status line followed by <strong>42</strong> and <strong>5</strong>. Timing and thread identifiers are deliberately omitted because their presentation can vary by platform.</p>



<pre class="wp-block-code"><code>#include &lt;chrono&gt;
#include &lt;future&gt;
#include &lt;iostream&gt;

int main() {
    auto work = std::async(std::launch::async, [] { return 6 * 7; });
    auto deferred = std::async(std::launch::deferred, [] { return 2 + 3; });

    if (deferred.wait_for(std::chrono::seconds(0)) == std::future_status::deferred)
        std::cout &lt;&lt; "deferred work awaits a wait/get call\n";

    std::cout &lt;&lt; "async result: " &lt;&lt; work.get() &lt;&lt; '\n';
    std::cout &lt;&lt; "deferred result: " &lt;&lt; deferred.get() &lt;&lt; '\n';
}</code></pre>



<p class="wp-block-paragraph">Calling <code>get()</code> waits for completion when necessary, transfers the stored result, and consumes the future&#8217;s shared state. A second <code>get()</code> on the same <code>std::future</code> is invalid. If the callable throws, its exception is stored and rethrown by <code>get()</code>. The older <a href="https://bitcoinversus.tech/2026/10/30/oscpp-036-std-move-only-function-cpp23-callbacks-resource-ownership/">OSC++.036 move-only callback lesson</a> and <a href="https://bitcoinversus.tech/2026/10/29/oscpp-035-std-bind-back-binding-trailing-arguments-cpp23/">OSC++.035 argument-binding lesson</a> explain adjacent ownership and callable-design concepts.</p>



<h2 class="wp-block-heading">Future lifetime and performance limits</h2>



<p class="wp-block-paragraph">A future returned by <code>std::async</code> under asynchronous execution can block when its final reference is destroyed before the task completes. Discarding the temporary future therefore may accidentally serialize supposedly concurrent tasks. Deferred work has different behavior and does not automatically launch a background thread. <a href="https://learn.microsoft.com/en-us/cpp/standard-library/future-functions?view=msvc-170">Microsoft&#8217;s library documentation</a> also notes implementation-specific thread-pool behavior, making portable latency assumptions hazardous.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6Jd9Zyl9SDc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>CppCon, “Dynamic Asynchronous Tasking with Dependencies,” presented by Tsung-Wei Huang at CppCon 2025 and published April 1, 2026. The conference talk explains limitations of basic <code>std::async</code> for dependency-heavy workloads and discusses a more advanced tasking library. Credit: CppCon / YouTube.</em></p>



<p class="wp-block-paragraph">Use explicit futures, bounded workload design and documented error handling. <code>std::async</code> is not a cancellation API or a universal substitute for queues and task schedulers. <a href="https://bitcoinversus.tech/2026/10/27/oscpp-034-std-bind-front-leading-arguments-cpp20/">OSC++.034</a> offers another way to prepare callable arguments before submission. For production systems, benchmark under representative contention and establish a shutdown strategy.</p>



<p class="wp-block-paragraph"><strong>Knowledge check with explained answers</strong><br><strong>When does a deferred callable run?</strong> The first wait that has no time limit, including a call to get the result, runs the callable on the waiting thread. A timed wait does not start it.<br><strong>Why might two discarded futures fail to run work in parallel?</strong> If asynchronous execution was selected, destroying the last future that owns the unfinished shared state can wait for completion before the next statement begins.<br><strong>What makes a reference capture risky?</strong> The task may still use the referred-to object after that object has gone out of scope; the future tracks the result, not the lifetime of every captured object.</p>



<p class="wp-block-paragraph"><strong>Conclusion:</strong> Explicit launch policies and careful future ownership make asynchronous behavior easier to reason about. Default selection and ignored futures can produce surprising execution timing.</p>



<p class="wp-block-paragraph"><em><strong>Editor&#8217;s Note:</strong> The reference model was checked against the C++ working draft, cppreference and Microsoft Learn. The code block compiled and ran using GCC 14.2 under C++20; no production workload was benchmarked. The original anime-style 1200 × 630 cover includes a neon-green Bitcoinversus.tech watermark, while the in-story photograph is authentic CC0 material. Both videos are sourced from public publisher listings; actual browser playback requires independent verification.</em></p>



<figure class="wp-block-image size-medium" style="max-width:260px;margin:1.25rem auto"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech QR code for an optional 5,000-satoshi Bitcoin donation" class="wp-image-24043" style="width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech 5,000-satoshi donation QR. Verify the recipient independently.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is volunteer-run and publishes independent technical education. An optional <strong>5,000-satoshi</strong> donation supports research. Scan the original QR from another screen with a compatible Bitcoin wallet; on the same phone, use a wallet capable of importing a saved QR image. Confirm recipient <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> and amount independently. Bitcoin transactions are generally irreversible.</em></p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on BitcoinVersus.Tech is Verifiably True. Coverage is educational and informational, not authorization to alter production systems, certified engineering advice, financial advice or investment advice.</em></p>
