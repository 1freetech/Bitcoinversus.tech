---
title: "OSC++.032: std::function and Callable Objects — Functions, Lambdas, Functors, Type Erasure, and Invocation"
date: 2026-10-15
published: "2026-10-15T23:07:59"
modified: "2026-10-15T23:12:04"
wordpress_post_id: 25908
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/15/oscpp-032-std-function-callable-objects-functions-lambdas-functors-type-erasure-invocation/"
featured_media_id: 25905
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong><code>std::function</code> is the standard C++ callable wrapper used when one variable or interface must store different callable types behind one stable function signature.</strong> A free function, function pointer, lambda, functor, or bound callable can all be invoked through the same wrapper when their arguments and return value are compatible with that signature.</p>



<p class="wp-block-paragraph">This lesson follows <a href="https://bitcoinversus.tech/2026/10/14/oscpp-031-std-any-type-erased-values-any-cast-runtime-type-inspection/"><strong>OSC++.031: std::any</strong></a>, <a href="https://bitcoinversus.tech/2026/10/14/oscpp-030-std-variant-type-safe-alternatives/"><strong>OSC++.030: std::variant</strong></a>, and <a href="https://bitcoinversus.tech/2026/10/13/oscpp-029-std-optional-values-that-may-not-exist/"><strong>OSC++.029: std::optional</strong></a>. Those lessons focused on value wrappers. <code>std::function</code> applies the same broader idea of type erasure to behavior: it hides the exact callable type while preserving how that callable can be invoked.</p>



<h2 class="wp-block-heading" id="lesson-navigator">Lesson Navigator</h2>



<ul class="wp-block-list"><li><a href="#callable-basics">What Counts as a Callable?</a></li><li><a href="#function-signature">Reading a std::function Signature</a></li><li><a href="#free-functions">Free Functions and Function Pointers</a></li><li><a href="#lambdas">Lambdas</a></li><li><a href="#functors">Function Objects and Functors</a></li><li><a href="#type-erasure">Type Erasure Inside std::function</a></li><li><a href="#empty-state">Empty State and bad_function_call</a></li><li><a href="#copyability">Copyability and Move-Only Callables</a></li><li><a href="#performance">Performance and Allocation</a></li><li><a href="#invoke">std::invoke and Generalized Invocation</a></li><li><a href="#decision-table">Callable Decision Table</a></li><li><a href="#exercise">Hands-On Exercise</a></li><li><a href="#knowledge-check">Knowledge Check</a></li></ul>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/aC-aAiS5Wuc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>C++ Weekly compares lambdas, <code>std::function</code>, and function pointers, which is the central design choice in this lesson.</em></figcaption></figure>



<h2 class="wp-block-heading" id="callable-basics">What Counts as a Callable?</h2>



<p class="wp-block-paragraph">In C++, a <strong>callable</strong> is any object or expression that can be used with function-call syntax or otherwise invoked through the language&#8217;s invocation rules. A named function is callable. A function pointer is callable. A lambda creates a callable closure object. A class that overloads <code>operator()</code> becomes a function object, often called a functor. Member-function pointers can also participate when the target object is supplied.</p>



<p class="wp-block-paragraph"><code>int add(int a, int b) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return a + b;</code><br><code>}</code><br><br><code>auto multiply = [](int a, int b) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return a * b;</code><br><code>};</code><br><br><code>struct Subtract {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;int operator()(int a, int b) const {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return a - b;</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;}</code><br><code>};</code></p>



<p class="wp-block-paragraph">These three callables have different concrete types, but all can satisfy the logical signature “takes two <code>int</code> values and returns an <code>int</code>.” That common contract is what <code>std::function</code> can capture.</p>



<h2 class="wp-block-heading" id="function-signature">Reading a std::function Signature</h2>



<p class="wp-block-paragraph"><code>std::function</code> is declared in the <code>&lt;functional&gt;</code> header. Its template argument is a function type. For example, <code>std::function&lt;int(int, int)&gt;</code> means: “store any compatible callable that can be invoked with two <code>int</code> arguments and produces a result usable as an <code>int</code>.”</p>



<p class="wp-block-paragraph"><code>#include &lt;functional&gt;</code><br><br><code>std::function&lt;int(int, int)&gt; operation;</code></p>



<p class="wp-block-paragraph">The wrapper&#8217;s type stays the same even when the object assigned into it changes. That is the key abstraction. Code that receives <code>operation</code> does not need to know whether the stored callable came from a function pointer, lambda, or class object.</p>



<h2 class="wp-block-heading" id="free-functions">Free Functions and Function Pointers</h2>



