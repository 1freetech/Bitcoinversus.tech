---
title: "OSC#.002: C# Variables and Built-In Types — int, double, decimal, bool, char, string, var, and const"
date: 2026-10-14
published: "2026-10-14T19:37:14"
modified: "2026-10-14T19:37:14"
wordpress_post_id: 25110
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/14/oscsharp-002-csharp-variables-built-in-types-var-const/"
featured_media_id: 25108
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Elementary Overview</h2>



<p class="wp-block-paragraph"><strong>A variable is a named storage location with a type.</strong> In C#, the type controls what values the variable can hold and what operations are legal. C# is strongly typed, so the compiler rejects incompatible assignments and expressions before the program runs. That type safety is one of the core ideas behind the language and the .NET runtime.</p>



<p class="wp-block-paragraph">This lesson continues directly from <a href="https://bitcoinversus.tech/2026/10/09/oscsharp-001-dotnet-sdk-compiler-install-verify-create-build-run-csharp-toolchain/"><strong>OSC#.001: .NET SDK and Compiler</strong></a>. The first lesson established the build-and-run loop; this lesson starts filling <code>Program.cs</code> with typed data. It also connects to <a href="https://bitcoinversus.tech/2026/10/08/osdotnet-001-what-is-dotnet-platform-runtime-sdk-libraries/"><strong>OSDotNet.001: What Is .NET?</strong></a> and <a href="https://bitcoinversus.tech/2026/10/08/osdotnet-002-what-common-language-runtime-does/"><strong>OSDotNet.002: What the Common Language Runtime Does</strong></a>.</p>



<h2 class="wp-block-heading">What You Should Learn</h2>



<ul class="wp-block-list"><li>How to declare and initialize variables.</li><li>The most common built-in C# types.</li><li>Why <code>int</code> maps to <code>System.Int32</code> and other C# keywords map to .NET types.</li><li>How literals such as <code>42</code>, <code>3.14</code>, <code>'A'</code>, and <code>"hello"</code> get their types.</li><li>How <code>var</code> performs compile-time type inference.</li><li>How <code>const</code> creates a compile-time constant.</li><li>The beginner-level difference between value types and reference types.</li><li>Why <code>decimal</code> is usually preferred over binary floating-point for exact base-10 financial values.</li><li>How implicit and explicit numeric conversions differ.</li></ul>



<h2 class="wp-block-heading">Declare and Initialize Variables</h2>



<p class="wp-block-paragraph">A basic declaration places the type first, then the variable name, then an optional initializer. Initializing at declaration time is usually the clearest beginner pattern because the variable starts with a known value.</p>



<pre class="wp-block-code"><code>int miners = 24;
double temperature = 71.5;
decimal electricityCost = 0.0475m;
bool online = true;
char rack = 'A';
string siteName = "North Campus";</code></pre>



<p class="wp-block-paragraph">Microsoft’s C# documentation lists <code>int</code>, <code>double</code>, <code>decimal</code>, <code>bool</code>, <code>char</code>, and <code>string</code> among the most common built-in types. The C# keywords are language-friendly aliases for .NET types. For example, <code>int</code> and <code>System.Int32</code> name the same type.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/96vtXG0HFrU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Programming Made EZ introduces C# variables and the declaration model used throughout this lesson.</em></figcaption></figure>



<h2 class="wp-block-heading">Integer Types</h2>



<p class="wp-block-paragraph"><code>int</code> is the normal starting point for whole numbers. It is a signed 32-bit integer. C# also provides smaller and larger integral types, including <code>byte</code>, <code>short</code>, <code>long</code>, and their unsigned forms. Pick the type that correctly represents the expected range and meaning of the data instead of choosing a smaller type merely to save a few bytes.</p>



<pre class="wp-block-code"><code>byte fanPercent = 85;
short ambientCelsius = -10;
int activeDevices = 120_000;
long totalPackets = 9_000_000_000L;</code></pre>



<p class="wp-block-paragraph">Underscores inside numeric literals are digit separators for readability. The <code>L</code> suffix marks a <code>long</code> literal when needed. C# also supports hexadecimal with <code>0x</code> and binary with <code>0b</code>, which becomes useful later in systems, networking, and hardware-oriented code.</p>



<h2 class="wp-block-heading">Floating-Point and Decimal Types</h2>



<p class="wp-block-paragraph"><code>double</code> is the default type for a numeric literal with a decimal point. Use <code>float</code> when a 32-bit floating-point type is specifically appropriate and append <code>f</code> to its literals. Use <code>decimal</code> when base-10 decimal precision matters, such as currency and many accounting calculations, and append <code>m</code>.</p>



