---
title: "OSRust.001: What Is Rust? — rustup, rustc, Cargo, Ownership, and Your First Program"
date: "2026-10-09T07:59:26"
wordpress_id: 22492
slug: "osrust-001-what-is-rust-rustup-rustc-cargo-ownership-first-program"
canonical_url: "https://bitcoinversus.tech/2026/10/09/osrust-001-what-is-rust-rustup-rustc-cargo-ownership-first-program/"
author: 233334105
categories: [44329]
featured_media: 22490
---

<p class="wp-block-paragraph">Rust is a compiled programming language designed to help developers build fast software while catching many memory and concurrency mistakes before a program runs. If you have already seen <a href="https://bitcoinversus.tech/2026/10/08/osgo-001-what-is-go-packages-toolchain-go-run-go-build-first-program/">Go</a>, <a href="https://bitcoinversus.tech/2026/10/08/osjavascript-001-what-is-javascript-where-it-runs-what-it-does-first-console-log/">JavaScript</a>, <a href="https://bitcoinversus.tech/2026/10/08/osjava-001-what-is-java-source-code-bytecode-jvm-jdk-first-program/">Java</a>, or <a href="https://bitcoinversus.tech/2026/10/08/oszig-001-what-is-zig-source-files-toolchain-first-program/">Zig</a>, Rust belongs in the same broad family of tools used to turn source code into working software, but it has its own unusually strict approach to memory safety.</p>



<p class="wp-block-paragraph">This first lesson stays deliberately foundational. You will learn what Rust is, what <code>rustup</code>, <code>rustc</code>, and Cargo do, how a Rust project is laid out, how to compile and run a small program, and why the word <em>ownership</em> appears so often when people talk about Rust.</p>



<h2 class="wp-block-heading">1. The Big Picture: Source Code → Compiler → Program</h2>



<p class="wp-block-paragraph">You write Rust source code in files that normally end in <code>.rs</code>. A compiler reads that source code, checks it, and produces machine code that your computer can execute. This is different from languages that are commonly run through an interpreter or virtual machine. Rust is normally compiled ahead of time into a native executable.</p>



<p class="wp-block-paragraph">The idea is simple: you write human-readable instructions, the compiler performs a large amount of checking, and the finished binary runs directly on the target operating system. If you want a refresher on how software tools find commands such as compilers, review <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-path-environment-variable-windows-linux/">the PATH environment variable</a>. If you want a broader view of why editors color code differently, see <a href="https://bitcoinversus.tech/2026/10/08/what-is-syntax-highlighting-why-code-editors-use-different-colors/">syntax highlighting</a>.</p>



<h2 class="wp-block-heading">2. The Three Tools You Should Know First</h2>



<p class="wp-block-paragraph">Rust beginners will quickly meet three names: <code>rustup</code>, <code>rustc</code>, and <code>cargo</code>. They are related, but they are not the same thing.</p>



<ul class="wp-block-list"><li><strong>rustup</strong> manages Rust toolchains. It installs Rust, lets you update it, and can switch between toolchain versions.</li><li><strong>rustc</strong> is the Rust compiler. It turns a Rust source file into an executable or library.</li><li><strong>Cargo</strong> is Rust’s project, build, dependency, and package-management tool. In real projects, you will use Cargo constantly.</li></ul>



<p class="wp-block-paragraph">The official <a href="https://doc.rust-lang.org/book/ch01-01-installation.html">Rust installation guide</a> recommends installing through <code>rustup</code>. After installation, verify the toolchain with:</p>



<pre class="wp-block-code"><code>rustc --version
cargo --version
rustup --version</code></pre>



<p class="wp-block-paragraph">If each command prints version information, the core toolchain is available. Rust development also works naturally with <a href="https://bitcoinversus.tech/2026/10/08/what-is-git-github-version-control-commits-branches/">Git and GitHub</a>; Cargo can even initialize a Git repository when you create a new project.</p>



<h2 class="wp-block-heading">3. Your First Rust Program</h2>



<p class="wp-block-paragraph">Create a file named <code>main.rs</code> and enter:</p>



<pre class="wp-block-code"><code>fn main() {
    println!("Hello, Rust!");
}</code></pre>



<p class="wp-block-paragraph"><code>fn</code> declares a function. The function named <code>main</code> is the starting point of an executable Rust program. <code>println!</code> prints a line of text. The exclamation mark is meaningful: <code>println!</code> is a macro rather than an ordinary function.</p>



