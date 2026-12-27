---
title: "OSC.002: C Variables and Integer Types — char, int, signed, unsigned, sizeof, and Memory Representation"
date: 2026-10-10
published: "2026-10-10T08:17:14"
modified: "2026-10-10T08:17:14"
wordpress_post_id: 23090
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/osc-002-c-variables-and-integer-types-char-int-signed-unsigned-sizeof-and-memory-representation/"
featured_media_id: 23083
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Elementary Overview</h2>



<p class="wp-block-paragraph">A C variable is a named object with a type. The type tells the compiler how the stored bits should be interpreted, what operations are valid, how much storage the object requires, and what range of values it can represent. This lesson continues directly from <a href="https://bitcoinversus.tech/2026/10/09/osc-001-c-compiler-toolchain-gcc-preprocessing-compilation-assembly-linking-first-build/"><strong>OSC.001: C Compiler and Toolchain</strong></a> and moves from building a C program to understanding the data inside it.</p>



<p class="wp-block-paragraph">The central idea is simple: <strong>a variable name is not the value itself</strong>. It is a source-code name associated with an object whose bytes live somewhere in memory while the program runs. An <code>int</code>, <code>unsigned int</code>, and <code>char</code> can all occupy memory, but their types cause the compiler to interpret and manipulate those bits differently.</p>



<h2 class="wp-block-heading">Learning Objectives</h2>



<ul class="wp-block-list"><li>Declare, define, initialize, assign, and read basic C variables.</li><li>Distinguish <code>char</code>, <code>signed char</code>, <code>unsigned char</code>, <code>short</code>, <code>int</code>, <code>long</code>, and <code>long long</code>.</li><li>Explain what <code>signed</code> and <code>unsigned</code> change.</li><li>Use integer and character literals correctly.</li><li>Use <code>sizeof</code> and understand why its result has type <code>size_t</code>.</li><li>Read integer limits from <code>&lt;limits.h&gt;</code> instead of assuming machine-specific ranges.</li><li>Connect source-level variables to bytes, binary values, RAM, and CPU operations.</li><li>Avoid common errors involving uninitialized variables, format specifiers, narrowing, and signed/unsigned comparisons.</li></ul>



<h2 class="wp-block-heading">Declaring and Initializing Variables</h2>



<p class="wp-block-paragraph">A declaration introduces a name and type. Initialization gives the object its first value. Assignment changes the value later. Keeping those ideas separate makes compiler diagnostics easier to understand.</p>



<pre class="wp-block-code"><code>int count = 42;
char grade = 'A';
unsigned int packets = 60000U;

count = 43;</code></pre>



<p class="wp-block-paragraph">In the example, <code>count</code> is an <code>int</code>, <code>grade</code> is a <code>char</code>, and <code>packets</code> is an <code>unsigned int</code>. The <code>U</code> suffix marks the integer literal as unsigned. The final statement is assignment, not initialization, because <code>count</code> already exists.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/095-FhBO8xE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>kudvenkat — Variables in C: declaration, definition, initialization, assignment, and why automatic variables should not be read before a value has been established.</em></figcaption></figure>



<h2 class="wp-block-heading">Initialize Automatic Variables Before Reading Them</h2>



<p class="wp-block-paragraph">An automatic local variable without an initializer does not automatically become zero. Reading an indeterminate value can produce meaningless output and can invoke undefined behavior. A beginner-safe habit is to initialize variables at the point where a sensible initial value is known.</p>



<pre class="wp-block-code"><code>int total = 0;      // known initial value
int samples = 0;    // known initial value</code></pre>



<p class="wp-block-paragraph">This rule becomes especially important in embedded systems, drivers, networking code, firmware, and hardware-control software because an uninitialized value may influence a register write, array index, packet length, or control decision.</p>



<h2 class="wp-block-heading">C Integer Types Form a Family</h2>



<p class="wp-block-paragraph">C does not define one universal integer size. The language provides a family of integer types: <code>char</code>, <code>short</code>, <code>int</code>, <code>long</code>, and <code>long long</code>, together with signed and unsigned forms. The exact sizes are implementation-dependent within requirements imposed by the C standard.</p>



<pre class="wp-block-code"><code>signed char temperature_delta = -12;
unsigned char status_byte = 255;
short offset = -32000;
int count = 42;
unsigned int mask = 0xFFU;
long distance = 1000000L;
long long timestamp = 9000000000LL;</code></pre>



<p class="wp-block-paragraph">A common desktop system uses 8-bit bytes, 16-bit <code>short</code>, 32-bit <code>int</code>, and 64-bit <code>long long</code>, but portable C code should not hard-code those assumptions unless the target platform is intentionally fixed. When exact-width integers are required, later lessons will introduce <code>&lt;stdint.h&gt;</code> types such as <code>uint32_t</code>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/HNCah1vFqCs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>kudvenkat — C <code>char</code> and <code>int</code> data types with signed and unsigned modifiers.</em></figcaption></figure>



