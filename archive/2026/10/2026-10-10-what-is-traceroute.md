---
title: "What Is Traceroute?"
date: 2026-10-10
published: "2026-10-10T10:33:36"
modified: "2026-10-10T10:33:36"
wordpress_post_id: 23228
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/what-is-traceroute/"
featured_media_id: 23225
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">When a website feels slow or a server suddenly becomes unreachable, the problem is not always at the destination. Sometimes the trouble is somewhere in between. <strong>Traceroute</strong> is the tool that helps you see that path.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech has covered the command itself before in the 2024 <a href="https://bitcoinversus.tech/2024/11/18/command-2-tracert-windows-os/">tracert guide</a> and the newer 2026 <a href="https://bitcoinversus.tech/2026/09/27/windows-command-17-tracert/">Windows tracert update</a>. This evergreen explains the bigger idea: what traceroute is actually measuring and what the results really mean.</p>



<h2 class="wp-block-heading">Traceroute Shows the Hops</h2>



<p class="wp-block-paragraph">Internet traffic usually crosses several routers before it reaches a website, cloud service, game server, mining pool, or remote machine. Traceroute sends probe packets toward the destination and records the routers that respond along the way. Each router it discovers is called a <strong>hop</strong>.</p>



<p class="wp-block-paragraph">On Windows the command is usually <code>tracert example.com</code>. On Linux and many Unix-like systems it is commonly <code>traceroute example.com</code>. Cloudflare&#8217;s <a href="https://developers.cloudflare.com/support/troubleshooting/general-troubleshooting/gathering-information-for-troubleshooting-sites/">network troubleshooting guidance</a> recommends traceroute for connection timeouts, slow connections, and identifying where a path problem may be occurring.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="834" height="151" data-attachment-id="23226" data-permalink="https://bitcoinversus.tech/traceroute-linux-wikimedia/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?fit=834%2C151&amp;ssl=1" data-orig-size="834,151" data-comments-opened="1" data-image-title="Traceroute on Linux" data-image-description="&lt;p&gt;Source: https://commons.wikimedia.org/wiki/File:Traceroute_screenshot.png&lt;/p&gt;
" data-image-caption="&lt;p&gt;Traceroute output on Linux. Screenshot by VulcanSphere via Wikimedia Commons; GPL-licensed software screenshot.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?fit=834%2C151&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?resize=834%2C151&#038;ssl=1" alt="Terminal screenshot showing traceroute output on Linux." class="wp-image-23226" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?w=834&amp;ssl=1 834w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?resize=125%2C23&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?resize=300%2C54&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/traceroute-linux-wikimedia.png?resize=768%2C139&amp;ssl=1 768w" sizes="auto, (max-width: 834px) 100vw, 834px" /><figcaption class="wp-element-caption"><em>A real traceroute running on Linux. Screenshot by VulcanSphere via Wikimedia Commons.</em></figcaption></figure>



<h2 class="wp-block-heading">How It Finds Each Router</h2>



<p class="wp-block-paragraph">The trick is the IP packet&#8217;s <strong>TTL</strong>, or time to live. Routers reduce the TTL as they forward a packet. <a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812</a> explains that when the value reaches zero, the router discards the packet and normally sends an ICMP Time Exceeded message back to the source.</p>



<p class="wp-block-paragraph">Traceroute deliberately starts with a very small TTL. A probe with TTL 1 expires at the first router. The next probe uses TTL 2 and reaches the second router. Then TTL 3 reaches the third. The process continues until the destination responds or the tool reaches its hop limit.</p>



<p class="wp-block-paragraph">That makes traceroute closely related to <a href="https://bitcoinversus.tech/2024/11/20/command-3-ping-windows-os/">ping</a> and <a href="https://bitcoinversus.tech/2026/04/09/icmp-computer-security-training/">ICMP</a>, but it answers a different question. Ping asks, “Can I reach it?” Traceroute asks, “What path am I taking to reach it?”</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/up3bcBLZS74?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>PowerCert Animated Videos explains traceroute and the hop-by-hop troubleshooting model.</em></figcaption></figure>



<h2 class="wp-block-heading">What the Numbers Mean</h2>



<p class="wp-block-paragraph">Each row normally shows a hop and one or more response times measured in milliseconds. A sudden jump can be worth investigating, but one slow-looking router does not automatically prove that router is causing a problem. Some routers give diagnostic traffic a low priority while still forwarding normal traffic quickly.</p>



<p class="wp-block-paragraph">The same caution applies to asterisks such as <code>* * *</code>. A router may simply refuse to answer traceroute probes. If later hops still respond normally, the missing reply is not proof that traffic stopped there.</p>



<p class="wp-block-paragraph">Cisco&#8217;s <a href="https://www.cisco.com/c/en/us/support/docs/ip/ip-routed-protocols/22826-traceroute.html">traceroute documentation</a> describes the tool as a way to determine the sequence of hops a packet traverses. That sequence is often more useful than staring at one isolated latency number.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">traceroute -A will try and reverse-lookup the ASNs for the IPs in your path</p>&mdash; Jonah ꙮ (@jonahedwards) <a href="https://x.com/jonahedwards/status/1445209276134223873?ref_src=twsrc%5Etfw">October 5, 2021</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A practical example of extending traceroute to expose autonomous-system information along the route.</em></figcaption></figure>



<h2 class="wp-block-heading">When Traceroute Helps</h2>



<p class="wp-block-paragraph">Traceroute is useful when one network can reach a service and another cannot, when latency suddenly increases, when traffic appears to take an unexpected path, or when you need evidence before escalating a problem to an ISP or hosting provider. It also pairs naturally with <a href="https://bitcoinversus.tech/2026/09/30/windows-command-18-pathping/">pathping</a>, which adds longer-term packet-loss measurements.</p>



<p class="wp-block-paragraph">For a broader troubleshooting toolkit, the older <a href="https://bitcoinversus.tech/2025/03/21/essential-tools-every-it-technician-should-have/">Essential Tools Every IT Technician Should Have</a> article provides useful context, while <a href="https://bitcoinversus.tech/2026/10/03/osntc-013-router-basics/">Router Basics</a> explains what those intermediate devices are actually doing with your packets.</p>



<h2 class="wp-block-heading">The Simple Way to Read It</h2>



<p class="wp-block-paragraph">Read traceroute from top to bottom. The first few hops are usually close to you. The middle hops often belong to ISPs, transit networks, or other infrastructure providers. The final hops approach the destination.</p>



<p class="wp-block-paragraph">If the trace stops, slows dramatically, or changes in a suspicious place, you now have a clue about where to investigate next. Traceroute does not solve the network problem by itself. It turns an invisible route into something you can inspect.</p>
