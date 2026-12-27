---
title: "OSNTC.026: DNS Troubleshooting — Resolver Settings, nslookup, dig, NXDOMAIN, SERVFAIL, and Packet Capture"
date: 2026-10-10
published: "2026-10-10T17:22:14"
modified: "2026-10-10T17:22:14"
wordpress_post_id: 23323
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/osntc-026-dns-troubleshooting-resolver-settings-nslookup-dig-nxdomain-servfail-packet-capture/"
featured_media_id: 23321
archive_source: signed-out WordPress REST rendered content
---

<h2 class="wp-block-heading">Key Takeaways</h2>



<ul class="wp-block-list"><li><strong>Prove basic IP connectivity before blaming DNS.</strong> If an IP address works but the hostname does not, name resolution becomes the primary suspect.</li><li><strong>Check which resolver the client is actually using.</strong> A correct DNS server elsewhere does not help a client pointed at the wrong one.</li><li><strong><code>nslookup</code> and <code>dig</code> let you query DNS directly.</strong> Query both the configured resolver and a known alternate resolver to isolate the fault.</li><li><strong>Read the failure type.</strong> <code>NXDOMAIN</code>, <code>SERVFAIL</code>, timeout, and a wrong answer point to different problems.</li><li><strong>DNS is more than A records.</strong> CNAME, AAAA, MX, PTR, NS, TXT, and other records can all affect troubleshooting.</li><li><strong>Packet capture can prove where the exchange stops.</strong> DNS commonly uses UDP or TCP port 53.</li></ul>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2026/10/01/osntc-006-dns-basics/"><strong>OSNTC.006: DNS Basics</strong></a> introduced the Domain Name System and the purpose of name resolution. The previous networking lesson, <a href="https://bitcoinversus.tech/2026/10/10/osntc-025-dhcp-troubleshooting-dora-apipa-relay-agents-ip-helper-address-and-packet-capture/"><strong>OSNTC.025: DHCP Troubleshooting</strong></a>, moved the technician track from basic service operation into fault isolation. DNS troubleshooting is the natural next step because a host can have a perfectly valid IP address and still appear “offline” to users if names do not resolve.</p>



<p class="wp-block-paragraph">The central troubleshooting rule is simple: <strong>separate connectivity from name resolution.</strong> Do not start by clearing random caches or changing DNS servers. First prove what layer is failing.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/fLQBL61TzNc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Professor Messer demonstrates common DNS failure symptoms and a practical troubleshooting workflow.</em></figcaption></figure>



<h2 class="wp-block-heading">First Prove Whether the Network Works Without DNS</h2>



<p class="wp-block-paragraph">If a user says “the internet is down,” test an IP address separately from a hostname. DNS problems can make web browsing, email, package managers, APIs, authentication, and cloud applications fail even though routing is fine.</p>



<pre class="wp-block-code"><code>ping 1.1.1.1
ping example.com</code></pre>



<p class="wp-block-paragraph">If the IP address is reachable but the hostname fails to resolve, you have strong evidence that the problem is in name resolution rather than basic Layer 3 reachability. That connects directly to <a href="https://bitcoinversus.tech/2026/10/02/osntc-010-icmp-ping-basics/"><strong>OSNTC.010: ICMP and Ping Basics</strong></a>.</p>



<p class="wp-block-paragraph">If neither the IP address nor the hostname works, DNS may not be the first problem. Recheck the client address, subnet mask, default gateway, VLAN, routing path, and physical link before going deeper into DNS.</p>



<h2 class="wp-block-heading">Check Which DNS Server the Client Is Actually Using</h2>



<p class="wp-block-paragraph">A resolver problem often begins with a simple configuration mismatch. The client may be using an old DNS server, a VPN-provided resolver, a home router, an unreachable internal server, or a stale DHCP option.</p>



<p class="wp-block-paragraph">On Windows, inspect the current network configuration:</p>



<pre class="wp-block-code"><code>ipconfig /all</code></pre>



<p class="wp-block-paragraph">Look for the active adapter and its listed DNS servers. PowerShell can also expose resolver configuration:</p>



<pre class="wp-block-code"><code>Get-DnsClientServerAddress</code></pre>



<p class="wp-block-paragraph">On Linux, the exact command depends on the resolver stack. Common checks include:</p>



<pre class="wp-block-code"><code>cat /etc/resolv.conf
resolvectl status
nmcli device show</code></pre>



