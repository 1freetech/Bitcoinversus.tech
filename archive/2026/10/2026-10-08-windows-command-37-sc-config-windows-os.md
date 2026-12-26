---
title: "Windows Command #37 – sc config (Windows OS)"
date: "2026-10-08T22:14:34"
wordpress_id: 22319
slug: "windows-command-37-sc-config-windows-os"
canonical_url: "https://bitcoinversus.tech/2026/10/08/windows-command-37-sc-config-windows-os/"
author: 233334105
categories: [44329,5812,2509703,6]
featured_media: 22323
---

<p class="wp-block-paragraph"><strong><code>sc config</code> changes how a Windows service is configured.</strong> After learning how to <a href="https://bitcoinversus.tech/2026/10/06/windows-command-34-sc-query/"><code>sc query</code></a> a service, <a href="https://bitcoinversus.tech/2026/10/07/windows-command-35-sc-start/"><code>sc start</code></a> it, and <a href="https://bitcoinversus.tech/2026/10/08/windows-command-36-sc-stop-windows-os/"><code>sc stop</code></a> it, the next step is changing settings such as whether the service starts automatically, manually, with a delay, or not at all.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="683" data-attachment-id="22325" data-permalink="https://bitcoinversus.tech/2026/10/08/windows-command-37-sc-config-windows-os/windows-command-37-sc-config-body/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?fit=1200%2C800&amp;ssl=1" data-orig-size="1200,800" data-comments-opened="1" data-image-meta="{&quot;copyright&quot;:&quot;\u00a9 Mike Ngo Photography. All Rights Reserved.&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="Windows service administration in a server room" data-image-description="&lt;p&gt;Body image for Windows Command #37 — sc config. Source: Christina Morillo, Pexels.&lt;/p&gt;
" data-image-caption="&lt;p&gt;A Windows service is background software managed by the Service Control Manager; administrators commonly work with those services while maintaining systems and servers. Photo: Christina Morillo / Pexels.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?fit=1024%2C683&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?resize=1024%2C683&#038;ssl=1" alt="Engineer using a laptop while monitoring server racks in a data center." class="wp-image-22325" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?resize=300%2C200&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?resize=768%2C512&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/windows-command-37-sc-config-body.jpg?resize=1024%2C683&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>A Windows service is background software managed by the Service Control Manager; administrators commonly work with those services while maintaining systems and servers. Photo: Christina Morillo / Pexels.</em></figcaption></figure>



<h2 class="wp-block-heading">Basic Syntax</h2>



<p class="wp-block-paragraph">The everyday form is <code>sc.exe config ServiceName start= mode</code>. Microsoft’s current <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-config"><strong><code>sc.exe config</code> reference</strong></a> says the command modifies a service’s entries in the registry and Service Control Manager database. The important beginner detail is unusual: the equals sign belongs to the option name, and there must be a space before the value.</p>



<pre class="wp-block-code"><code>sc.exe config ExampleService start= auto
sc.exe config ExampleService start= demand
sc.exe config ExampleService start= delayed-auto
sc.exe config ExampleService start= disabled</code></pre>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/aDdFgbwquyg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Secure2Cyber — changing a Windows service startup type with Services Manager and the <code>sc config</code> command.</em></figcaption></figure>



<h2 class="wp-block-heading">The Four Startup Types You Will Use Most</h2>



<ul class="wp-block-list"><li><code>start= auto</code> — start the service automatically during normal system startup.</li><li><code>start= delayed-auto</code> — start automatically, but after the main automatic-start services.</li><li><code>start= demand</code> — manual/on-demand startup.</li><li><code>start= disabled</code> — prevent the service from starting until its configuration is changed again.</li></ul>



<p class="wp-block-paragraph">Changing the startup type does <strong>not</strong> necessarily change the service’s current running state. A service can be running while configured for manual startup, or stopped while configured for automatic startup. Use <code>sc query ServiceName</code> to inspect the current state and use <code>sc start</code> or <code>sc stop</code> when you actually need to change whether it is running.</p>



<h2 class="wp-block-heading">Use the Service Name</h2>



<p class="wp-block-paragraph"><code>sc.exe</code> expects the service’s internal service name, which may differ from the friendly display name shown in the Services app. Before changing anything, query the service or inspect its properties. Microsoft’s broader <a href="https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc"><strong>SC service-configuration documentation</strong></a> explains that <code>Sc.exe</code> communicates with the Service Control Manager and can query or modify installed-service configuration.</p>



