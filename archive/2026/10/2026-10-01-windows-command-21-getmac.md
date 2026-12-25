---
post_id: 19861
title: "Windows Command #21 – getmac (Windows OS)"
date: "2026-10-01T12:58:54"
modified: "2026-10-01T12:59:21"
permalink: "https://bitcoinversus.tech/2026/10/01/windows-command-21-getmac/"
categories: [44329, 5812, 2509703, 6]
featured_media: 19864
status: "publish"
---

<p class="wp-block-paragraph">The Windows <code>getmac</code> command displays the MAC addresses associated with network adapters on a computer. A MAC address is a hardware-level identifier used by network interfaces, and technicians often need it when troubleshooting switches, DHCP reservations, device inventory, or adapter identity.</p>
<h2 class="wp-block-heading">Basic Syntax</h2>
<pre class="wp-block-code"><code>getmac</code></pre>
<p class="wp-block-paragraph">Running the command without options lists the physical addresses detected for local network adapters.</p>
<h2 class="wp-block-heading">What the Output Means</h2>
<p class="wp-block-paragraph">The most important field for a beginner is <strong>Physical Address</strong>. That value is the MAC address for a network interface. A computer can show more than one MAC address because it may have Ethernet, Wi-Fi, virtual, Bluetooth, VPN, or other adapters.</p>
<h2 class="wp-block-heading">Verbose Output</h2>
<pre class="wp-block-code"><code>getmac /v</code></pre>
<p class="wp-block-paragraph">The <code>/v</code> option adds more detail so you can better match a MAC address to its adapter.</p>
<h2 class="wp-block-heading">Video: Windows getmac Command</h2>
<p class="wp-block-paragraph">This short Windows networking walkthrough demonstrates the <code>getmac</code> command and how it can be used to identify adapter MAC addresses.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/bW760ckr3mo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">Table Output</h2>
<pre class="wp-block-code"><code>getmac /fo table /v</code></pre>
<p class="wp-block-paragraph"><code>/fo table</code> asks Windows to display the results in table format, while <code>/v</code> keeps the extra adapter details visible.</p>
<h2 class="wp-block-heading">Simple Troubleshooting Example</h2>
<p class="wp-block-paragraph">Suppose a switch or DHCP server shows a device by MAC address and you need to confirm which Windows computer it belongs to. Running <code>getmac /v</code> gives you the local adapter addresses so you can compare them with the address seen on the network.</p>
<h2 class="wp-block-heading">Data Center Example</h2>
<p class="wp-block-paragraph">During rack-and-stack work, a technician may need to confirm which Ethernet interface is connected to a particular switch port. Matching the server&#8217;s MAC address with the switch&#8217;s learned address can help verify the connection.</p>
<h2 class="wp-block-heading">MAC Address vs. IP Address</h2>
<p class="wp-block-paragraph">An IP address and a MAC address are not the same thing. An IP address identifies a device logically on an IP network and can change. A MAC address identifies a network interface at the data-link layer, although software, virtualization, and privacy features can sometimes change or randomize the address that appears.</p>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Open Command Prompt.</li><li>Run <code>getmac</code>.</li><li>Count how many physical addresses appear.</li><li>Run <code>getmac /v</code>.</li><li>Identify which address belongs to your active Ethernet or Wi-Fi adapter.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph"><code>getmac</code> is a fast Windows command for identifying the MAC addresses associated with network adapters. For technicians, it is especially useful when matching a computer to switch, DHCP, inventory, or troubleshooting information.</p>