<h2 class="wp-block-heading">Signed Versus Unsigned</h2>



<p class="wp-block-paragraph">A signed integer type can represent negative and nonnegative values. An unsigned integer type represents only nonnegative values and therefore uses its available value bits for a range beginning at zero. Unsigned arithmetic also has precisely defined modulo behavior, which is useful for bit manipulation, counters, masks, checksums, hardware registers, and some low-level protocols.</p>



<p class="wp-block-paragraph">Unsigned does not mean “better” or “safer.” Mixing signed and unsigned expressions can trigger conversions that surprise beginners. Compiler warnings should remain enabled so suspicious comparisons and conversions are visible during development.</p>



<pre class="wp-block-code"><code>gcc -std=c17 -Wall -Wextra -Wpedantic variables.c -o variables</code></pre>



<p class="wp-block-paragraph">Warnings are part of the engineering workflow. A clean build with strong warnings is more informative than a build that merely produces an executable.</p>



<h2 class="wp-block-heading"><code>char</code> Is an Integer Type</h2>



<p class="wp-block-paragraph">A C <code>char</code> stores an integer value that is commonly used to represent a character code. The character literal <code>'A'</code> is therefore connected to a numeric value in the execution character set. On ASCII-compatible systems, <code>'A'</code> is 65, but portable source should normally use the character literal rather than hard-coding the numeric code when the intent is a character.</p>



<pre class="wp-block-code"><code>char grade = 'A';

printf("grade as character = %c\n", grade);
printf("grade as integer   = %d\n", grade);</code></pre>



<p class="wp-block-paragraph">Plain <code>char</code> is a distinct type, and whether it behaves as signed or unsigned for values outside the basic character range depends on the implementation. Code that requires an explicitly signed one-byte integer-like type should use <code>signed char</code>; code that requires explicitly nonnegative byte values should use <code>unsigned char</code>.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/C_Programming/comments/1b3rqi8/why_do_some_compilers_define_char_to_be_signed/">Why do some compilers define char to be signed while others as unsigned?</a><br> by<a href="https://www.reddit.com/user/bakermoth/">u/bakermoth</a> in<a href="https://www.reddit.com/r/C_Programming/">C_Programming</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>r/C_Programming discussion: why plain <code>char</code> can be signed on one target and unsigned on another, and why portable code should avoid assuming its signedness.</em></figcaption></figure>



<h2 class="wp-block-heading">Variables Become Bytes in Memory</h2>



<p class="wp-block-paragraph">At runtime, a variable occupies storage and its value is encoded into bits. The CPU loads, stores, compares, shifts, adds, and otherwise manipulates those values through registers and memory operations. This connects C directly to lower-level topics such as <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-memory-mapped-io-mmio-device-registers/"><strong>memory-mapped I/O and device registers</strong></a>, <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-dma-direct-memory-access-cpu-ram-pcie/"><strong>DMA</strong></a>, and <a href="https://bitcoinversus.tech/2026/10/07/computing-what-is-cpu-cache-l1-l2-l3-memory/"><strong>CPU cache</strong></a>.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="675" data-attachment-id="23084" data-permalink="https://bitcoinversus.tech/osc-002-c-variables-types-body-1200x675/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?fit=1200%2C675&amp;ssl=1" data-orig-size="1200,675" data-comments-opened="1" data-image-title="C Variables Memory and Integer Representation" data-image-description="" data-image-caption="&lt;p&gt;C integer variables are stored as binary data in memory; type determines interpretation, size and valid range. BitcoinVersus.Tech original color-pencil illustration.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?resize=1200%2C675&#038;ssl=1" alt="Realistic color-pencil illustration of programmers studying C variables, integer values, RAM bytes and CPU register representation." class="wp-image-23084" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/osc-002-c-variables-types-body-1200x675-1.jpg?resize=1024%2C576&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>C integer variables are stored as binary data in memory; type determines interpretation, size and valid range. BitcoinVersus.Tech original color-pencil illustration.</em></figcaption></figure>



<h2 class="wp-block-heading"><code>sizeof</code> Measures Storage in C Bytes</h2>



<p class="wp-block-paragraph">The unary <code>sizeof</code> operator reports the size of a type or object in C bytes. By definition, <code>sizeof(char)</code> is always 1. That does not by itself guarantee that a C byte contains exactly eight bits; <code>CHAR_BIT</code> from <code>&lt;limits.h&gt;</code> reports the number of bits in a byte for the implementation.</p>



