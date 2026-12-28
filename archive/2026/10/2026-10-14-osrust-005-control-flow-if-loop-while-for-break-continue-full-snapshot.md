---
title: "OSRust.005: Control Flow — if, loop, while, for, break, and continue"
date: 2026-10-14
published: "2026-10-14T20:06:05"
modified: "2026-10-14T21:01:02"
wordpress_post_id: 25249
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/14/osrust-005-control-flow-if-loop-while-for-break-continue/"
featured_media_id: 25241
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Elementary Overview</h2>



<p class="wp-block-paragraph"><strong>Control flow decides which code runs, how many times it runs, and when execution leaves a repeated block.</strong> Rust provides <code>if</code> expressions for decisions and three primary loop forms: <code>loop</code>, <code>while</code>, and <code>for</code>. Rust also makes several of these constructs expressions, so they can produce values rather than merely controlling execution.</p>



<p class="wp-block-paragraph">This lesson follows <a href="https://bitcoinversus.tech/2026/10/14/osrust-004-functions-parameters-expressions-return-values/"><strong>OSRust.004: Functions, Parameters, Expressions, and Return Values</strong></a>. That lesson established Rust’s expression-oriented model. Control flow extends that model: an <code>if</code> block can produce a value, and a <code>loop</code> can return a value through <code>break</code>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/2w_FTiD74JI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Francesco Ciulla walks through Rust if expressions, loop, while, for, and basic control-flow exercises.</em></figcaption></figure>



<h2 class="wp-block-heading">Learning Objectives</h2>



<ul class="wp-block-list"><li>Use <code>if</code>, <code>else if</code>, and <code>else</code>.</li><li>Explain why Rust requires an <code>if</code> condition to evaluate to <code>bool</code>.</li><li>Use an <code>if</code> expression to assign a value.</li><li>Create unconditional repetition with <code>loop</code>.</li><li>Return a value from <code>loop</code> using <code>break value</code>.</li><li>Repeat while a Boolean condition is true with <code>while</code>.</li><li>Iterate safely through collections and ranges with <code>for</code>.</li><li>Skip an iteration with <code>continue</code>.</li><li>Exit nested loops using labels.</li><li>Choose the clearest loop form for a given problem.</li></ul>



<h2 class="wp-block-heading">if Is an Expression</h2>



<p class="wp-block-paragraph">Rust begins a conditional branch with <code>if</code>. The condition must evaluate to a Boolean value. Rust does not automatically reinterpret integers such as <code>0</code> or <code>1</code> as false or true, so comparisons must be explicit.</p>



<pre class="wp-block-code"><code>fn main() {
    let temperature = 78;

    if temperature &gt; 85 {
        println!("Cooling alert");
    } else if temperature &gt; 75 {
        println!("Warm");
    } else {
        println!("Normal");
    }
}</code></pre>



<p class="wp-block-paragraph">The first true branch runs and the remaining branches are skipped. Conditions can combine comparisons with Boolean operators such as <code>&amp;&amp;</code>, <code>||</code>, and <code>!</code>.</p>



<h2 class="wp-block-heading">Assigning a Value with if</h2>



<p class="wp-block-paragraph">Because <code>if</code> is an expression, its result can be assigned directly to a variable. Every branch that can produce the result must have a compatible type.</p>



<pre class="wp-block-code"><code>fn main() {
    let online = true;

    let status = if online {
        "running"
    } else {
        "offline"
    };

    println!("{status}");
}</code></pre>



<p class="wp-block-paragraph">If one branch returned a string slice and the other returned an integer, the compiler would reject the assignment because one expression cannot have two incompatible result types. This builds directly on the type system introduced in <a href="https://bitcoinversus.tech/2026/10/10/osrust-003-scalar-and-compound-data-types-integers-floats-bool-char-tuples-arrays-and-type-annotations/"><strong>OSRust.003: Scalar and Compound Data Types</strong></a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ugrXgIZSYkU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>A focused Rust tutorial demonstrates if, loop, while, and for control flow.</em></figcaption></figure>



<h2 class="wp-block-heading">Unconditional Repetition with loop</h2>



<p class="wp-block-paragraph">The <code>loop</code> keyword repeats a block indefinitely until execution reaches a <code>break</code>, a function returns, the process exits, or another diverging operation occurs. It communicates intentional indefinite repetition more clearly than writing an artificial always-true condition.</p>



<pre class="wp-block-code"><code>fn main() {
    let mut attempts = 0;

    loop {
        attempts += 1;
        println!("Attempt {attempts}");

        if attempts == 3 {
            break;
        }
    }
}</code></pre>



