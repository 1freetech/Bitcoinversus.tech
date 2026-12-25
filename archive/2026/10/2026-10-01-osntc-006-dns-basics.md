---
post_id: 19831
title: "OSNTC.006: DNS Basics"
date: "2026-10-01T12:17:19"
modified: "2026-10-01T12:17:55"
permalink: "https://bitcoinversus.tech/2026/10/01/osntc-006-dns-basics/"
categories: [44329, 5812, 2509703, 6]
featured_media: 19834
status: "publish"
---

<p class="wp-block-paragraph"><strong>DNS</strong> stands for <strong>Domain Name System</strong>. Its basic job is to help devices turn easy-to-remember names such as <code>example.com</code> into IP addresses that computers can use to communicate.</p>
<p class="wp-block-paragraph">This lesson follows <a href="https://bitcoinversus.tech/2026/10/01/osntc-005-dhcp-basics/">OSNTC.005: DHCP Basics</a>. DHCP can give a device its network settings, including DNS-server addresses. DNS then helps that device find services by name.</p>
<h2 class="wp-block-heading">Names and IP Addresses</h2>
<p class="wp-block-paragraph">People usually remember names better than long numeric addresses. DNS connects those two ideas. You enter a name; a DNS lookup can return the IP address associated with that name.</p>
<h2 class="wp-block-heading">A Simple DNS Lookup</h2>
<ol class="wp-block-list"><li>You enter a domain name.</li><li>Your device asks its configured DNS resolver for an answer.</li><li>The DNS system finds or retrieves the appropriate record.</li><li>The resolver returns the answer to your device.</li><li>Your device can then contact the destination using the returned address.</li></ol>
<h2 class="wp-block-heading">Video: How DNS Works</h2>
<p class="wp-block-paragraph">This PowerCert Animated Videos lesson gives a beginner-friendly visual explanation of DNS resolution, including resolvers, root servers, domain servers, and authoritative name servers.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/mpQZVYPuDGU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">DNS Resolver</h2>
<p class="wp-block-paragraph">A <strong>DNS resolver</strong> is the DNS server your device asks for help. Your laptop, phone, server, or mining-management computer may receive the resolver address automatically through DHCP or use one that was configured manually.</p>
<h2 class="wp-block-heading">A and AAAA Records</h2>
<p class="wp-block-paragraph">An <strong>A record</strong> maps a name to an IPv4 address. An <strong>AAAA record</strong> maps a name to an IPv6 address. There are many other DNS record types, but these two make the basic name-to-address idea easy to see.</p>
<h2 class="wp-block-heading">Test DNS With nslookup</h2>
<pre class="wp-block-code"><code>nslookup example.com</code></pre>
<p class="wp-block-paragraph"><code>nslookup</code> can ask DNS for information about a name. A technician can use it to separate a name-resolution problem from a more general network-connectivity problem.</p>
<h2 class="wp-block-heading">Simple Troubleshooting Example</h2>
<p class="wp-block-paragraph">Imagine a computer can reach its default gateway but a website name will not resolve. Check the computer&#8217;s DNS-server setting, then try <code>nslookup</code>. If DNS fails while basic IP connectivity works, the problem may be related to name resolution rather than the Ethernet link itself.</p>
<h2 class="wp-block-heading">Data Center Example</h2>
<p class="wp-block-paragraph">A technician may be able to ping a server by IP address but fail to reach it by hostname. That difference is a useful clue: the network path may be working while DNS configuration or records need attention.</p>
<h2 class="wp-block-heading">Bitcoin Mining Example</h2>
<p class="wp-block-paragraph">A mining machine may be configured with a pool hostname instead of a numeric IP address. DNS must resolve that hostname before the miner can connect to the destination. A DNS failure can therefore look like a pool-connectivity problem even when the local network is otherwise online.</p>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Explain DNS in one sentence.</li><li>Find the DNS-server address configured on your computer.</li><li>Run <code>nslookup example.com</code>.</li><li>Identify the name you queried and the address returned.</li><li>Explain why reaching an IP address but not a hostname can point toward DNS.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph">DNS translates human-friendly names into network information such as IP addresses. For a technician, the essential skills are knowing what DNS does, identifying the configured resolver, testing a lookup, and recognizing when a problem is specifically about name resolution.</p>