<pre class="wp-block-code"><code>#include &lt;stdio.h&gt;
#include &lt;limits.h&gt;

int main(void) {
    printf("sizeof(char)      = %zu\n", sizeof(char));
    printf("sizeof(short)     = %zu\n", sizeof(short));
    printf("sizeof(int)       = %zu\n", sizeof(int));
    printf("sizeof(long)      = %zu\n", sizeof(long));
    printf("sizeof(long long) = %zu\n", sizeof(long long));
    printf("CHAR_BIT          = %d\n", CHAR_BIT);
    return 0;
}</code></pre>



<p class="wp-block-paragraph">The result of <code>sizeof</code> has type <code>size_t</code>. With <code>printf</code>, the portable conversion specifier for a <code>size_t</code> value is <code>%zu</code>. Using <code>%d</code> for a <code>sizeof</code> result can produce a format warning because <code>int</code> and <code>size_t</code> are not the same type.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/i6-gPorc_kY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Google online Academy — a compact walkthrough of C data types, binary storage, modifiers, and <code>sizeof</code>.</em></figcaption></figure>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/C_Programming/comments/1704943/differences_in_sizeof_output_between_windows_and/">Differences in sizeof() output between Windows and Linux?</a><br> by<a href="https://www.reddit.com/user/paddingtonrex/">u/paddingtonrex</a> in<a href="https://www.reddit.com/r/C_Programming/">C_Programming</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A useful C troubleshooting discussion: <code>sizeof</code> returns <code>size_t</code>, and platform differences can expose incorrect <code>printf</code> format assumptions.</em></figcaption></figure>



<h2 class="wp-block-heading">Use <code>&lt;limits.h&gt;</code> Instead of Guessing Integer Ranges</h2>



<p class="wp-block-paragraph">The C standard defines minimum capabilities and relationships among the integer types, but an implementation chooses actual widths within those rules. The header <code>&lt;limits.h&gt;</code> exposes limits such as <code>INT_MIN</code>, <code>INT_MAX</code>, <code>UINT_MAX</code>, <code>LONG_MAX</code>, and <code>CHAR_BIT</code>.</p>



<pre class="wp-block-code"><code>#include &lt;stdio.h&gt;
#include &lt;limits.h&gt;

int main(void) {
    printf("INT_MIN  = %d\n", INT_MIN);
    printf("INT_MAX  = %d\n", INT_MAX);
    printf("UINT_MAX = %u\n", UINT_MAX);
    return 0;
}</code></pre>



<p class="wp-block-paragraph">This is more reliable than assuming that every <code>int</code> is 32 bits or that every <code>long</code> is 64 bits. Those assumptions may be true on a specific workstation and false on another ABI, microcontroller, operating system, compiler target, or embedded toolchain.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/C_Programming/comments/1ibmzdd/what_exactly_is_the_specification_for_the_size_of/">What, exactly, is the specification for the size of the int type</a><br> by<a href="https://www.reddit.com/user/Nico_792/">u/Nico_792</a> in<a href="https://www.reddit.com/r/C_Programming/">C_Programming</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>r/C_Programming discussion: why the size of <code>int</code> is architecture- and implementation-dependent rather than simply equal to the CPU’s word size.</em></figcaption></figure>



<h2 class="wp-block-heading">Integer Literals Also Have Types</h2>



<p class="wp-block-paragraph">Literal values written directly in source code have types too. Decimal <code>42</code> is an integer literal, <code>'A'</code> is a character constant, <code>0x2A</code> is a hexadecimal integer literal, and suffixes such as <code>U</code>, <code>L</code>, and <code>LL</code> influence integer literal types.</p>



<pre class="wp-block-code"><code>int decimal = 42;
int hexadecimal = 0x2A;
unsigned int mask = 0xFFU;
long distance = 1000000L;
long long ticks = 9000000000LL;</code></pre>



<p class="wp-block-paragraph">Choosing a suffix is not decoration. It can affect expression types, conversions, warnings, and whether a value is representable in the intended type.</p>



<h2 class="wp-block-heading">A Complete Inspection Program</h2>



<pre class="wp-block-code"><code>#include &lt;stdio.h&gt;
#include &lt;limits.h&gt;

int main(void) {
    int count = 42;
    unsigned int packets = 60000U;
    char grade = 'A';

    printf("count   = %d\n", count);
    printf("packets = %u\n", packets);
    printf("grade   = %c\n", grade);
    printf("grade numeric value = %d\n", grade);

    printf("sizeof(count)   = %zu\n", sizeof(count));
    printf("sizeof(packets) = %zu\n", sizeof(packets));
    printf("sizeof(grade)   = %zu\n", sizeof(grade));

    printf("INT_MIN  = %d\n", INT_MIN);
    printf("INT_MAX  = %d\n", INT_MAX);
    printf("UINT_MAX = %u\n", UINT_MAX);
    printf("CHAR_BIT = %d\n", CHAR_BIT);

    return 0;
}</code></pre>