<h2 class="wp-block-heading">Returning a Value from loop</h2>



<p class="wp-block-paragraph">Rust’s <code>loop</code> is an expression and can return a value. Supply that value after <code>break</code>, then assign the loop expression to a variable.</p>



<pre class="wp-block-code"><code>fn main() {
    let mut counter = 0;

    let result = loop {
        counter += 1;

        if counter == 10 {
            break counter * 2;
        }
    };

    println!("{result}");
}</code></pre>



<p class="wp-block-paragraph">This prints <code>20</code>. The value after <code>break</code> becomes the value of the entire <code>loop</code> expression. That pattern is useful when repetition searches for, computes, or waits for a value before continuing.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/rust/comments/obnlv8/some_neat_rust_syntax_loop_break_match/">Some neat Rust syntax: loop &#43; break match</a><br> by<a href="https://www.reddit.com/user/RedditMattstir/">u/RedditMattstir</a> in<a href="https://www.reddit.com/r/rust/">rust</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Rust developers discuss the useful combination of loop, break values, match, and continue in real programs.</em></figcaption></figure>



<h2 class="wp-block-heading">Conditional Repetition with while</h2>



<p class="wp-block-paragraph">A <code>while</code> loop repeats only while its condition evaluates to <code>true</code>. It is appropriate when the number of iterations is not fixed in advance but the continuation condition is easy to state.</p>



<pre class="wp-block-code"><code>fn main() {
    let mut countdown = 3;

    while countdown != 0 {
        println!("{countdown}!");
        countdown -= 1;
    }

    println!("LIFTOFF");
}</code></pre>



<p class="wp-block-paragraph">Compared with manually combining <code>loop</code>, <code>if</code>, and <code>break</code>, <code>while</code> makes the controlling condition visible at the top of the loop.</p>



<h2 class="wp-block-heading">Iterating with for</h2>



<p class="wp-block-paragraph"><code>for</code> is usually the clearest choice for traversing a collection or known range. It avoids manual indexing and lets Rust’s iterator system drive each iteration.</p>



<pre class="wp-block-code"><code>fn main() {
    let temperatures = [68, 71, 74, 79];

    for reading in temperatures {
        println!("{reading} F");
    }
}</code></pre>



<p class="wp-block-paragraph">This approach is safer and clearer than maintaining a separate integer index for a simple traversal. The loop receives each item from the collection in sequence.</p>



<h2 class="wp-block-heading">Ranges</h2>



<p class="wp-block-paragraph">Ranges work naturally with <code>for</code>. The expression <code>1..5</code> produces 1 through 4, while <code>1..=5</code> includes 5.</p>



<pre class="wp-block-code"><code>fn main() {
    for rack in 1..=5 {
        println!("Checking rack {rack}");
    }

    for number in (1..=3).rev() {
        println!("{number}!");
    }
}</code></pre>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/x9EPnbIQgvM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Code of the Future demonstrates Rust conditions, while loops, for ranges, and collection iteration.</em></figcaption></figure>



<h2 class="wp-block-heading">Skipping Work with continue</h2>



<p class="wp-block-paragraph"><code>continue</code> immediately ends the current iteration and returns control to the loop head. In a <code>for</code> loop, iteration proceeds to the next item.</p>



<pre class="wp-block-code"><code>fn main() {
    for port in 1..=8 {
        if port == 4 {
            continue;
        }

        println!("Testing port {port}");
    }
}</code></pre>



<p class="wp-block-paragraph">Port 4 is skipped, while the remaining ports continue normally. Use <code>continue</code> when the current item should be ignored without terminating the entire loop.</p>



<h2 class="wp-block-heading">Breaking and Continuing Nested Loops with Labels</h2>



<p class="wp-block-paragraph">By default, <code>break</code> and <code>continue</code> affect the innermost enclosing loop. Rust lets you label loops with a leading apostrophe so nested control flow can target a specific outer loop.</p>