<p class="wp-block-paragraph">A normal free function can initialize a compatible <code>std::function</code> directly. The wrapper stores enough information to call the target later through the requested signature.</p>



<p class="wp-block-paragraph"><code>int add(int a, int b) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return a + b;</code><br><code>}</code><br><br><code>std::function&lt;int(int, int)&gt; op = add;</code><br><br><code>int result = op(4, 5); &nbsp;// 9</code></p>



<p class="wp-block-paragraph">A raw function pointer can do this job with less machinery when only free functions or compatible noncapturing lambdas are needed. The reason to reach for <code>std::function</code> is not that it is always faster or simpler. Its advantage is that it can present one uniform owning wrapper over many callable types.</p>



<h2 class="wp-block-heading" id="lambdas">Lambdas</h2>



<p class="wp-block-paragraph">Every lambda expression creates a unique closure type. Two lambda expressions that look identical still have different concrete types. <code>std::function</code> is useful when several lambdas must be placed into the same variable, container, callback slot, or interface.</p>



<p class="wp-block-paragraph"><code>int offset = 10;</code><br><br><code>std::function&lt;int(int)&gt; transform =</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;[offset](int value) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return value + offset;</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;};</code><br><br><code>int answer = transform(5); &nbsp;// 15</code></p>



<p class="wp-block-paragraph">The lambda above captures <code>offset</code> by value. Its closure object therefore carries state. A plain function pointer cannot represent that captured state, but <code>std::function</code> can own the closure object and invoke it later.</p>



<h2 class="wp-block-heading" id="functors">Function Objects and Functors</h2>



<p class="wp-block-paragraph">A class becomes callable when it defines <code>operator()</code>. This pattern predates lambdas and remains useful when the callable needs named state, multiple member functions, custom construction, or a reusable type with explicit semantics.</p>



<p class="wp-block-paragraph"><code>struct Scale {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;int factor;</code><br><br><code>&nbsp;&nbsp;&nbsp;&nbsp;int operator()(int value) const {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return value * factor;</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;}</code><br><code>};</code><br><br><code>std::function&lt;int(int)&gt; transform = Scale{3};</code><br><code>int answer = transform(7); &nbsp;// 21</code></p>



<p class="wp-block-paragraph">The caller only sees <code>std::function&lt;int(int)&gt;</code>. The stored object&#8217;s concrete type, here <code>Scale</code>, is hidden behind the wrapper.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/xJSKk_q25oQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>C++ Weekly builds a simplified <code>std::function</code>-style implementation to expose the type-erasure mechanism underneath the public interface.</em></figcaption></figure>



<h2 class="wp-block-heading" id="type-erasure">Type Erasure Inside std::function</h2>



<p class="wp-block-paragraph">The important implementation idea is <strong>type erasure</strong>. The wrapper accepts a concrete callable type at construction time, then stores internal machinery capable of copying, destroying, and invoking that object without exposing the original type in the wrapper&#8217;s public type.</p>



<p class="wp-block-paragraph">Conceptually, the wrapper remembers two things: the callable&#8217;s stored state and a way to invoke that state using the requested function signature. Real standard-library implementations are more sophisticated, but this mental model explains why unrelated callable types can be placed into the same <code>std::function</code>.</p>



<p class="wp-block-paragraph">This flexibility has a cost. Direct calls, inline lambdas, and templates give the compiler more information about the concrete callable and often make inlining easier. <code>std::function</code> deliberately hides some of that information to gain runtime substitutability.</p>



<h2 class="wp-block-heading" id="empty-state">Empty State and std::bad_function_call</h2>



<p class="wp-block-paragraph">A default-constructed <code>std::function</code> is empty. You can test it in a Boolean context before invoking it. Calling an empty wrapper throws <code>std::bad_function_call</code>.</p>



<p class="wp-block-paragraph"><code>std::function&lt;void()&gt; task;</code><br><br><code>if (task) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;task();</code><br><code>}</code><br><br><code>// Calling task() here without checking would throw</code><br><code>// std::bad_function_call.</code></p>



<p class="wp-block-paragraph">For callback APIs, this empty state can naturally mean “no callback installed.” It is still good design to define that meaning explicitly so callers know whether absence is expected or represents an error.</p>



<h2 class="wp-block-heading" id="copyability">Copyability and Move-Only Callables</h2>



<p class="wp-block-paragraph">Traditional <code>std::function</code> requires its stored callable to satisfy the copyability rules needed by the wrapper. A lambda that owns a <code>std::unique_ptr</code> by move, for example, becomes move-only and therefore cannot be placed directly into <code>std::function</code> under the classic model.</p>