<p class="wp-block-paragraph">You can compile this tiny file directly with <code>rustc</code>:</p>



<pre class="wp-block-code"><code>rustc main.rs</code></pre>



<p class="wp-block-paragraph">Then run the executable. On Linux or macOS:</p>



<pre class="wp-block-code"><code>./main</code></pre>



<p class="wp-block-paragraph">On Windows PowerShell:</p>



<pre class="wp-block-code"><code>.\main.exe</code></pre>



<p class="wp-block-paragraph">The output should be:</p>



<pre class="wp-block-code"><code>Hello, Rust!</code></pre>



<h2 class="wp-block-heading">4. Why Cargo Becomes the Normal Workflow</h2>



<p class="wp-block-paragraph">Compiling one file with <code>rustc</code> is useful for learning, but real programs need source directories, dependencies, repeatable builds, tests, and configuration. Cargo organizes those pieces. The official <a href="https://doc.rust-lang.org/cargo/getting-started/first-steps.html">Cargo Book</a> introduces this workflow directly.</p>



<pre class="wp-block-code"><code>cargo new hello_rust
cd hello_rust
cargo run</code></pre>



<p class="wp-block-paragraph"><code>cargo new</code> creates a project directory. Inside it, <code>Cargo.toml</code> is the project manifest and <code>src/main.rs</code> contains the starting source file. <code>cargo run</code> compiles the project if necessary and then launches it.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_RfxLg6K9oE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>This walkthrough demonstrates the same beginner Cargo workflow: create a Rust project, compile it, and run a “Hello World” program.</em></p>



<p class="wp-block-paragraph">Cargo also creates a <code>target</code> directory for build output. As projects grow, dependencies are declared in <code>Cargo.toml</code>, and Cargo resolves, downloads, and builds them. This is the Rust equivalent of the package-and-toolchain workflow you saw in <a href="https://bitcoinversus.tech/2026/10/08/osgo-001-what-is-go-packages-toolchain-go-run-go-build-first-program/">OSGo.001</a>, although the exact commands and project conventions differ.</p>



<h2 class="wp-block-heading">5. What Makes Rust Different: Ownership</h2>



<p class="wp-block-paragraph">Rust’s signature idea is <strong>ownership</strong>. Ownership is a set of compile-time rules that helps Rust manage memory safely without requiring a garbage collector for normal memory management. At a high level, every value has an owner, and Rust tracks when ownership moves or when code temporarily borrows access to a value.</p>



<p class="wp-block-paragraph">For a first example, use a heap-allocated <code>String</code>:</p>



<pre class="wp-block-code"><code>fn main() {
    let a = String::from("hash");
    let b = a;

    println!("{b}");
}</code></pre>



<p class="wp-block-paragraph">After <code>let b = a;</code>, ownership of that <code>String</code> moves from <code>a</code> to <code>b</code>. Rust prevents you from using <code>a</code> as if it still owned the same allocation. That rule helps prevent classes of mistakes where multiple parts of a program might otherwise believe they are responsible for the same resource.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="576" data-attachment-id="22491" data-permalink="https://bitcoinversus.tech/osrust-001-ownership-body/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?fit=1200%2C675&amp;ssl=1" data-orig-size="1200,675" data-comments-opened="1" data-image-title="OSRust.001 Ownership Diagram" data-image-description="&lt;p&gt;Original BitcoinVersus.Tech diagram for OSRust.001 explaining ownership and move semantics.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Rust ownership makes one variable responsible for a value at a time; moves transfer that responsibility before runtime.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?resize=1024%2C576&#038;ssl=1" alt="Diagram showing a Rust String value moving from variable a to variable b, with b becoming the active owner." class="wp-image-22491" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osrust-001-ownership-body.jpg?resize=1024%2C576&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Rust ownership makes one variable responsible for a value at a time; moves transfer that responsibility before runtime.</em></figcaption></figure>



<p class="wp-block-paragraph">This diagram is intentionally simplified. Later Rust lessons will separate three ideas that beginners often mix together: <strong>moving</strong> a value, <strong>borrowing</strong> it through a reference, and deciding how long a reference may remain valid. For now, remember the central idea: Rust tries to prove that memory use is valid before producing the executable.</p>



<p class="wp-block-paragraph">If the term “memory” feels abstract, compare it with <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-virtual-memory-ram-pagefile-swap-page-faults/">virtual memory</a>. Virtual memory explains how an operating system presents memory to processes; Rust ownership is a language-level rule system for how your program may use values and references inside that process.</p>



