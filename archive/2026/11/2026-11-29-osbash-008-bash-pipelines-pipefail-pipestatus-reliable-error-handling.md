---
title: "OSBash.008: Bash Pipelines — pipefail, PIPESTATUS and Reliable Error Handling"
date: 2026-11-29
published: "2026-11-29T15:00:55"
modified: "2026-12-12T16:42:16"
wordpress_post_id: 37319
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/osbash-008-bash-pipelines-pipefail-pipestatus-reliable-error-handling/"
featured_media_id: 36266
categories: [44329,5812,2509703,6]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A shell pipeline connects one command&#8217;s output to the next command&#8217;s input. Pipelines combine commands into a single data-processing operation, but successful output from the last stage can hide an earlier failure. Following <a href="https://bitcoinversus.tech/2026/11/19/osbash-007-getopts-command-line-options-optarg-optind-safe-arguments/">OSBash.007 on command-line options</a>, learners will inspect exit codes and build reliable pipelines. An exit code is the integer a command returns to report its outcome; zero conventionally means success. Prerequisites: Bash, printf, basic variables and conditionals from <a href="https://bitcoinversus.tech/2026/10/18/osbash-004-conditional-tests-if-then-else-fi-and/">OSBash.004</a>. Work in a disposable terminal session or local training script, not a production maintenance shell. All examples use synthetic data without administrator privileges.</p>


<p class="wp-block-paragraph"><em>Featured image: BitcoinVersus.tech original editorial artwork depicting Linux shell workstation; conceptual illustration, not documentary photography.</em></p>




<h2 class="wp-block-heading">Learning objectives</h2>



<p class="wp-block-paragraph">By completion, learners can (1) explain how a pipe connects standard output to standard input; (2) compare default pipeline exit status with pipefail; (3) retrieve individual stage results through PIPESTATUS; and (4) implement explicit pipeline error handling and interpret a no-match result.</p>



<h2 class="wp-block-heading">1. Connect two commands</h2>



<p class="wp-block-paragraph">The vertical bar sends the standard output of the left-hand command to the standard input of the next command. Standard error remains separate unless explicitly redirected. Each stage can transform or filter the incoming data. Run the following complete command in Bash:</p>



<p class="wp-block-paragraph"><span style="font-family:monospace">printf &#8216;%s\n&#8217; INFO ERROR ERROR | grep -c &#8216;^ERROR$&#8217;</span></p>



<p class="wp-block-paragraph">Expected output: 2. The printf format emits each argument on its own line; grep -c counts matching lines, and the anchors constrain the match to the complete word ERROR. The <a href="https://www.gnu.org/software/bash/manual/html_node/Pipelines.html">GNU Bash pipeline reference</a> explains the connection rules.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Kdr0OrCPtyk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Shawn Powers — Linux PIPES and REDIRECTS: Command Line Ninja Skillz. <a href="https://www.youtube.com/watch?v=Kdr0OrCPtyk">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">2. The hidden failure problem</h2>



<p class="wp-block-paragraph">Bash normally reports the final command&#8217;s exit status for a foreground pipeline. Zero denotes success by convention; a nonzero value depends on the program&#8217;s meaning. Run these lines sequentially:</p>



<p class="wp-block-paragraph"><span style="font-family:monospace">set +o pipefail<br>false | true<br>printf &#8216;default=%s\n&#8217; &#8220;$?&#8221;<br>set -o pipefail<br>false | true<br>printf &#8216;pipefail=%s\n&#8217; &#8220;$?&#8221;</span></p>



<p class="wp-block-paragraph">Expected output: default=0, followed by pipefail=1. The false command returns 1 while true returns 0. Enabling pipefail makes the pipeline return the rightmost nonzero stage status, or zero when every stage succeeds. The option does not independently terminate a script; explicit conditional handling is still useful.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="630" data-attachment-id="37314" data-permalink="https://bitcoinversus.tech/osbash-008-pipeline-exit-status-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?fit=1200%2C630&amp;ssl=1" data-orig-size="1200,630" data-comments-opened="1" data-image-title="OSBash.008 pipeline exit status illustration" data-image-description="" data-image-caption="&lt;p&gt;Original lesson illustration, using tested Bash exit statuses.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?fit=1024%2C538&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?resize=1200%2C630&#038;ssl=1" alt="Default pipeline status zero versus pipefail status one" class="wp-image-37314" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?resize=768%2C403&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/osbash-008-pipeline-exit-status-original.png?resize=1024%2C538&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Original illustration of the locally tested exit-status example.</figcaption></figure>