<pre class="wp-block-code"><code>double efficiency = 13.5;
float gpuLoad = 0.875f;
decimal powerPrice = 0.0475m;

Console.WriteLine(efficiency);
Console.WriteLine(gpuLoad);
Console.WriteLine(powerPrice);</code></pre>



<p class="wp-block-paragraph"><code>double</code> and <code>float</code> use binary floating-point and cannot exactly represent every decimal fraction. <code>decimal</code> is designed for higher-precision base-10 arithmetic. That does not make one type universally “better”; the correct choice depends on the domain.</p>



<h2 class="wp-block-heading">bool, char, and string</h2>



<p class="wp-block-paragraph"><code>bool</code> stores <code>true</code> or <code>false</code>. Unlike C, C# does not implicitly treat integers as Boolean values. <code>char</code> represents a single UTF-16 code unit and uses single quotes. <code>string</code> represents text and uses double quotes.</p>



<pre class="wp-block-code"><code>bool breakerClosed = true;
char row = 'B';
string message = "Rack online";

Console.WriteLine(breakerClosed);
Console.WriteLine(row);
Console.WriteLine(message);</code></pre>



<p class="wp-block-paragraph">Strings are reference types, but they are also immutable: operations that appear to change a string create a new string value. C# supports string interpolation, which lets variables appear directly inside a formatted string literal.</p>



<pre class="wp-block-code"><code>string site = "Tacoma";
int racks = 18;

Console.WriteLine($"{site} has {racks} active racks.");</code></pre>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/taejaz9OwKY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Bro Code demonstrates C# string interpolation with variables embedded directly into output text.</em></figcaption></figure>



<h2 class="wp-block-heading">var Means Type Inference, Not Dynamic Typing</h2>



<p class="wp-block-paragraph">The <code>var</code> keyword tells the compiler to infer a local variable’s type from the initializer. The variable is still strongly and statically typed. Once <code>var count = 10;</code> is compiled, <code>count</code> is an <code>int</code>; it does not become a container that can later hold unrelated types.</p>



<pre class="wp-block-code"><code>var count = 10;          // int
var name = "CSharp";    // string
var price = 19.99m;     // decimal

// count = "ten";       // compile-time error</code></pre>



<p class="wp-block-paragraph"><code>var</code> requires an initializer because the compiler needs an expression from which it can infer the type. It is often useful when the type is obvious from the right-hand side. When inference would hide important information, writing the explicit type can improve readability.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/csharp/comments/ym5741/var_in_c/">Var in C#</a><br> by<a href="https://www.reddit.com/user/B3y0nd0bscur1ty/">u/B3y0nd0bscur1ty</a> in<a href="https://www.reddit.com/r/csharp/">csharp</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>r/csharp discussion: developers explain why C# var is compile-time type inference, not JavaScript-style dynamic reassignment.</em></figcaption></figure>



<h2 class="wp-block-heading">const Creates a Constant</h2>



<p class="wp-block-paragraph">A local <code>const</code> must be initialized when declared, and its value cannot later be reassigned. Constants are useful for values that are truly fixed by the program’s design.</p>



<pre class="wp-block-code"><code>const int PortsPerSwitch = 48;
const decimal TargetPowerPrice = 0.05m;

// PortsPerSwitch = 96; // compile-time error</code></pre>



<p class="wp-block-paragraph">Do not use <code>const</code> merely because a value happens not to change during one run. The keyword means the value is a compile-time constant. Later lessons will distinguish <code>const</code> from <code>readonly</code> fields and immutable object design.</p>



<h2 class="wp-block-heading">Value Types and Reference Types</h2>



<p class="wp-block-paragraph">At a beginner level, C# types fall into two major categories. A value-type variable contains its value directly, and assignment copies that value. A reference-type variable contains a reference to an object, so copying the variable copies the reference. Built-in numeric types, <code>bool</code>, and <code>char</code> are value types. Classes, arrays, delegates, and <code>string</code> are reference types.</p>



<pre class="wp-block-code"><code>int a = 5;
int b = a;
b = 9;

Console.WriteLine(a); // 5
Console.WriteLine(b); // 9</code></pre>



<p class="wp-block-paragraph">The exact runtime storage details are more nuanced than the oversimplified rule “value types are on the stack and reference types are on the heap.” For now, focus on copy semantics: value assignments copy the value; reference assignments normally copy a reference to the same object.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/dYxT5NOoQlQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Coding Tutorials explains the core behavioral difference between C# value types and reference types.</em></figcaption></figure>