<p class="wp-block-paragraph">The important question is not “What DNS server should this network use?” It is “What DNS server is this client actually asking right now?”</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="357" height="135" data-attachment-id="23322" data-permalink="https://bitcoinversus.tech/nslookup-screenshot-wikimedia/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?fit=357%2C135&amp;ssl=1" data-orig-size="357,135" data-comments-opened="1" data-image-title="nslookup Screenshot — Wikimedia Commons" data-image-description="&lt;p&gt;Source: Wikimedia Commons file Nslookup screenshot.png. Screenshot by VulcanSphere of Internet Systems Consortium nslookup output, licensed under MPL 2.0.&lt;/p&gt;
" data-image-caption="&lt;p&gt;nslookup command-line screenshot by VulcanSphere via Wikimedia Commons, free software screenshot under MPL 2.0.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?fit=357%2C135&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?resize=357%2C135&#038;ssl=1" alt="Linux terminal screenshot showing an nslookup DNS query and returned address records" class="wp-image-23322" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?w=357&amp;ssl=1 357w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?resize=125%2C47&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/nslookup-screenshot-wikimedia.png?resize=300%2C113&amp;ssl=1 300w" sizes="auto, (max-width: 357px) 100vw, 357px" /><figcaption class="wp-element-caption"><em>A real <code>nslookup</code> query showing resolver and answer information. Source: VulcanSphere / Wikimedia Commons; free software screenshot under MPL 2.0.</em></figcaption></figure>



<h2 class="wp-block-heading">Use nslookup to Test the Configured Resolver</h2>



<p class="wp-block-paragraph"><code>nslookup</code> is available on Windows and many Unix-like systems. A basic query asks the currently configured resolver for a name:</p>



<pre class="wp-block-code"><code>nslookup example.com</code></pre>



<p class="wp-block-paragraph">Pay attention to two things: the server that answered and the answer itself. A successful response proves that this resolver can return something for the name, but it does not automatically prove the answer is correct or current.</p>



<p class="wp-block-paragraph">You can bypass the configured resolver and query another server directly:</p>



<pre class="wp-block-code"><code>nslookup example.com 1.1.1.1
nslookup example.com 8.8.8.8</code></pre>



<p class="wp-block-paragraph">If the configured resolver fails but a known public resolver answers correctly, the local resolver path deserves attention. On a corporate network, however, internal names may intentionally exist only on internal DNS servers, so public DNS is a comparison tool—not an automatic replacement.</p>



<p class="wp-block-paragraph">Microsoft documents the command syntax and interactive query options in its <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup"><strong>nslookup reference</strong></a>.</p>



<h2 class="wp-block-heading">Use dig When You Need More Detail</h2>



<p class="wp-block-paragraph"><code>dig</code> provides detailed DNS response information and is especially common on Linux and Unix-like systems. A basic query looks like this:</p>



<pre class="wp-block-code"><code>dig example.com</code></pre>



<p class="wp-block-paragraph">Query a specific resolver by placing it after <code>@</code>:</p>



<pre class="wp-block-code"><code>dig @1.1.1.1 example.com
dig @192.168.1.53 internal.example.com</code></pre>



<p class="wp-block-paragraph">Ask for a particular record type:</p>



<pre class="wp-block-code"><code>dig example.com A
dig example.com AAAA
dig example.com MX
dig example.com TXT
dig example.com NS</code></pre>



<p class="wp-block-paragraph">The BIND tools documentation from the Internet Systems Consortium is the authoritative reference for <a href="https://bind9.readthedocs.io/en/latest/manpages.html#dig-dns-lookup-utility"><strong>dig</strong></a> and its query options.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/hYZY75xMjlY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Lawrence Systems demonstrates using <code>dig</code> specifically to troubleshoot and isolate DNS problems.</em></figcaption></figure>



<h2 class="wp-block-heading">Learn the Difference Between NXDOMAIN, SERVFAIL, Timeout, and a Wrong Answer</h2>



<p class="wp-block-paragraph">Not all DNS failures mean the same thing. The exact response is evidence.</p>