<h2 class="wp-block-heading">3. Inspect individual stages</h2>



<p class="wp-block-paragraph">The Bash array PIPESTATUS holds the statuses of the most recent foreground pipeline. Read it immediately, because even another simple command can replace its contents. The following printf expands the overall status and array before executing:</p>



<p class="wp-block-paragraph"><span style="font-family:monospace">set -o pipefail<br>(exit 4) | (exit 7) | true<br>printf &#8216;overall=%s stages=%s\n&#8217; &#8220;$?&#8221; &#8220;${PIPESTATUS[*]}&#8221;</span></p>



<p class="wp-block-paragraph">Expected output: overall=7 stages=4 7 0. The rightmost failure is 7, not 4. A scalar status tells the caller whether the operation succeeded; individual results help identify the failing stage. For more on exit codes and reusable routines, review <a href="https://bitcoinversus.tech/2026/11/08/osbash-006-bash-functions-arguments-scope-exit-codes/">OSBash.006</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6N4RNPRx0xs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">LearnLinuxTV — Bash Scripting Complete Guide, Part 6: Exit Codes. <a href="https://www.youtube.com/watch?v=6N4RNPRx0xs">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">4. Complete runnable script</h2>



<p class="wp-block-paragraph">Save the following lines in a local file named pipeline-demo.sh, starting with the shebang. Run bash pipeline-demo.sh. The script checks the pipeline explicitly and reports its result.</p>



<p class="wp-block-paragraph"><span style="font-family:monospace">#!/usr/bin/env bash<br>set -o pipefail<br><br>if printf &#8216;%s\n&#8217; INFO ERROR ERROR | grep -c &#8216;^ERROR$&#8217;; then<br>&nbsp;&nbsp;printf &#8216;%s\n&#8217; &#8216;match found&#8217;<br>else<br>&nbsp;&nbsp;rc=$?<br>&nbsp;&nbsp;printf &#8216;pipeline status=%s\n&#8217; &#8220;$rc&#8221; &gt;&amp;2<br>&nbsp;&nbsp;exit &#8220;$rc&#8221;<br>fi</span></p>



<p class="wp-block-paragraph">Expected output: 2 on the first line and match found on the second. Replace the three data arguments with INFO WARN INFO and run again. Expected standard output is 0; standard error is pipeline status=1, and the script exits with status 1. For grep, status 1 means no matching lines, whereas a status greater than 1 indicates an error. In real monitoring, no matches may be an acceptable outcome, but pipefail alone cannot identify whether grep or an upstream command produced status 1. Inspect PIPESTATUS when distinguishing them is important. See <a href="https://www.gnu.org/software/grep/manual/html_node/Exit-Status.html">GNU grep exit status</a>.</p>



<h2 class="wp-block-heading">Exercises and answer key</h2>



<p class="wp-block-paragraph">1. Predict false | true with pipefail disabled, then enabled. Answer: 0 and 1. With pipefail off, the last command, true, determines the result. With it on, Bash reports the rightmost nonzero code, which here comes from false. 2. Predict (exit 4) | (exit 7) | true with pipefail enabled. Answer: 7 overall; stage statuses are 4, 7, 0. Bash chooses the rightmost failed stage, not the first failure and not the number of failures. 3. Why must PIPESTATUS be captured immediately? Answer: subsequent commands replace it. Capture the array before printing or running another command, or the diagnostic may describe that command instead of the pipeline. 4. Why should a monitoring script not treat every nonzero grep result as a broken command? Answer: grep uses 1 for a valid search with no matches; a status greater than 1 signals an error. Decide whether an empty result is acceptable rather than treating it as a failed search command. Review <a href="https://bitcoinversus.tech/2026/10/15/osbash-003-variables-expansion-assignment-parameter-expansion-quoting-environment-command-substitution/">OSBash.003 on variable expansion and quoting</a> before adapting the script. All core example commands were executed in Bash to check their stated outputs; the no-match branch follows the documented grep behavior.</p>
