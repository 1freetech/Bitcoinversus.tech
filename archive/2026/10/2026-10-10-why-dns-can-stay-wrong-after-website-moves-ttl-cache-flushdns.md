---
title: "Why DNS Can Stay Wrong After a Website Moves — TTL, Caches, and FlushDNS Explained"
date: 2026-10-10
published: "2026-10-10T09:38:09"
modified: "2026-10-10T09:38:54"
wordpress_post_id: 23192
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/why-dns-can-stay-wrong-after-website-moves-ttl-cache-flushdns/"
featured_media_id: 23190
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">You move a website to a new server, change its DNS record, and confirm the new address is correct. Yet one computer still reaches the old server while another loads the new one. That usually does not mean DNS is “broken.” It means one of the caches between the user and the authoritative DNS server still has a valid older answer.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech has covered the foundation from several angles, including the 2025 <a href="https://bitcoinversus.tech/2025/03/29/dns-domain-name-system/">DNS overview</a>, the later <a href="https://bitcoinversus.tech/2025/04/26/domain-name-system-overview/">Domain Name System overview</a>, and the 2024 <a href="https://bitcoinversus.tech/2024/11/22/command-4-nslookup-windows-os/">nslookup command guide</a>. The key idea is simple: DNS translates names into network information, but those answers are deliberately reused for a period of time instead of being rediscovered for every request.</p>



<h2 class="wp-block-heading">The TTL Is a Permission to Cache</h2>



<p class="wp-block-paragraph">Every DNS resource record can carry a TTL, or time to live. <a href="https://www.rfc-editor.org/rfc/rfc1035.html">RFC 1035</a> defines TTL as the interval, in seconds, during which a DNS record may be cached before the source should be consulted again. If an A record changes from one IP address to another while a resolver still has 1,200 seconds remaining on the old answer, that resolver can keep returning the old address until its timer expires.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="533" data-attachment-id="23191" data-permalink="https://bitcoinversus.tech/dns-tree-wikimedia/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?fit=1172%2C610&amp;ssl=1" data-orig-size="1172,610" data-comments-opened="1" data-image-title="DNS tree hierarchy" data-image-description="&lt;p&gt;Source: https://commons.wikimedia.org/wiki/File:DNS_tree.jpg — Author: Jane Kruch — License: CC BY-SA 3.0.&lt;/p&gt;
" data-image-caption="&lt;p&gt;DNS hierarchy visual by Jane Kruch, via Wikimedia Commons, licensed CC BY-SA 3.0.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?fit=1024%2C533&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?resize=1024%2C533&#038;ssl=1" alt="A tree analogy illustrating DNS hierarchy from root to branches and leaves." class="wp-image-23191" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?w=1172&amp;ssl=1 1172w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?resize=125%2C65&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?resize=300%2C156&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?resize=768%2C400&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/dns-tree-wikimedia.jpg?resize=1024%2C533&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>DNS is hierarchical rather than one giant server. Illustration by Jane Kruch via Wikimedia Commons, CC BY-SA 3.0.</em></figcaption></figure>



<p class="wp-block-paragraph">This is why DNS changes are often described as “propagating,” although that word can be misleading. A changed record does not necessarily have to copy itself sequentially across the entire internet. More often, authoritative servers have the new answer immediately while recursive resolvers continue serving previously cached data until the relevant TTL expires.</p>



<h2 class="wp-block-heading">There Can Be More Than One Cache</h2>



<p class="wp-block-paragraph">A lookup can encounter caching at several layers. Your browser may remember a result. Your operating system can maintain a DNS client resolver cache. Your router or local network may forward requests to another caching resolver. Your ISP, enterprise resolver, or public DNS service may also have an answer saved. The newer <a href="https://bitcoinversus.tech/2026/10/06/easy-tech-read-what-happens-when-you-type-a-website-into-your-browser/">browser request walkthrough</a> shows where DNS fits before the browser ever opens the web connection.</p>



<p class="wp-block-paragraph">Cloudflare&#8217;s explanation of <a href="https://www.cloudflare.com/learning/dns/what-is-a-dns-server/">DNS servers and recursive resolvers</a> makes the efficiency benefit clear: when a recursive resolver already has a cached answer, it can skip the full trip through root, top-level-domain, and authoritative nameservers. That saves time and reduces DNS traffic. The tradeoff is that a recently changed record can remain temporarily stale.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/mpQZVYPuDGU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>PowerCert Animated Videos walks through recursive resolvers, root servers, TLD servers, and authoritative DNS.</em></figcaption></figure>