<p class="wp-block-paragraph">Compile with warnings enabled:</p>



<pre class="wp-block-code"><code>gcc -std=c17 -Wall -Wextra -Wpedantic variables.c -o variables
./variables</code></pre>



<p class="wp-block-paragraph">The exact sizes and limits printed by the program document the current compiler target. Running the same source on another architecture is a simple portability experiment.</p>



<h2 class="wp-block-heading">Common Mistakes</h2>



<ul class="wp-block-list"><li><strong>Reading an uninitialized automatic variable.</strong> Initialize it before use.</li><li><strong>Assuming <code>int</code> is always 32 bits.</strong> Check <code>sizeof(int)</code>, <code>CHAR_BIT</code>, and <code>&lt;limits.h&gt;</code>.</li><li><strong>Printing <code>sizeof</code> with <code>%d</code>.</strong> Use <code>%zu</code>.</li><li><strong>Assuming plain <code>char</code> is always signed.</strong> Use <code>signed char</code> or <code>unsigned char</code> when signedness is part of the requirement.</li><li><strong>Ignoring warnings from signed/unsigned comparisons.</strong> Inspect the conversion rather than silencing the warning blindly.</li><li><strong>Choosing a type only by habit.</strong> Select a type whose range and semantics match the data.</li></ul>



<h2 class="wp-block-heading">Exercises</h2>



<ol class="wp-block-list"><li>Create variables of type <code>char</code>, <code>short</code>, <code>int</code>, <code>long</code>, and <code>long long</code>. Print the result of <code>sizeof</code> for each.</li><li>Print <code>CHAR_BIT</code>, <code>INT_MIN</code>, <code>INT_MAX</code>, and <code>UINT_MAX</code>.</li><li>Create <code>char symbol = 'A';</code> and print it once with <code>%c</code> and once with <code>%d</code>.</li><li>Compile a program containing an uninitialized local integer with <code>-Wall -Wextra</code>. Observe which warnings appear when the variable is used.</li><li>Create a signed integer and an unsigned integer, compare them, and study any compiler warning before changing the program.</li><li>Run the inspection program on two different systems or compiler targets and record any type-size differences.</li></ol>



<h2 class="wp-block-heading">Knowledge Check</h2>



<ol class="wp-block-list"><li>What information does a C variable’s type provide to the compiler?</li><li>What is the difference between initialization and assignment?</li><li>Why is <code>unsigned int</code> not simply a larger version of <code>int</code>?</li><li>Is plain <code>char</code> guaranteed to be signed?</li><li>What does <code>sizeof(char)</code> always equal?</li><li>What type does <code>sizeof</code> produce?</li><li>Which <code>printf</code> conversion is normally used for <code>size_t</code>?</li><li>Which standard header exposes <code>INT_MAX</code> and <code>UINT_MAX</code>?</li><li>Why should code avoid assuming <code>int</code> is always 32 bits?</li><li>What does the <code>U</code> suffix mean on an integer literal?</li></ol>



<h2 class="wp-block-heading">Answers</h2>



<ol class="wp-block-list"><li>It defines how the object’s stored bits are interpreted, the operations permitted, storage requirements, and representable values.</li><li>Initialization establishes the first value when an object is created; assignment stores a new value into an existing object.</li><li>Unsigned changes the represented value set and arithmetic rules, including modulo behavior; it is not merely a larger signed integer.</li><li>No. Plain <code>char</code> may behave as signed or unsigned depending on the implementation.</li><li>Exactly 1 C byte.</li><li><code>size_t</code>.</li><li><code>%zu</code>.</li><li><code>&lt;limits.h&gt;</code>.</li><li>The C implementation chooses actual integer widths within language requirements, and different targets use different ABIs and architectures.</li><li>It requests an unsigned integer literal type according to the literal-selection rules.</li></ol>



<h2 class="wp-block-heading">Next Step</h2>



<p class="wp-block-paragraph">This lesson establishes the typed integer foundation needed for expressions and operators. The next C lesson can build on it with arithmetic, integer promotions, conversions, overflow behavior, and operator precedence while preserving the 000-level foundational progression.</p>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech Editor’s Note:</em> Examples intentionally use portable inspection techniques rather than assuming one CPU, operating system, ABI, or compiler target.</p>



<p class="wp-block-paragraph">Support independent BitcoinVersus.Tech technical education with Bitcoin: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech educational material is provided for learning and engineering reference.</p>