<figure class="wp-block-table"><table><thead><tr><th>Symptom</th><th>Meaning</th><th>What to investigate</th></tr></thead><tbody><tr><td><code>NXDOMAIN</code></td><td>The resolver reports that the queried name does not exist.</td><td>Spelling, search suffixes, authoritative zone data, stale negative cache, split DNS.</td></tr><tr><td><code>SERVFAIL</code></td><td>The resolver could not complete the query successfully.</td><td>Upstream resolver failure, DNSSEC validation, broken delegation, authoritative-server problems.</td></tr><tr><td>Timeout / no response</td><td>The query was sent but no usable reply arrived before the timeout.</td><td>Firewall, routing, resolver service state, blocked UDP/TCP 53, packet loss.</td></tr><tr><td>Wrong IP address</td><td>DNS answered, but the answer does not match the expected destination.</td><td>Stale cache, wrong zone, split-horizon view, hosts-file override, bad record.</td></tr><tr><td>Works on one resolver only</td><td>Different resolvers see different data or have different reachability.</td><td>Propagation, cache state, policy, internal zones, delegation, DNSSEC.</td></tr></tbody></table></figure>



<p class="wp-block-paragraph">A technician who records the exact failure code is already ahead of someone who reports only “DNS is broken.”</p>



<h2 class="wp-block-heading">A Successful Ping by IP but Failed Hostname Is a Classic DNS Clue</h2>



<pre class="wp-block-code"><code>ping 93.184.216.34
ping example.com</code></pre>



<p class="wp-block-paragraph">If the first test works and the second fails before sending ICMP packets because the name cannot be resolved, routing is probably not the immediate blocker. Move the investigation toward resolver configuration, DNS reachability, and the requested records.</p>



<p class="wp-block-paragraph">Do not overinterpret ping, however. A server can block ICMP and still serve DNS, HTTPS, or another application. Use the correct test for the service you are troubleshooting.</p>



<h2 class="wp-block-heading">Check the Record Type You Actually Need</h2>



<p class="wp-block-paragraph">A user may say “the domain resolves,” but the failing application may depend on a record other than an IPv4 A record.</p>



<ul class="wp-block-list"><li><strong>A:</strong> hostname to IPv4 address.</li><li><strong>AAAA:</strong> hostname to IPv6 address.</li><li><strong>CNAME:</strong> alias to another canonical name.</li><li><strong>MX:</strong> mail exchange destination.</li><li><strong>NS:</strong> authoritative name servers for a zone.</li><li><strong>PTR:</strong> reverse lookup from an address to a name.</li><li><strong>TXT:</strong> arbitrary text used by many verification, email, and security mechanisms.</li><li><strong>SRV:</strong> service-location information used by technologies such as Active Directory and some VoIP systems.</li></ul>



<p class="wp-block-paragraph">Query the record type the application actually requires instead of stopping after one A-record lookup.</p>



<h2 class="wp-block-heading">Check Local Cache and Overrides</h2>



<p class="wp-block-paragraph">DNS answers can be cached at several layers: the application, operating system, local caching resolver, enterprise DNS server, ISP resolver, or public recursive resolver. A stale answer on one layer can make two nearby computers behave differently.</p>



<p class="wp-block-paragraph">On Windows, inspect and clear the local DNS client cache when appropriate:</p>



<pre class="wp-block-code"><code>ipconfig /displaydns
ipconfig /flushdns</code></pre>



<p class="wp-block-paragraph">On systems using <code>systemd-resolved</code>, a common cache command is:</p>



<pre class="wp-block-code"><code>resolvectl flush-caches</code></pre>



<p class="wp-block-paragraph">Also check the local hosts file when one machine resolves a name differently from everyone else. A manual hosts entry can override normal DNS resolution for that device.</p>



<h2 class="wp-block-heading">TTL Explains Why Corrected Records May Not Change Everywhere Immediately</h2>



<p class="wp-block-paragraph">DNS records carry a time to live, or TTL, that tells caching resolvers how long they may reuse an answer. If a record was recently changed, different resolvers can temporarily return different answers because their caches expire at different times.</p>



<p class="wp-block-paragraph">This is not always “propagation” in the vague sense. Often the authoritative record is already correct while a recursive resolver is legitimately serving the previous answer until its TTL expires.</p>



<h2 class="wp-block-heading">Split DNS Can Make Internal and External Answers Intentionally Different</h2>



<p class="wp-block-paragraph">Corporate networks frequently use split DNS or split-horizon DNS. The same hostname can return one address to internal clients and another answer—or no answer—to public resolvers.</p>