<h2 class="wp-block-heading">What FlushDNS Actually Clears</h2>



<p class="wp-block-paragraph">On Windows, <code>ipconfig /flushdns</code> clears the local DNS client resolver cache. Microsoft&#8217;s <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig">official ipconfig documentation</a> specifically describes the command as a troubleshooting tool for discarding cached entries, including negative cache entries. BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/09/25/command-14-ipconfig-windows-os/">ipconfig field guide</a> places it in a wider workflow alongside adapter configuration and DHCP checks.</p>



<p class="wp-block-paragraph">Useful Windows commands for this check are <code>ipconfig /displaydns</code>, <code>ipconfig /flushdns</code>, and <code>nslookup example.com</code>.</p>



<p class="wp-block-paragraph">The first command lets you inspect what Windows currently remembers. The second clears that local cache. The third asks DNS for a fresh lookup path and is especially useful when paired with the newer <a href="https://bitcoinversus.tech/2026/09/27/windows-command-16-nslookup-check-dns-from-command-prompt/">nslookup troubleshooting guide</a>.</p>



<p class="wp-block-paragraph">But flushing your PC does not erase a stale record stored in your ISP&#8217;s recursive resolver, a corporate resolver, or another upstream cache. That distinction matters. If several devices using the same resolver all receive the same old address, the stale data may be upstream rather than on one computer.</p>



<h2 class="wp-block-heading">Negative Caching Can Remember Failure Too</h2>



<p class="wp-block-paragraph">DNS can cache the absence of an answer as well as the presence of one. Suppose you query a hostname before it exists and receive an NXDOMAIN response. A resolver may temporarily cache that negative result. If the record is created seconds later, the hostname can still appear nonexistent to clients using the resolver that cached the earlier failure.</p>



<p class="wp-block-paragraph">This is one reason “it works on my phone but not my workstation” can be a useful clue. The devices may be using different caches, different resolvers, or simply different remaining TTLs. The site&#8217;s newer <a href="https://bitcoinversus.tech/2026/10/01/osntc-006-dns-basics/">DNS Basics lesson</a> provides the beginner model; this cache behavior is what that model looks like during real troubleshooting.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">The explosion of AI-bot traffic, representing over 10 billion requests per week, has opened up new challenges and opportunities for cache design. We look at some of the ways AI bot traffic differs from humans, how this impacts CDN cache, and some early ideas for how Cloudflare is…</p>&mdash; Cloudflare (@Cloudflare) <a href="https://x.com/Cloudflare/status/2039690176843170070?ref_src=twsrc%5Etfw">April 2, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Cloudflare discusses why cache design matters at internet scale; DNS caching is a different layer, but the same core tradeoff appears repeatedly: reuse data for speed, then decide how long it should remain valid.</em></figcaption></figure>



<h2 class="wp-block-heading">A Better Troubleshooting Order</h2>



<ol class="wp-block-list"><li>Confirm the authoritative DNS record is actually correct.</li><li>Use <code>nslookup</code> or another DNS tool to see which answer your configured resolver returns.</li><li>Inspect and, when appropriate, clear the local operating-system cache.</li><li>Try a different resolver to determine whether the stale answer is upstream.</li><li>Compare results from another network, such as cellular data, before changing unrelated browser or server settings.</li></ol>



<p class="wp-block-paragraph">That sequence avoids a common mistake: clearing every cache and rebooting everything before identifying which layer is actually stale. It also connects naturally to broader network troubleshooting covered in BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2025/03/25/comparing-and-contrasting-common-network-configuration-concepts/">network configuration fundamentals</a>.</p>



<h2 class="wp-block-heading">The Big Idea</h2>



<p class="wp-block-paragraph">DNS caching is not an accident. It is one of the reasons the naming system can scale without forcing every lookup to start at the root. TTLs let administrators balance freshness against efficiency. When a website moves, the old address can remain visible for a while because different caches are counting down independently.</p>



<p class="wp-block-paragraph">So when DNS appears “wrong,” the useful question is not merely “Did I change the record?” It is: <strong>Which resolver answered me, what did it cache, and how long is that answer still allowed to live?</strong></p>