<p class="wp-block-paragraph"><code>auto ptr = std::make_unique&lt;int&gt;(42);</code><br><br><code>auto move_only = [p = std::move(ptr)]() {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return *p;</code><br><code>};</code><br><br><code>// std::function&lt;int()&gt; f = std::move(move_only);</code><br><code>// Not valid when the wrapper requires a copyable target.</code></p>



<p class="wp-block-paragraph">Modern C++ also provides <code>std::move_only_function</code> in C++23 for cases where a move-only type-erased callable wrapper is appropriate. That distinction matters in task systems, asynchronous work queues, ownership-sensitive callbacks, and code that deliberately transfers resources into a callable.</p>



<h2 class="wp-block-heading" id="performance">Performance and Allocation</h2>



<p class="wp-block-paragraph"><code>std::function</code> may add indirect-call overhead compared with a directly known callable. Implementations also commonly use a small-object optimization so sufficiently small callable objects can be stored inside the wrapper itself, avoiding a separate heap allocation. The exact internal buffer size is an implementation detail and should not be treated as portable behavior.</p>



<p class="wp-block-paragraph">The practical rule is simple: use <code>std::function</code> when its interface flexibility solves a real design problem, then measure if the call path is performance-sensitive. For a hot inner loop where the callable type is known at compile time, a template parameter or direct lambda often gives the optimizer more room.</p>



<h2 class="wp-block-heading" id="invoke">std::invoke and Generalized Invocation</h2>



<p class="wp-block-paragraph"><code>std::invoke</code>, introduced in C++17, provides a uniform way to invoke many callable forms, including ordinary callables, member-function pointers, and member-data pointers. It is a building block for generic libraries that want one invocation expression to cover multiple callable categories.</p>



<p class="wp-block-paragraph"><code>#include &lt;functional&gt;</code><br><br><code>int square(int x) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return x * x;</code><br><code>}</code><br><br><code>int result = std::invoke(square, 6); &nbsp;// 36</code></p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/z-kUhwANrIw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>C++ Weekly explains <code>std::invoke</code> and why generalized invocation matters in C++17 generic code.</em></figcaption></figure>



<h2 class="wp-block-heading" id="decision-table">Callable Decision Table</h2>



<figure class="wp-block-table"><table><thead><tr><th>Tool</th><th>Best Fit</th><th>State</th><th>Runtime Type Erasure</th><th>Typical Overhead</th></tr></thead><tbody><tr><td>Direct function</td><td>Known behavior</td><td>External/global</td><td>No</td><td>Lowest</td></tr><tr><td>Function pointer</td><td>Free functions, noncapturing lambdas</td><td>No captured object state</td><td>Limited</td><td>Low indirect call</td></tr><tr><td>Lambda / functor</td><td>Compile-time known callable</td><td>Yes</td><td>No</td><td>Often optimizable/inlinable</td></tr><tr><td><code>std::function</code></td><td>Runtime-substitutable copyable callbacks</td><td>Yes</td><td>Yes</td><td>Indirect call; possible allocation</td></tr><tr><td><code>std::move_only_function</code></td><td>Move-only callbacks in C++23</td><td>Yes</td><td>Yes</td><td>Similar abstraction cost</td></tr><tr><td>Template parameter</td><td>Maximum compile-time specialization</td><td>Yes</td><td>No</td><td>Often minimal runtime overhead</td></tr></tbody></table></figure>



<h2 class="wp-block-heading" id="callback-example">A Practical Callback Example</h2>



<p class="wp-block-paragraph"><code>#include &lt;functional&gt;</code><br><code>#include &lt;iostream&gt;</code><br><code>#include &lt;string&gt;</code><br><br><code>class Sensor {</code><br><code>public:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;void set_handler(std::function&lt;void(double)&gt; handler) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;handler_ = std::move(handler);</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;}</code><br><br><code>&nbsp;&nbsp;&nbsp;&nbsp;void publish(double value) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if (handler_) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;handler_(value);</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;}</code><br><br><code>private:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;std::function&lt;void(double)&gt; handler_;</code><br><code>};</code><br><br><code>int main() {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;Sensor sensor;</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;std::string label = "temperature";</code><br><br><code>&nbsp;&nbsp;&nbsp;&nbsp;sensor.set_handler([label](double value) {</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::cout &lt;&lt; label &lt;&lt; ": " &lt;&lt; value &lt;&lt; '\n';</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;});</code><br><br><code>&nbsp;&nbsp;&nbsp;&nbsp;sensor.publish(72.5);</code><br><code>}</code></p>



<p class="wp-block-paragraph">This interface does not care what concrete callback type the caller supplies. The object only requires something compatible with <code>void(double)</code>. That makes <code>std::function</code> especially useful at runtime-configurable boundaries such as event handlers, UI callbacks, schedulers, hardware abstractions, test hooks, and plugin interfaces.</p>



