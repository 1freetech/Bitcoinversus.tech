---
title: "Windows Command #38 – sc qc (Windows OS)"
date: "2026-10-08T22:26:38"
wordpress_id: 22331
slug: "windows-command-38-sc-qc-windows-os"
canonical_url: "https://bitcoinversus.tech/2026/10/08/windows-command-38-sc-qc-windows-os/"
author: 233334105
categories: [44329,5812,2509703,6]
featured_media: 22329
---

<p class="wp-block-paragraph"><strong><code>sc qc</code> asks Windows for the stored configuration of a service.</strong> It is the natural read-only follow-up to <a href="https://bitcoinversus.tech/2026/10/08/windows-command-37-sc-config-windows-os/"><strong>Windows Command #37 — <code>sc config</code></strong></a>. Where <code>sc config</code> changes settings, <code>sc qc</code> lets you inspect important settings such as the startup type, executable path, service account, display name, dependencies, and error-control behavior.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="683" data-attachment-id="22330" data-permalink="https://bitcoinversus.tech/windows-command-38-sc-qc-body/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?fit=1200%2C800&amp;ssl=1" data-orig-size="1200,800" data-comments-opened="1" data-image-meta="{&quot;orientation&quot;:&quot;1&quot;}" data-image-title="Inspecting Windows service configuration" data-image-description="&lt;p&gt;Body image for Windows Command #38 — sc qc. Source: Field Engineer / Pexels.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Service configuration inspection is a normal systems-administration task when troubleshooting startup behavior, executable paths, service accounts, and dependencies. Photo: Field Engineer / Pexels.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?fit=1024%2C683&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?resize=1024%2C683&#038;ssl=1" alt="Field engineer using a laptop while working beside server and network hardware." class="wp-image-22330" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?resize=300%2C200&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?resize=768%2C512&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-38-sc-qc-body.jpg?resize=1024%2C683&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Service configuration inspection is a normal systems-administration task when troubleshooting startup behavior, executable paths, service accounts, and dependencies. Photo: Field Engineer / Pexels.</em></figcaption></figure>



<h2 class="wp-block-heading">Basic Syntax</h2>


<p class="wp-block-paragraph"><code>sc.exe qc ServiceName</code></p>


<p class="wp-block-paragraph">Microsoft documents <code>qc</code> as one of the commands available through <a href="https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc"><strong>Sc.exe</strong></a>, the command-line interface to the Windows Service Control Manager. Use the internal service name rather than assuming the friendly display name is identical. If you do not know the service name yet, review <a href="https://bitcoinversus.tech/2026/10/06/windows-command-34-sc-query/"><strong>Windows Command #34 — <code>sc query</code></strong></a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/gnX18cbT9HE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Windows service management from Command Prompt, including the <code>sc</code> workflow used to inspect and control services.</em></figcaption></figure>



<h2 class="wp-block-heading">What the Output Tells You</h2>



<p class="wp-block-paragraph">A typical <code>sc.exe qc</code> result exposes the service’s saved configuration rather than its moment-to-moment running state. That difference is important. <code>sc query</code> answers questions such as “Is it running?” while <code>sc qc</code> answers questions such as “What executable starts this service, under which account, and with which startup policy?”</p>



<pre class="wp-block-code"><code>sc.exe qc Spooler</code></pre>



<ul class="wp-block-list"><li><strong>SERVICE_NAME</strong> — the internal Windows service name.</li><li><strong>TYPE</strong> — the kind of service or driver.</li><li><strong>START_TYPE</strong> — automatic, manual/on-demand, disabled, or another supported start mode.</li><li><strong>ERROR_CONTROL</strong> — how Windows treats a startup failure.</li><li><strong>BINARY_PATH_NAME</strong> — the executable path and, when present, command-line arguments used to launch the service.</li><li><strong>LOAD_ORDER_GROUP</strong> — the service’s load-order group when one is configured.</li><li><strong>DISPLAY_NAME</strong> — the human-friendly service name.</li><li><strong>DEPENDENCIES</strong> — services or groups that must be available first.</li><li><strong>SERVICE_START_NAME</strong> — the account under which the service is configured to run.</li></ul>



<h2 class="wp-block-heading">Why BINARY_PATH_NAME Matters</h2>



<p class="wp-block-paragraph"><code>BINARY_PATH_NAME</code> is one of the most useful fields during troubleshooting. It tells you what Windows is actually configured to launch for that service. If a service exists but fails to start, this path can help you check whether the executable still exists, whether the path is correct, whether expected arguments are present, and whether the installation points to the location you expected. A practical <a href="https://superuser.com/questions/701481/discover-a-services-binary-path-using-the-command-line"><strong>Super User example</strong></a> demonstrates using <code>sc qc</code> specifically to expose a service’s executable path.</p>