<p class="wp-block-paragraph">fn main() {<br>&nbsp;&nbsp;&nbsp;&nbsp;&#8216;rack_scan: for rack in 1..=3 {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for port in 1..=4 {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;println!(&#8220;rack {rack}, port {port}&#8221;);<br><br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if rack == 2 &amp;&amp; port == 3 {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break &#8216;rack_scan;<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br>&nbsp;&nbsp;&nbsp;&nbsp;}<br>}</p>



<p class="wp-block-paragraph">The labeled <code>break</code> exits the outer <code>rack_scan</code> loop immediately. A labeled <code>continue</code> can similarly skip directly to the next iteration of a selected outer loop.</p>



<h2 class="wp-block-heading">Choosing the Right Loop</h2>



<ul class="wp-block-list"><li>Use <code>for</code> when iterating through a collection, iterator, or known range.</li><li>Use <code>while</code> when repetition is governed by a Boolean condition.</li><li>Use <code>loop</code> when repetition is intentionally open-ended and exit conditions occur inside the body.</li><li>Use <code>break value</code> when a <code>loop</code> is computing or searching for a value.</li><li>Use <code>continue</code> when one iteration should be skipped but repetition should continue.</li><li>Use labels sparingly when nested loops require explicit control of an outer loop.</li></ul>



<h2 class="wp-block-heading">Mini Lab</h2>



<ol class="wp-block-list"><li>Create a project with <code>cargo new control_flow_lab</code>.</li><li>Use an <code>if</code> expression to classify a temperature as <code>"normal"</code>, <code>"warm"</code>, or <code>"hot"</code>.</li><li>Use <code>loop</code> with <code>break value</code> to calculate a result after five iterations.</li><li>Create a countdown with <code>while</code>.</li><li>Create an array of five device names and iterate through it with <code>for</code>.</li><li>Use a range from 1 through 10 and skip even values with <code>continue</code>.</li><li>Create nested rack-and-port loops and exit the outer loop with a label when a target rack and port are found.</li><li>Run <code>cargo fmt</code>, <code>cargo check</code>, and <code>cargo run</code>.</li></ol>



<h2 class="wp-block-heading">Knowledge Check</h2>



<ol class="wp-block-list"><li>What type must an <code>if</code> condition evaluate to?</li><li>Can an <code>if</code> expression produce a value?</li><li>What does <code>loop</code> do by default?</li><li>How can a <code>loop</code> return a value?</li><li>When is <code>while</code> appropriate?</li><li>Why is <code>for</code> usually preferable to manual indexing for simple collection traversal?</li><li>What does <code>continue</code> do?</li><li>Which loop does an unlabeled <code>break</code> exit?</li><li>What problem do loop labels solve?</li></ol>



<h3 class="wp-block-heading">Answers</h3>



<ol class="wp-block-list"><li><code>bool</code>.</li><li>Yes. All result-producing branches must have compatible types.</li><li>It repeats indefinitely.</li><li>Use <code>break value</code> and assign the loop expression.</li><li>When repetition should continue while a Boolean condition remains true.</li><li>It expresses iteration directly and avoids unnecessary manual index management.</li><li>It skips the remainder of the current iteration and starts the next one.</li><li>The innermost enclosing loop.</li><li>They let <code>break</code> or <code>continue</code> target a specific loop in nested control flow.</li></ol>



<h2 class="wp-block-heading">Previous Related Lessons</h2>



<ul class="wp-block-list"><li><a href="https://bitcoinversus.tech/2026/10/14/osrust-004-functions-parameters-expressions-return-values/"><strong>OSRust.004: Functions, Parameters, Expressions, and Return Values</strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/10/osrust-003-scalar-and-compound-data-types-integers-floats-bool-char-tuples-arrays-and-type-annotations/"><strong>OSRust.003: Scalar and Compound Data Types</strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/09/osrust-002-variables-let-mut-constants-shadowing-scope-type-inference/"><strong>OSRust.002: Variables</strong></a></li></ul>



<h2 class="wp-block-heading">Primary References</h2>



<ul class="wp-block-list"><li><a href="https://doc.rust-lang.org/book/ch03-05-control-flow.html"><strong>The Rust Programming Language — Control Flow</strong></a></li><li><a href="https://doc.rust-lang.org/reference/expressions/loop-expr.html"><strong>The Rust Reference — Loop Expressions</strong></a></li><li><a href="https://doc.rust-lang.org/rust-by-example/flow_control/while.html"><strong>Rust By Example — while</strong></a></li></ul>



<h2 class="wp-block-heading">Elementary Conclusion</h2>



<p class="wp-block-paragraph">Rust control flow is structured around explicit Boolean decisions and expressive loops. Use <code>if</code> to choose a path, <code>for</code> to traverse data, <code>while</code> to repeat under a condition, and <code>loop</code> when exit logic belongs inside the body. Once <code>break</code>, <code>continue</code>, values, ranges, and labels are understood, these constructs become the foundation for larger Rust programs.</p>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong><br>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>



<figure class="wp-block-image size-full" style="text-align:center"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code for 5,000 sats." class="wp-image-24043" style="width:72vw;max-width:1170px;height:auto;display:block;margin-left:auto;margin-right:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition.</em></p>