<h2 class="wp-block-heading">Implicit and Explicit Numeric Conversions</h2>



<p class="wp-block-paragraph">C# performs some numeric conversions implicitly when the destination can safely represent the source range. Other conversions require an explicit cast because information could be lost.</p>



<pre class="wp-block-code"><code>int miners = 120;
long total = miners;      // implicit conversion

double reading = 98.7;
int whole = (int)reading; // explicit conversion; fractional part is discarded

Console.WriteLine(total);
Console.WriteLine(whole);</code></pre>



<p class="wp-block-paragraph">A cast is not a promise that the conversion is harmless. It tells the compiler that you intentionally requested the conversion. Always consider range, precision, and overflow when moving between numeric types.</p>



<h2 class="wp-block-heading">Compile and Run</h2>



<pre class="wp-block-code"><code>dotnet new console -n VariableLab
cd VariableLab

dotnet build
dotnet run</code></pre>



<p class="wp-block-paragraph">Put the examples into <code>Program.cs</code>, build after each change, and read compiler errors carefully. Type errors are not merely obstacles; they are the compiler showing exactly where the program violates the type rules.</p>



<h2 class="wp-block-heading">Mini Lab</h2>



<ol class="wp-block-list"><li>Create variables for a data-center site name, rack count, electrical price per kWh, ambient temperature, and online/offline state.</li><li>Use <code>string</code>, <code>int</code>, <code>decimal</code>, <code>double</code>, and <code>bool</code> appropriately.</li><li>Create one variable with <code>var</code> and write a comment identifying the type the compiler infers.</li><li>Create one <code>const</code> value.</li><li>Print a single summary line using string interpolation.</li><li>Perform one safe implicit numeric conversion and one explicit numeric conversion.</li><li>Deliberately assign a string to an integer variable, build the program, read the compiler diagnostic, then remove the invalid line.</li></ol>



<h2 class="wp-block-heading">Knowledge Check</h2>



<ol class="wp-block-list"><li>What does a variable’s type control?</li><li>What .NET type does the C# keyword <code>int</code> represent?</li><li>What suffix is normally used on a <code>decimal</code> literal?</li><li>Does <code>var</code> make a C# variable dynamically typed?</li><li>Why must a <code>var</code> local have an initializer?</li><li>What does <code>const</code> guarantee?</li><li>What is the beginner-level difference between assigning a value type and assigning a reference type?</li><li>Why can converting <code>double</code> to <code>int</code> require an explicit cast?</li></ol>



<h3 class="wp-block-heading">Answers</h3>



<ol class="wp-block-list"><li>It controls which values the variable may hold and which operations are valid.</li><li><code>System.Int32</code>.</li><li><code>m</code> or <code>M</code>.</li><li>No. The compiler infers a normal static type at compile time.</li><li>The compiler needs the initializer expression to infer the type.</li><li>The declared value cannot be reassigned and is treated as a compile-time constant.</li><li>Assigning a value type copies the value; assigning a reference type normally copies a reference to the same object.</li><li>The conversion can discard the fractional part and may lose information.</li></ol>



<h2 class="wp-block-heading">Primary References</h2>



<ul class="wp-block-list"><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/built-in-types"><strong>Microsoft Learn — Built-in types and literals</strong></a></li><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/"><strong>Microsoft Learn — The C# type system</strong></a></li><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/built-in-types-table"><strong>Microsoft Learn — Built-in types reference</strong></a></li><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/implicitly-typed-local-variables"><strong>Microsoft Learn — Implicitly typed local variables</strong></a></li><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/declarations"><strong>Microsoft Learn — Declarations and constants</strong></a></li><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/numeric-conversions"><strong>Microsoft Learn — Numeric conversions</strong></a></li></ul>



<h2 class="wp-block-heading">Elementary Review</h2>



<p class="wp-block-paragraph"><strong>C# variables are typed storage locations.</strong> Start by mastering explicit declarations such as <code>int count = 10;</code>, then add <code>var</code> when type inference improves readability. Learn the difference between integer, floating-point, decimal, Boolean, character, and text data. Treat <code>const</code> as a real compile-time contract, and remember that the compiler’s type errors are one of C#’s most useful safety systems.</p>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech Editor&#8217;s Note:<br>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>



<figure class="wp-block-image size-full" style="text-align:center"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code for 5,000 sats." class="wp-image-24043" style="width:72vw;max-width:1170px;height:auto;display:block;margin-left:auto;margin-right:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition.</em></p>
