---
title: "OSPowerShell.007: Loops With foreach, ForEach-Object, and while"
date: 2026-11-21
published: "2026-11-21T09:52:54"
modified: "2026-12-10T17:11:13"
wordpress_post_id: 34281
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/ospowershell-007-loops-foreach-foreach-object-while/"
featured_media_id: 34279
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSPowerShell.007</strong> introduces iteration: executing a block of instructions repeatedly without copying the same command into a script. PowerShell supplies language loops such as <code>foreach</code> and <code>while</code>, plus the pipeline cmdlet <code>ForEach-Object</code>. Their purposes overlap, but their input handling and control-flow behavior differ. The examples below are read-only or operate on invented data, making them suitable for a first lab.</p>



<p class="wp-block-paragraph">The chapter follows <a href="https://bitcoinversus.tech/2026/11/19/ospowershell-006-conditionals-if-elseif-else-switch-comparison-operators/">OSPowerShell.006 on conditionals</a> and <a href="https://bitcoinversus.tech/2026/11/08/ospowershell-005-arrays-hashtables-collections-indexing-key-value/">OSPowerShell.005 on collections</a>. Readers should understand a variable, a collection, and an <code>if</code> condition before building repeated operations.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/p0d8JCVJlsw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Jeff Brown Tech, “PowerShell ForEach Deep Dive” (July 2024). Demonstrates the foreach statement, ForEach-Object cmdlet and collection ForEach() method, including an illustrative performance comparison.</em></figcaption></figure>



<h2 class="wp-block-heading">The foreach statement: repeat over a collection</h2>



<p class="wp-block-paragraph">Use a <strong>foreach statement</strong> when the items are available as a collection and a named loop variable makes the script readable. Each iteration assigns the next element to <code>$temperature</code>. Microsoft&#8217;s <a href="https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_foreach">about_Foreach reference</a> documents the language syntax.</p>



<pre class="wp-block-code"><code>$temperatures = @(61, 65, 69)
$total = 0
foreach ($temperature in $temperatures) {
    $total += $temperature
}
[math]::Round($total / $temperatures.Count, 1)</code></pre>



<p class="wp-block-paragraph">The result is <strong>65</strong>, the arithmetic mean of three invented temperature readings: (61 + 65 + 69) ÷ 3. The numbers are not real server measurements and carry no implied alarm threshold. Division requires a nonempty collection; production scripts should check the count before calculating an average. <a href="https://bitcoinversus.tech/2026/11/05/ospowershell-004-variables-assignment-objects-strings-types-scope/">OSPowerShell.004</a> explains the assignment and object values used here.</p>



<h2 class="wp-block-heading">ForEach-Object: act on pipeline input</h2>



<p class="wp-block-paragraph"><strong>ForEach-Object</strong> is a cmdlet, not the same syntax as the foreach statement. It can receive objects as they pass through the pipeline. Within its script block, <code>$_</code> (also named <code>$PSItem</code>) represents the current input object. The example reads process names and identifiers without changing processes:</p>



<pre class="wp-block-code"><code>Get-Process |
    Select-Object -First 5 |
    ForEach-Object { "$($_.ProcessName) : $($_.Id)" }</code></pre>



<p class="wp-block-paragraph">The quoted expression produces a string for each object. Actual process names and IDs vary by computer. The <a href="https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/foreach-object">official ForEach-Object reference</a> also describes <code>Begin</code>, <code>Process</code> and <code>End</code> script blocks. Review <a href="https://bitcoinversus.tech/2026/10/19/ospowershell-003-the-pipeline-object-flow-filtering-sorting-parameter-binding/">OSPowerShell.003 on object pipelines</a> for the earlier foundations.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/4MDdmqG579c?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>CodeLucky, “ForEach-Object in PowerShell: Master Pipeline Processing with % Alias” (October 2025). Explains current-object access and pipeline-processing syntax.</em></figcaption></figure>



<h2 class="wp-block-heading">While: continue until a condition changes</h2>



<p class="wp-block-paragraph">A <strong>while loop</strong> evaluates its condition before every iteration. The following bounded example stops after three passes because the counter increases inside the loop:</p>



<pre class="wp-block-code"><code>$attempt = 0
while ($attempt -lt 3) {
    $attempt++
    "Pass $attempt"
}</code></pre>



<p class="wp-block-paragraph">The output reads Pass 1, Pass 2 and Pass 3. A condition that never becomes false can create an infinite loop. Microsoft&#8217;s <a href="https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_while">about_While</a> reference documents the construct. A <code>for</code> loop is another choice when an index and increment belong naturally in the loop declaration.</p>



<h2 class="wp-block-heading">Which loop should a technician choose?</h2>



<p class="wp-block-paragraph">Choose <code>foreach</code> for a readable pass through a known set of items, <code>ForEach-Object</code> to transform pipeline results, and <code>while</code> for condition-controlled repetition. Prefer explicit cmdlet names over the <code>%</code> alias in instructional and production scripts. The <code>ForEach-Object -Parallel</code> option requires PowerShell 7 or newer and adds concurrency costs and ordering considerations; it is not a default speed upgrade.</p>



<p class="wp-block-paragraph">For a practical extension, create five fictional rack identifiers, enumerate them with both foreach forms, and verify that both produce five outputs. Do not substitute live change commands while learning. <a href="https://bitcoinversus.tech/2026/10/10/ospowershell-002-objects-properties-methods-types-get-member/">OSPowerShell.002</a> shows how to inspect the properties that make such exercises useful. A <strong>collection</strong> is a group of items; a <strong>pipeline</strong> passes output objects from one command to the next. <strong>Worked answer:</strong> Both forms produce five outputs if the body emits one identifier per item. A pipeline is useful when another command supplies the identifiers one at a time; a language loop is convenient when the five identifiers are already stored together.</p>



<p class="wp-block-paragraph"><strong>Lesson conclusion:</strong> loops eliminate repetition, but safe automation begins with understanding exactly what enters each iteration, when execution stops, and whether the operation reads or changes a system.</p>
