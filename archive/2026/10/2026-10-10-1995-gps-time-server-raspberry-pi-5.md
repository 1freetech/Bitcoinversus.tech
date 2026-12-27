---
title: "This 1995 GPS Time Server Now Runs on a Raspberry Pi 5"
date: 2026-10-10
published: "2026-10-10T11:38:15"
modified: "2026-10-10T11:39:49"
wordpress_post_id: 23263
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/1995-gps-time-server-raspberry-pi-5/"
featured_media_id: 23262
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A beige GPS time server built in 1995 is back on the network in 2026, but the electronics doing the real work inside it are now a Raspberry Pi 5 and a modern GNSS timing board.</p>



<p class="wp-block-paragraph">Maker and engineer Jeff Geerling <a href="https://www.jeffgeerling.com/blog/2026/truetime-xl-gps-time-server-restomod/" target="_blank" rel="noopener noreferrer">rebuilt a TrueTime XL-AK</a> as a Stratum 1 Network Time Protocol server while preserving much of the machine’s original personality: its rackmount case, 16×2 LCD, status light and front-panel hardware. The result is part restoration, part modern infrastructure project, and a useful reminder that accurate time is something computers quietly depend on all day.</p>



<figure class="wp-block-image"><a href="https://www.jeffgeerling.com/blog/2026/truetime-xl-gps-time-server-restomod/" target="_blank" rel="noopener noreferrer"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/www.jeffgeerling.com/blog/2026/truetime-xl-gps-time-server-restomod/truetime-pi-densitron-lcd-working-time.jpeg?ssl=1" alt="The front LCD of Jeff Geerling's restored TrueTime XL-AK GPS time server displaying time, satellite count and GPS fix status." /></a><figcaption class="wp-element-caption"><em>The restored TrueTime front panel displays time, satellite count and GPS fix status. Photo: Jeff Geerling.</em></figcaption></figure>



<h2 class="wp-block-heading">The old box got a new clock brain</h2>



<p class="wp-block-paragraph">Inside the chassis, Geerling installed a Raspberry Pi 5 and Jimmy Paputto L1 GNSS HAT. The receiver gets satellite timing information and produces a pulse-per-second signal, while <a href="https://bitcoinversus.tech/2026/10/08/networking-what-is-ntp-network-time-protocol-clock-synchronization/">NTP</a> software distributes that time to other machines on the network.</p>



<p class="wp-block-paragraph">That distinction matters. <a href="https://bitcoinversus.tech/2026/10/08/what-is-gps/">GPS and other GNSS systems</a> are not just navigation tools; their satellites also carry highly accurate time. A Stratum 1 NTP server sits one step away from a reference clock, so the Pi can turn that satellite-derived timing into something ordinary computers, servers and vintage machines can use over a network.</p>



<p class="wp-block-paragraph">Geerling used Chrony to combine the GNSS data with the precise PPS edge. He also tuned the Pi for steadier timing by running the fan at a consistent speed, keeping the processor frequency fixed, insulating the area around the oscillator and dedicating a CPU core to PPS interrupt handling. Those are unusually obsessive tweaks for a <a href="https://bitcoinversus.tech/2026/10/08/what-is-raspberry-pi-tiny-computer-linux-coding-electronics/">Raspberry Pi</a>, but clock stability is exactly the point of the project.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/CivRNW0b1H8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Geerling shows the hardware rebuild, wiring and timing work inside the 1995 server.</em></figcaption></figure>



<h2 class="wp-block-heading">Why a time server suddenly became a big story</h2>



<p class="wp-block-paragraph">The restoration landed just weeks after a separate real-world failure made network time impossible to dismiss as background plumbing. On July 8, Australia’s Telstra suffered a major mobile outage after incorrect date information propagated through parts of its network following maintenance on a timing system. An <a href="https://www.telstra.com.au/exchange/what-we-ve-learned-from-the-external-investigation-of-our-july-o" target="_blank" rel="noopener noreferrer">external investigation released by Telstra</a> later found that network timing had not been treated as a sufficiently critical capability, with gaps in ownership, expertise, documentation and change discipline.</p>



<p class="wp-block-paragraph">The Telstra equipment was not Geerling’s TrueTime XL-AK, and the two projects should not be conflated. The connection is the lesson: if a network trusts the wrong date, failures can spread far beyond a clock display. <a href="https://www.abc.net.au/news/2026-09-02/telstra-outage-review-findings-known-network-issues-not-priority/107106588" target="_blank" rel="noopener noreferrer">ABC’s report on the review</a> said the July incident began after a faulty power supply was replaced and a GPS card reset its date to 2006.</p>



<figure class="wp-block-embed is-provider-linkedin"><figcaption class="wp-element-caption"><em>Geerling shared the completed restomod and its Telstra-era timing lesson with his engineering audience.</em></figcaption></figure>



<h2 class="wp-block-heading">The best part is how much old technology still works</h2>



<p class="wp-block-paragraph">Geerling did not simply hide a new computer inside an old shell. He mapped the Pi’s GPIO to the original Densitron display, reused the bicolor status LED and used wire wrapping where normal jumper connectors would not fit. He also made the conversion reversible: the original TrueTime electronics can be restored by reconnecting two internal connectors.</p>



<p class="wp-block-paragraph">Then he went further backward. The server can provide the pre-NTP RFC 867 and RFC 868 Time and Daytime services, and it can serve AppleTalk time through Netatalk’s Timelord so old Macintosh computers can synchronize too. A machine that began life when Windows 95 was new can now bridge satellite timing, Linux, modern Ethernet and classic Macs.</p>



<h2 class="wp-block-heading">It has already gone back to work</h2>



<p class="wp-block-paragraph">This was not only a bench demo. In a <a href="https://www.jeffgeerling.com/blog/2026/vcf-midwest-21-ntp-time/" target="_blank" rel="noopener noreferrer">follow-up from Vintage Computer Festival Midwest</a>, Geerling said the TrueTime Pi served as the GNSS reference and Stratum 1 NTP server for his timekeeping exhibit, with additional vintage protocols available on the show network.</p>



<p class="wp-block-paragraph">That is what makes the project more interesting than a simple retro-computing makeover. The chassis is nostalgic, but the service it provides is current. Modern networks still need trustworthy time, and this 31-year-old box now has a second career delivering it with hardware that costs a fraction of what specialized timing systems once did.</p>
