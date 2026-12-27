---
title: "Linux: How to Find and Manage Running Processes"
date: 2026-10-10
published: "2026-10-10T20:31:50"
modified: "2026-10-15T21:26:00"
wordpress_post_id: 23388
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/linux-how-to-find-and-manage-running-processes/"
featured_media_id: 25732
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Linux administrators often need to answer a simple question: which process is using the CPU, memory, or a particular service? This lesson introduces safe, repeatable process inspection before making changes.</p>
<h2 class="wp-block-heading">Learning objectives</h2>
<ul class="wp-block-list"><li>Identify processes with <code>ps</code> and <code>pgrep</code>.</li><li>Inspect live activity using <code>top</code>.</li><li>Understand PID, PPID, CPU and memory columns.</li><li>Use signals cautiously with <code>kill</code>.</li></ul>
<h2 class="wp-block-heading">Inspect running processes</h2>
<p class="wp-block-paragraph">Run <code>ps aux</code> to list processes. To sort by CPU usage, run <code>ps -eo pid,ppid,user,%cpu,%mem,comm --sort=-%cpu | head</code>. To find an SSH daemon, run <code>pgrep -a sshd</code>.</p>
<p class="wp-block-paragraph"><code>ps aux</code> displays a snapshot; <code>pgrep -a</code> matches a process name and prints its command line. A PID identifies a process, while PPID identifies its parent. Avoid assuming that a PID still belongs to the same process later: identifiers can be reused.</p>
<h2 class="wp-block-heading">Watch activity live</h2>
<p class="wp-block-paragraph">Run <code>top</code> to monitor processes interactively, or <code>top -p 1234</code> to monitor one verified PID.</p>
<p class="wp-block-paragraph">Use <code>q</code> to exit. Replace 1234 with a verified process ID. CPU percentages and memory columns help identify candidates for investigation, but a high reading alone does not prove a fault.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper"><a href="https://www.youtube.com/watch?v=YbixL2pA1cI" rel="nofollow">https://www.youtube.com/watch?v=YbixL2pA1cI</a></div><figcaption><em>Linux command-line fundamentals, including system access and practical administration.</em></figcaption></figure>
<h2 class="wp-block-heading">Signals are requests, not guaranteed shutdowns</h2>
<p class="wp-block-paragraph">Use <code>kill -TERM 1234</code> to request a graceful shutdown, or <code>kill -0 1234</code> to check process existence and signaling permission without sending a termination signal.</p>
<p class="wp-block-paragraph"><code>SIGTERM</code> requests termination and gives a process an opportunity to clean up. <code>kill -0</code> checks whether the process exists and whether you have permission to signal it; it does not stop anything. Do not use <code>SIGKILL</code> as a routine first step, particularly on databases, storage services, or production workloads. Verify the PID and service owner first.</p>
<h2 class="wp-block-heading">Practice lab</h2>
<ol class="wp-block-list"><li>Run <code>sleep 120 &amp;</code> in a test shell.</li><li>Find the process with <code>pgrep -a sleep</code>.</li><li>Inspect its PID and parent with <code>ps -o pid,ppid,stat,comm -p PID</code>.</li><li>Send <code>kill -TERM PID</code> using the PID you verified.</li><li>Confirm the process is gone. Do not target unrelated processes.</li></ol>
<h2 class="wp-block-heading">Knowledge check</h2>
<p class="wp-block-paragraph"><strong>1.</strong> How does <code>ps</code> differ from <code>top</code>? <strong>2.</strong> What does PPID mean? <strong>3.</strong> Why should you verify a PID immediately before signaling it? <strong>4.</strong> What signal does <code>kill -TERM</code> request?</p>
<h2 class="wp-block-heading">Answer guide</h2>
<p class="wp-block-paragraph">1. <code>ps</code> shows a snapshot, while <code>top</code> updates interactively. 2. Parent process ID. 3. PIDs may be reused and targeting the wrong process is dangerous. 4. SIGTERM, a request for orderly termination.</p>
<p class="wp-block-paragraph">Continue practicing with the <a href="https://training.linuxfoundation.org/training/introduction-to-linux/">Linux Foundation Introduction to Linux</a> course and the <a href="https://man7.org/linux/man-pages/man1/ps.1.html">Linux ps manual</a>.</p>