<h2 class="wp-block-heading">START_TYPE Is Configuration, Not Status</h2>



<p class="wp-block-paragraph">If <code>sc qc</code> reports <code>AUTO_START</code>, that tells you the service is configured for automatic startup. It does <strong>not</strong> prove the service is running right now. A service can be configured for automatic startup and still be stopped because it failed, was manually stopped, or has not yet completed startup. Pair <code>sc qc</code> with <a href="https://bitcoinversus.tech/2026/10/06/windows-command-34-sc-query/"><code>sc query</code></a> when you need both configuration and current state.</p>



<h2 class="wp-block-heading">Inspect Before You Change</h2>



<p class="wp-block-paragraph">A safe Windows service workflow is <strong>query first, inspect configuration second, change only when necessary, then verify again</strong>. For example, before changing a startup type with <a href="https://bitcoinversus.tech/2026/10/08/windows-command-37-sc-config-windows-os/"><code>sc config</code></a>, record the original <code>START_TYPE</code>, executable path, service account, and dependencies with <code>sc qc</code>. That gives you a baseline and makes rollback much easier.</p>



<pre class="wp-block-code"><code>sc.exe query Spooler
sc.exe qc Spooler
sc.exe config Spooler start= demand
sc.exe qc Spooler
sc.exe query Spooler</code></pre>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/PowerShell/comments/obr5bq/getting_services_status_via_sc_command_instead_of/">Getting services status via SC command instead of powershell</a><br> by<a href="https://www.reddit.com/user/maxcoder88/">u/maxcoder88</a> in<a href="https://www.reddit.com/r/PowerShell/">PowerShell</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A directly relevant PowerShell discussion shows the practical <code>sc qc Spooler</code> output, including startup type, binary path, dependencies, and service account.</em></figcaption></figure>



<h2 class="wp-block-heading">Use sc.exe in PowerShell</h2>



<p class="wp-block-paragraph">As covered earlier in the command series, classic Windows PowerShell can interpret <code>sc</code> as an alias for <code>Set-Content</code>. Writing <code>sc.exe qc ServiceName</code> removes that ambiguity and makes documentation easier to copy between Command Prompt and PowerShell.</p>



<h2 class="wp-block-heading">Quick Lab</h2>



<ol class="wp-block-list"><li>Open Command Prompt as Administrator on a Windows lab machine.</li><li>Choose a service you understand, such as a noncritical lab service.</li><li>Run <code>sc.exe query ServiceName</code> and note the current running state.</li><li>Run <code>sc.exe qc ServiceName</code>.</li><li>Identify the <code>START_TYPE</code>, <code>BINARY_PATH_NAME</code>, <code>DISPLAY_NAME</code>, <code>DEPENDENCIES</code>, and <code>SERVICE_START_NAME</code>.</li><li>Compare the configuration output with the current-state output from <code>sc query</code>.</li><li>Do not change anything unless the lab specifically requires it.</li></ol>



<h2 class="wp-block-heading">Knowledge Check + Answers</h2>



<ol class="wp-block-list"><li><strong>What does <code>sc qc</code> do?</strong> It queries the stored configuration of a Windows service.</li><li><strong>Which field shows the executable used by the service?</strong> <code>BINARY_PATH_NAME</code>.</li><li><strong>Which field shows the configured startup policy?</strong> <code>START_TYPE</code>.</li><li><strong>Does <code>AUTO_START</code> prove the service is currently running?</strong> No.</li><li><strong>Which field identifies the configured service account?</strong> <code>SERVICE_START_NAME</code>.</li><li><strong>Why run <code>sc qc</code> before <code>sc config</code>?</strong> To capture the original configuration before making a change.</li></ol>



<h2 class="wp-block-heading">Previous Windows Commands</h2>



<ul class="wp-block-list"><li><a href="https://bitcoinversus.tech/2026/10/06/windows-command-34-sc-query/"><strong>#34 — <code>sc query</code></strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/07/windows-command-35-sc-start/"><strong>#35 — <code>sc start</code></strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/08/windows-command-36-sc-stop-windows-os/"><strong>#36 — <code>sc stop</code></strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/08/windows-command-37-sc-config-windows-os/"><strong>#37 — <code>sc config</code></strong></a></li></ul>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">The featured image follows the current art rule: approved realistic editorial photography, one clear subject, no UI/dashboard boxes, no fake infographic layout, and no poster-style headline composition. The body image is separate. The video and Reddit embeds are directly relevant to Windows service administration and <code>sc</code> configuration inspection.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech is not a financial advisor. Content is provided for informational and educational purposes.</p>