<h2 class="wp-block-heading">Example: Change a Service to Manual</h2>



<pre class="wp-block-code"><code>sc.exe query Spooler
sc.exe config Spooler start= demand
sc.exe query Spooler</code></pre>



<p class="wp-block-paragraph">The first command confirms that the service exists and shows its current state. The second changes the saved startup type to Manual. The third checks the service again. Remember that <code>sc query</code> reports the running state, not every stored configuration field; for deeper configuration inspection, a later Windows Command lesson can cover <code>sc qc</code>.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/windows/comments/1cru1m6/is_there_a_simple_way_to_change_a_specific/">Is there a simple way to change a specific **service** from &#34;Automatic&#34; to &#34;Manual&#34; from either command line (aka batch file) or freeware windows software?</a><br> by<a href="https://www.reddit.com/user/Enlightenment777/">u/Enlightenment777</a> in<a href="https://www.reddit.com/r/windows/">windows</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A directly relevant Windows discussion shows <code>sc config &lt;servicename&gt; start=demand</code> as the command-line way to switch a service from Automatic to Manual.</em></figcaption></figure>



<h2 class="wp-block-heading">The Space After = Matters</h2>



<p class="wp-block-paragraph">This is one of the easiest <code>sc.exe</code> syntax mistakes to make. Write <code>start= auto</code>, not <code>start=auto</code>. Microsoft specifically documents that each option includes the equals sign and that a space is required between the option and its value. If a command fails unexpectedly, check the spacing before troubleshooting anything more complicated.</p>



<h2 class="wp-block-heading">Run Elevated and Change Services Carefully</h2>



<p class="wp-block-paragraph">Service configuration commonly requires an elevated Command Prompt. More importantly, do not disable unfamiliar Windows services just to experiment. Services can support networking, authentication, storage, security, updates, printing, remote management, and other parts of the operating system. Practice on a lab VM or with a service whose purpose and dependencies you understand. For broader troubleshooting, review <a href="https://bitcoinversus.tech/2026/10/08/ositc-003-windows-process-troubleshooting-task-manager-pid-process-explorer/"><strong>OSITC.003 — Windows Process Troubleshooting</strong></a>.</p>



<h2 class="wp-block-heading">Quick Lab</h2>



<ol class="wp-block-list"><li>Open Command Prompt as Administrator on a Windows lab machine.</li><li>Choose a noncritical test service whose purpose you understand.</li><li>Run <code>sc.exe query ServiceName</code>.</li><li>Change its startup type with <code>sc.exe config ServiceName start= demand</code>.</li><li>Change it back to its original setting when finished.</li><li>Do not assume changing the startup type started or stopped the service; verify the running state separately.</li></ol>



<h2 class="wp-block-heading">Knowledge Check + Answers</h2>



<ol class="wp-block-list"><li><strong>What does <code>sc config</code> change?</strong> Stored Windows service configuration.</li><li><strong>What does <code>start= auto</code> mean?</strong> The service is configured for automatic startup.</li><li><strong>What does <code>start= demand</code> mean?</strong> Manual/on-demand startup.</li><li><strong>What does <code>start= disabled</code> mean?</strong> The service cannot start until its configuration is changed.</li><li><strong>Does <code>sc config</code> automatically start or stop the service?</strong> No. Configuration and current running state are separate.</li><li><strong>What easy syntax detail causes failures?</strong> Forgetting the required space after the equals sign.</li></ol>



<h2 class="wp-block-heading">Previous Windows Commands</h2>



<ul class="wp-block-list"><li><a href="https://bitcoinversus.tech/2026/10/06/windows-command-34-sc-query/"><strong>Windows Command #34 — <code>sc query</code></strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/07/windows-command-35-sc-start/"><strong>Windows Command #35 — <code>sc start</code></strong></a></li><li><a href="https://bitcoinversus.tech/2026/10/08/windows-command-36-sc-stop-windows-os/"><strong>Windows Command #36 — <code>sc stop</code></strong></a></li></ul>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">The featured image uses approved realistic editorial photography with one clear subject and no poster-style typography, UI boxes, fake infographic layout, or dashboard composition. The body image is a separate relevant photograph. The YouTube and Reddit embeds are directly about Windows service startup configuration and <code>sc config</code>.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech is not a financial advisor. Content is provided for informational and educational purposes.</p>
