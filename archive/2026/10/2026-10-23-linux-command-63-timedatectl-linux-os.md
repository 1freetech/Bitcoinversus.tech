---
title: "Linux Command #63 – timedatectl (Linux OS)"
date: 2026-10-23
published: "2026-10-23T20:16:51"
modified: "2026-11-06T16:43:47"
wordpress_post_id: 26212
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/23/linux-command-63-timedatectl-linux-os/"
featured_media_id: 26213
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Linux Command #63 introduces <code>timedatectl</code>, the systemd utility for inspecting and configuring the system clock, time zone and network time synchronization. Accurate time matters for server logs, TLS certificates, authentication, distributed systems and incident investigations.</p>
<h2 class="wp-block-heading">Check the System Clock</h2>
<pre class="wp-block-code"><code>timedatectl status</code></pre>
<p class="wp-block-paragraph">The output typically reports local time, universal time (UTC), RTC time, configured time zone, synchronization status and whether the NTP service is active. On a system without systemd-timedated, this command may not be available.</p>
<h2 class="wp-block-heading">List and Set Time Zones</h2>
<pre class="wp-block-code"><code>timedatectl list-timezones
timedatectl set-timezone America/Los_Angeles</code></pre>
<p class="wp-block-paragraph">Use the first command to identify the correct IANA time-zone name. The second changes the system time zone and generally requires administrator privileges. Changing the time zone changes how local time is displayed; it does not change the underlying UTC instant.</p>
<h2 class="wp-block-heading">Enable Network Time Synchronization</h2>
<pre class="wp-block-code"><code>sudo timedatectl set-ntp true
timedatectl timesync-status</code></pre>
<p class="wp-block-paragraph">The first command enables available network time synchronization through the configured time service. The second shows systemd-timesyncd details when supported. Some distributions use chrony or another NTP client, so <code>timesync-status</code> may not work even when synchronization is healthy.</p>
<h2 class="wp-block-heading">Set the Clock Manually</h2>
<pre class="wp-block-code"><code>sudo timedatectl set-time "2026-10-23 12:00:00"</code></pre>
<p class="wp-block-paragraph">Manual clock setting is useful only in controlled troubleshooting. Disable active automatic synchronization first when necessary, and use the correct local time. Incorrect clock changes can disrupt scheduled jobs, log correlation and security checks.</p>
<h2 class="wp-block-heading">Practical Troubleshooting</h2>
<p class="wp-block-paragraph">If a server&#8217;s timestamps are incorrect, check <code>timedatectl status</code>, verify the configured time zone, confirm the network time service is running, and inspect its logs. Compare <a href="https://bitcoinversus.tech/2026/10/22/linux-command-62-loginctl-linux-os/">Linux Command #62 — loginctl</a>, <a href="https://bitcoinversus.tech/2026/10/22/linux-command-61-hostnamectl-linux-os/">#61 — hostnamectl</a>, and the <a href="https://bitcoinversus.tech/2026/09/26/linux-command-28-troubleshoot-system-logs-with-journalctl/">journalctl logging guide</a>. For the underlying networking concept, read <a href="https://bitcoinversus.tech/2026/10/22/networking-what-is-ntp-network-time-protocol-clock-synchronization/">What Is NTP?</a>.</p>
<h2 class="wp-block-heading">Knowledge Check</h2>
<p class="wp-block-paragraph">Which command displays your system&#8217;s configured time zone and clock synchronization status? Answer: <code>timedatectl status</code>.</p>
<p class="wp-block-paragraph">Official reference: <a href="https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html">systemd timedatectl manual</a>.</p>
<p class="wp-block-paragraph"><em>BitcoinVersus.Tech Editor&#8217;s Note: We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided.</em></p>
<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition.</em></p>


<p class="wp-block-paragraph">To donate 5,000 sats, open this page on another screen and scan the QR code below with your mobile Bitcoin wallet. If your wallet supports scanning a saved image, save the QR image and scan it from your phone.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="Bitcoin donation QR code for BitcoinVersus.Tech" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