<p class="wp-block-paragraph">This matters during VPN troubleshooting. A laptop may resolve an internal hostname correctly on the corporate VPN but fail on home Wi-Fi because the internal resolver is not reachable. Conversely, a VPN client that keeps using a public resolver may fail to resolve private corporate names even though the tunnel itself is established.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:500px" ><a href="https://www.reddit.com/r/LinuxTeck/comments/1vkigtc/dns_troubleshooting/">DNS Troubleshooting</a><br> by<a href="https://www.reddit.com/user/Expensive-Rice-2052/">u/Expensive-Rice-2052</a> in<a href="https://www.reddit.com/r/LinuxTeck/">LinuxTeck</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A recent Linux troubleshooting discussion highlights the same field workflow: separate connectivity from DNS, inspect resolver configuration, use <code>dig</code>, and test the local resolver path.</em></figcaption></figure>



<h2 class="wp-block-heading">DNS Uses UDP and TCP Port 53</h2>



<p class="wp-block-paragraph">Basic DNS queries commonly use UDP port 53, but TCP port 53 is also part of normal DNS operation. Large responses, retries after truncation, zone transfers, and other cases can require TCP. A firewall rule that permits only one transport can create intermittent or confusing failures.</p>



<p class="wp-block-paragraph">This builds on <a href="https://bitcoinversus.tech/2026/10/03/osntc-014-tcp-udp-transport-basics/"><strong>OSNTC.014: TCP and UDP Transport Basics</strong></a>. When troubleshooting DNS across a routed or filtered boundary, verify both reachability and the relevant transport behavior rather than assuming “port 53” means only UDP.</p>



<h2 class="wp-block-heading">Packet Capture Shows What the Resolver Exchange Actually Did</h2>



<p class="wp-block-paragraph">When command-line tools are not enough, capture the traffic. Wireshark display filters can isolate DNS directly:</p>



<pre class="wp-block-code"><code>dns
udp.port == 53 || tcp.port == 53</code></pre>



<p class="wp-block-paragraph">Then reproduce the failure and ask:</p>



<ul class="wp-block-list"><li>Did the client send a DNS query?</li><li>Which DNS server received it?</li><li>Was the question name spelled correctly?</li><li>What record type was requested?</li><li>Did a response return?</li><li>What response code was returned?</li><li>Was the reply truncated?</li><li>Did the client retry over TCP?</li><li>Did the answer contain the expected record and TTL?</li></ul>



<p class="wp-block-paragraph">A packet capture turns “DNS sometimes fails” into an observable transaction.</p>



<h2 class="wp-block-heading">Do Not Forget Routing to the DNS Server</h2>



<p class="wp-block-paragraph">An internal DNS server may live on another VLAN or remote network. A client can be configured with the correct DNS server IP address and still fail because routing, an ACL, a VPN policy, or a firewall blocks the path.</p>



<p class="wp-block-paragraph">Use the routing principles from <a href="https://bitcoinversus.tech/2026/10/10/osntc-024-static-routing-and-routing-tables-next-hops-default-routes-longest-prefix-match-and-verification/"><strong>OSNTC.024: Static Routing and Routing Tables</strong></a>. Test the resolver IP directly before assuming the DNS software itself is broken.</p>



<h2 class="wp-block-heading">A Repeatable DNS Troubleshooting Workflow</h2>



<ol class="wp-block-list"><li><strong>Define the symptom.</strong> One hostname, all hostnames, one user, one VLAN, one site, or everyone?</li><li><strong>Test basic IP connectivity.</strong> Verify the client can reach its gateway and a known IP destination.</li><li><strong>Inspect resolver settings.</strong> Confirm the DNS server addresses the client is actually using.</li><li><strong>Query the configured resolver.</strong> Use <code>nslookup</code> or <code>dig</code>.</li><li><strong>Query a second resolver when appropriate.</strong> Compare results without bypassing required internal DNS policy.</li><li><strong>Query the exact record type.</strong> A, AAAA, MX, CNAME, PTR, SRV, or another required type.</li><li><strong>Read the failure code.</strong> Record <code>NXDOMAIN</code>, <code>SERVFAIL</code>, timeout, or the returned data.</li><li><strong>Check local cache and overrides.</strong> Include hosts files, browser/application cache, and local resolver cache.</li><li><strong>Check routing and filtering.</strong> Confirm UDP/TCP 53 can reach the intended resolver.</li><li><strong>Capture packets if the path remains unclear.</strong> Observe the actual query and response.</li><li><strong>Retest after the change.</strong> Confirm both name resolution and the application itself work.</li></ol>



<h2 class="wp-block-heading">Hands-On Lab</h2>



<p class="wp-block-paragraph">Use a Windows or Linux workstation with normal internet access. Record your current DNS servers first. Then complete these tests without changing production network policy.</p>