<h2 class="wp-block-heading" id="common-mistakes">Common Mistakes</h2>



<ul class="wp-block-list"><li>Using <code>std::function</code> automatically when a template or direct lambda would be simpler.</li><li>Calling an empty wrapper without checking it first.</li><li>Capturing references in a lambda that outlive the referenced objects.</li><li>Assuming every callable fits inside the implementation&#8217;s small-object buffer.</li><li>Expecting classic <code>std::function</code> to store move-only callables.</li><li>Forgetting that type erasure can reduce opportunities for inlining.</li><li>Using a raw function pointer when captured state is actually required.</li></ul>



<h2 class="wp-block-heading" id="exercise">Hands-On Exercise</h2>



<ol class="wp-block-list"><li>Create <code>std::function&lt;int(int, int)&gt; op</code>.</li><li>Assign a free <code>add</code> function and call <code>op(4, 6)</code>.</li><li>Replace it with a lambda that multiplies the two inputs.</li><li>Create a <code>Subtract</code> functor and assign that object to the same wrapper.</li><li>Print the result after every replacement.</li><li>Create an empty <code>std::function&lt;void()&gt;</code> and verify its Boolean state before invocation.</li><li>Add a capturing lambda that stores an offset and observe that the wrapper can preserve that state.</li><li>Rewrite one stage using a template parameter instead of <code>std::function</code> and compare the interface.</li><li>Use <code>std::invoke</code> on one of the callables.</li><li>Explain which design you would choose for a hot inner loop and which you would choose for a runtime-configurable callback registry.</li></ol>



<h2 class="wp-block-heading" id="knowledge-check">Knowledge Check</h2>



<ol class="wp-block-list"><li>Which header defines <code>std::function</code>?</li><li>What does <code>std::function&lt;int(double)&gt;</code> describe?</li><li>Why can a capturing lambda be stored in <code>std::function</code> but not represented by a plain function pointer?</li><li>What is type erasure in this context?</li><li>What happens when an empty <code>std::function</code> is invoked?</li><li>Why can <code>std::function</code> be slower than a direct lambda call?</li><li>What is small-object optimization?</li><li>When would a template parameter be preferable?</li><li>What problem does <code>std::move_only_function</code> address?</li><li>What does <code>std::invoke</code> provide?</li></ol>



<h3 class="wp-block-heading" id="knowledge-check-answers">Knowledge Check Answers</h3>

<ol class="wp-block-list"><li><code>&lt;functional&gt;</code>.</li><li>A callable wrapper that accepts one <code>double</code> argument and returns a result usable as an <code>int</code>.</li><li>A capturing lambda owns closure state; a raw function pointer only identifies executable function code and cannot carry that capture object.</li><li>Hiding the concrete callable type behind a stable invocation interface.</li><li>It throws <code>std::bad_function_call</code>.</li><li>Type erasure generally introduces an indirect call and can reduce compile-time visibility for inlining; some targets may also require dynamic allocation.</li><li>An implementation technique that stores sufficiently small callable objects inside the wrapper rather than allocating separate heap storage.</li><li>When the callable type can stay known at compile time and maximum specialization or optimization is desirable.</li><li>It provides a standardized type-erased wrapper that can own move-only callables.</li><li>A uniform invocation mechanism for functions, function objects, member-function pointers, and related callable forms.</li></ol>



<h2 class="wp-block-heading" id="references">References</h2>



<p class="wp-block-paragraph">Primary technical references: <a href="https://en.cppreference.com/w/cpp/utility/functional/function"><strong>cppreference — std::function</strong></a>, <a href="https://en.cppreference.com/w/cpp/utility/functional/invoke"><strong>cppreference — std::invoke</strong></a>, and <a href="https://en.cppreference.com/w/cpp/utility/functional/move_only_function"><strong>cppreference — std::move_only_function</strong></a>. The video references above come from the verified C++ Weekly channel.</p>



<h2 class="wp-block-heading" id="key-takeaway">Key Takeaway</h2>



<p class="wp-block-paragraph"><strong><code>std::function</code> trades some compile-time visibility for a clean runtime-polymorphic callback interface.</strong> Use it when unrelated callable types genuinely need to cross the same runtime boundary. Keep direct calls, lambdas, or templates when the concrete callable type can remain known and the extra abstraction is unnecessary.</p>



<p class="wp-block-paragraph"><strong>Rotation next:</strong> Semiconductor Technician.</p>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong><br>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code for 5,000 sats." class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition.</em></p>
