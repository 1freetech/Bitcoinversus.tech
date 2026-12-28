---
title: "Windows Command #50 – sc showsid (Windows OS)"
date: 2026-10-18
published: "2026-10-18T22:44:11"
modified: "2026-11-21T10:43:26"
wordpress_post_id: 26049
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/18/windows-command-50-sc-showsid-windows-os/"
featured_media_id: 34366
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Windows Command #50 explains <code>sc.exe showsid</code>, a read-only command that calculates and displays the Windows service security identifier (SID) associated with a service name. Service SIDs help administrators assign permissions to individual services rather than to every process using a shared account.</p>

<h2 class="wp-block-heading">What Is a Service SID?</h2>

<p class="wp-block-paragraph">A security identifier uniquely identifies a security principal in Windows. A service SID begins with <code>S-1-5-80</code> and is derived deterministically from the service name. Windows can include a service SID in its process access token when configured for service isolation. The command <code>showsid</code> displays the derived identifier; it does not enable service isolation or change access permissions.</p>

<h2 class="wp-block-heading">Run the Command</h2>

<pre class="wp-block-code"><code>sc.exe showsid wuauserv</code></pre>

<p class="wp-block-paragraph">This example requests the SID for the Windows Update service. Use the service&#8217;s short name, not necessarily its friendly display name. The output includes the name and a long numeric SID string.</p>

<h2 class="wp-block-heading">Compare SID Type</h2>

<pre class="wp-block-code"><code>sc.exe qsidtype wuauserv</code></pre>

<p class="wp-block-paragraph">The companion <code>qsidtype</code> command reports whether the service&#8217;s SID type is NONE, UNRESTRICTED, or RESTRICTED. A service name can have a derived SID even when the corresponding service is not installed or is not configured to use that SID in its token. This is why <code>showsid</code> and <code>qsidtype</code> answer different questions.</p>

<h2 class="wp-block-heading">Find a Service&#8217;s Short Name</h2>

<pre class="wp-block-code"><code>sc.exe getkeyname "Windows Update"</code></pre>

<p class="wp-block-paragraph">The Service Control Manager can translate a friendly display name into the service name used by <code>showsid</code>. You can also inspect services through the Windows Services console.</p>

<h2 class="wp-block-heading">When This Command Helps</h2>

<p class="wp-block-paragraph">Administrators use service SIDs when reviewing service-specific file or registry access control lists (ACLs), diagnosing permission failures, or planning service isolation. Avoid changing ACLs or service SID types on production machines without a tested change plan.</p>

<h2 class="wp-block-heading">Knowledge Check</h2>

<p class="wp-block-paragraph">1. What does <code>showsid</code> display? 2. Does it change service configuration? 3. What is the difference between <code>showsid</code> and <code>qsidtype</code>? 4. Must the named service exist for Windows to derive its SID?</p>

<h2 class="wp-block-heading">Answers</h2>

<p class="wp-block-paragraph">1. A service name&#8217;s derived SID. 2. No. 3. One displays the SID string; the other reports its configured SID type. 4. No.</p>

<h2 class="wp-block-heading">Further Reading</h2>

<p class="wp-block-paragraph"><a href='https://learn.microsoft.com/en-us/windows/win32/services/configuring-a-service-using-sc'>Microsoft — Configuring a Service Using SC</a>; <a href='https://techcommunity.microsoft.com/blog/askperf/ws2008-windows-service-hardening/372702'>Microsoft — Windows Service Hardening</a>; <a href='https://bitcoinversus.tech/2026/10/14/windows-command-49-sc-sidtype-windows-os/'>Windows Command #49 — sc sidtype</a>; <a href='https://bitcoinversus.tech/2026/10/13/windows-command-48-sc-qsidtype-windows-os/'>Windows Command #48 — sc qsidtype</a>.</p>

<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>

<figure class="wp-block-image"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>

<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition.</em></p>