<ol class="wp-block-list"><li>Query <code>example.com</code> using the default resolver.</li><li>Query the same name against a second resolver directly.</li><li>Query A, AAAA, MX, and NS records with <code>dig</code> or <code>nslookup</code>.</li><li>Query a deliberately nonexistent hostname and record the response code.</li><li>Inspect the local resolver cache.</li><li>Start Wireshark and capture a normal DNS lookup.</li><li>Identify the client IP, resolver IP, query name, query type, response code, answer, and TTL.</li><li>If you have a safe lab firewall, block DNS to the resolver and compare the timeout behavior with an <code>NXDOMAIN</code> response.</li></ol>



<h2 class="wp-block-heading">Common Beginner Mistakes</h2>



<ul class="wp-block-list"><li><strong>Assuming every internet failure is DNS:</strong> prove basic IP connectivity first.</li><li><strong>Testing only one resolver:</strong> compare the configured resolver with another appropriate resolver.</li><li><strong>Testing only A records:</strong> the application may need AAAA, MX, SRV, CNAME, or another record type.</li><li><strong>Clearing caches before observing the failure:</strong> you may erase useful evidence.</li><li><strong>Treating NXDOMAIN and timeout as the same thing:</strong> one is an explicit DNS answer; the other may indicate no usable response.</li><li><strong>Replacing corporate DNS with a public resolver:</strong> internal names and split DNS may require the organization’s resolver.</li><li><strong>Forgetting TCP 53:</strong> DNS is not exclusively UDP.</li><li><strong>Ignoring VPN and search-suffix behavior:</strong> client resolver policy can change when a tunnel connects.</li><li><strong>Stopping after DNS resolves:</strong> resolution success does not prove the application service itself is healthy.</li></ul>



<h2 class="wp-block-heading">Practice</h2>



<ol class="wp-block-list"><li>Use <code>ipconfig /all</code> or the appropriate Linux tools to identify your active resolver.</li><li>Run <code>nslookup example.com</code> and identify the answering DNS server.</li><li>Run <code>dig example.com</code> and identify the status, answer section, and TTL.</li><li>Query the same name against a second resolver.</li><li>Query an MX record and explain why it differs from an A record.</li><li>Generate an <code>NXDOMAIN</code> result with a nonexistent hostname.</li><li>Explain the difference between <code>SERVFAIL</code> and timeout.</li><li>Capture one DNS query in Wireshark and identify the source, destination, query type, response code, and answer.</li></ol>



<h2 class="wp-block-heading">Knowledge Check + Answers</h2>



<ol class="wp-block-list"><li><strong>What is the first major distinction in DNS troubleshooting?</strong> Whether basic IP connectivity works independently of name resolution.</li><li><strong>What tools can directly test DNS resolution?</strong> <code>nslookup</code> and <code>dig</code>.</li><li><strong>What does NXDOMAIN indicate?</strong> The responding resolver reports that the queried name does not exist.</li><li><strong>What does SERVFAIL indicate?</strong> The resolver could not successfully complete the query.</li><li><strong>What does a DNS timeout suggest?</strong> No usable response returned in time; investigate reachability, filtering, resolver state, and packet loss.</li><li><strong>Which port does traditional DNS use?</strong> Port 53 over UDP and TCP.</li><li><strong>Why might internal and public resolvers return different answers?</strong> Split DNS, policy, different cache state, or different authoritative visibility.</li><li><strong>Why can a changed DNS record appear stale?</strong> Caching resolvers may continue using the prior answer until its TTL expires.</li><li><strong>What Wireshark display filter isolates DNS?</strong> <code>dns</code>.</li></ol>



<h2 class="wp-block-heading">Elementary Review</h2>



<p class="wp-block-paragraph"><strong>DNS troubleshooting is a process of comparison.</strong> Prove IP connectivity, identify the resolver the client is actually using, query it directly, compare another resolver when appropriate, read the exact response code, verify the required record type, inspect caches and overrides, then use packet capture when the transaction remains unclear.</p>



<h2 class="wp-block-heading">Next Network Technician Lesson</h2>



<p class="wp-block-paragraph">The next Network Technician lesson will continue the canonical troubleshooting progression after DNS and will be selected against the live sequence and archives to avoid duplication.</p>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">The featured image is a unique 1200×630 anime-style DNS troubleshooting workspace created specifically for OSNTC.026 and is not reused in the body. The separate body image is a real <code>nslookup</code> terminal screenshot from Wikimedia Commons.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech content is provided for informational and educational purposes.</p>