<h2 class="wp-block-heading">6. Rust Tries to Make Compiler Errors Useful</h2>



<p class="wp-block-paragraph">A strict compiler can feel annoying at first because it rejects code that another language might accept. Rust’s philosophy is that a clear error during development is often cheaper than a mysterious crash, data race, or memory corruption problem after deployment. The compiler therefore explains many ownership, type, and lifetime mistakes in detail.</p>



<p class="wp-block-paragraph">The language and tooling also keep evolving. BitcoinVersus recently covered <a href="https://bitcoinversus.tech/2026/10/03/rust-1-99-c-variadic-functions-cargo-ci-llvm-23/">Rust 1.99 and Cargo improvements</a>, while the broader Rust community continues discussing future type-system and correctness features.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">2. Yoshua Wuyts outlines his vision for Rust: improving effects support, adding substructural (linear/ordered) types, and refinement types for correctness guarantees. <a href="https://t.co/hquyribwAp">https://t.co/hquyribwAp</a></p>&mdash; Rust Bytes 🦀 (@rustaceans_rs) <a href="https://x.com/rustaceans_rs/status/2031342633742651496?ref_src=twsrc%5Etfw">March 10, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>This Rust Bytes post highlights ongoing community discussion about stronger correctness-oriented language features.</em></p>



<h2 class="wp-block-heading">7. A Small Practice Workflow</h2>



<p class="wp-block-paragraph">Run this sequence in a terminal:</p>



<pre class="wp-block-code"><code>cargo new ownership_demo
cd ownership_demo
cargo run</code></pre>



<p class="wp-block-paragraph">Then open <code>src/main.rs</code> and replace its contents with:</p>



<pre class="wp-block-code"><code>fn main() {
    let miner = String::from("S21");
    let active_miner = miner;

    println!("Active miner: {active_miner}");
}</code></pre>



<p class="wp-block-paragraph">Run <code>cargo run</code> again. Next, add <code>println!("{miner}");</code> after the move and compile. Read the compiler message carefully. Do not treat the error as failure; the error is the lesson. Rust is showing you exactly where the old owner became invalid.</p>



<h2 class="wp-block-heading">8. Exercises</h2>



<ol class="wp-block-list"><li>Create a new Cargo project named <code>first_rust_lab</code>.</li><li>Change the program so it prints your own sentence.</li><li>Run <code>cargo build</code>, then locate the generated executable inside the <code>target</code> directory.</li><li>Open <code>Cargo.toml</code> and identify the package name, version, and Rust edition.</li><li>Create a <code>String</code>, move it into a second variable, then intentionally try to use the first variable again. Record the compiler’s explanation.</li><li>Run <code>cargo check</code>. Compare how quickly it checks the project with a full build.</li></ol>



<h2 class="wp-block-heading">9. Knowledge Check</h2>



<ol class="wp-block-list"><li>What file extension is normally used for Rust source files?</li><li>What is the role of <code>rustup</code>?</li><li>What is the role of <code>rustc</code>?</li><li>What is Cargo used for?</li><li>Which function starts a normal Rust executable?</li><li>Why does <code>println!</code> end with an exclamation mark?</li><li>What happens to a <code>String</code> when ownership moves from variable <code>a</code> to variable <code>b</code>?</li><li>Why is Rust willing to reject code at compile time?</li></ol>



<h2 class="wp-block-heading">Answers</h2>



<ol class="wp-block-list"><li><code>.rs</code>.</li><li>It installs and manages Rust toolchains and versions.</li><li>It is the Rust compiler.</li><li>It creates projects, manages dependencies, builds, checks, tests, and runs Rust code.</li><li><code>main</code>.</li><li>Because <code>println!</code> is a macro.</li><li><code>b</code> becomes the owner and <code>a</code> can no longer be used as though it still owns that value.</li><li>To catch many correctness and memory-safety problems before the program runs.</li></ol>



<h2 class="wp-block-heading">10. What You Should Remember</h2>



<p class="wp-block-paragraph">Rust source code normally lives in <code>.rs</code> files. <code>rustup</code> manages the toolchain, <code>rustc</code> is the compiler, and Cargo is the normal project workflow. A Rust executable starts in <code>main</code>. The language’s defining beginner concept is ownership: Rust tracks who is responsible for each value so it can reject many unsafe memory patterns at compile time.</p>



<p class="wp-block-paragraph">Next in this Rust sequence: borrowing and references — how Rust lets code use a value without taking ownership of it.</p>
