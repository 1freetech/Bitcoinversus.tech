---
post_id: 12385
title: "File System Directory #10: /usr (Linux OS)"
published: "2025-06-15T08:00:00"
modified: "2026-11-03T16:11:30"
canonical_url: "https://bitcoinversus.tech/2025/06/15/file-system-directory-10-usr-linux-os/"
status: publish
categories: [34922710,2509703]
featured_media: 12400
---


<p class="wp-block-paragraph">The <code>/usr</code> directory in Linux holds the majority of user-level applications, libraries, documentation, and system utilities that are not required during the initial stages of booting. </p>



<p class="wp-block-paragraph">While its name might suggest it&#8217;s for user files, it&#8217;s actually more like a shared, read-only part of the system for application files and binaries. </p>



<p class="wp-block-paragraph">Subdirectories like <code>/usr/bin</code>, <code>/usr/sbin</code>, and <code>/usr/lib</code> store essential programs and libraries used once the system is fully up and running. </p>



<p class="wp-block-paragraph">For instance, <code><a href="https://bitcoinversus.tech/2025/03/20/command-10-nano-linux-os/">nano</a></code>, <code><a href="https://bitcoinversus.tech/2025/03/06/how-to-use-python-linux-os-edition/">python3</a></code>, and many user-accessible commands are located in <code>/usr/bin</code>. </p>



<p class="wp-block-paragraph">The <code>/usr/share</code> directory contains icons, documentation, and other shared files, while <code>/usr/local</code> is reserved for locally compiled software to avoid conflicts with package-managed system files. </p>



<p class="wp-block-paragraph">The screenshot below shows a terminal session where the user lists the contents of the <code>/usr/bin/</code> directory using the <code>ls</code> command, revealing a large number of installed executable programs. </p>



<p class="wp-block-paragraph">The error in the first command occurs because <code>/usr/bin/</code> is a directory, and trying to execute it directly without <code>ls</code> or another command causes Bash to return an error.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="594" height="534" data-attachment-id="12397" data-permalink="https://bitcoinversus.tech/2025/06/15/file-system-directory-10-usr-linux-os/image-196/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?fit=594%2C534&amp;ssl=1" data-orig-size="594,534" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?fit=594%2C534&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?resize=594%2C534&#038;ssl=1" alt="" class="wp-image-12397" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?w=594&amp;ssl=1 594w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?resize=125%2C112&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/image-2.png?resize=300%2C270&amp;ssl=1 300w" sizes="auto, (max-width: 594px) 100vw, 594px" /></figure>



<p class="wp-block-paragraph">On the Linux+ exam, understanding <code>/usr</code> is important because it helps clarify how Linux separates system-critical startup tools (found in <code>/bin</code>, <code>/sbin</code>) from everyday programs that live in <code>/usr</code>.</p>



<figure class="wp-block-embed is-type-rich is-provider-bluesky-social wp-block-embed-bluesky-social"><div class="wp-block-embed__wrapper">
<div class="embed-blueskysocial"><blockquote class="bluesky-embed" data-bluesky-uri="at://did:plc:szva3fmvs2n3ifkx7j57dgua/app.bsky.feed.post/3lfxg2mzcs22l" data-bluesky-cid="bafyreigqcysj3b432szbb3e3mrype4hmd3ddkt4us4gf5lcvhgsnyo6fu4"><p lang="en">Ad: Unlock 5% Off Bitcoin Mining Products 📟@ tinychiphub.com/BILLBURTONUse the Code BILLBURTON to unlock 5% Off Bitcoin Mining Productstinychiphub.com/BILLBURTONOne-time use per customer. Happy mining!</p>&mdash; <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua?ref_src=embed">BitcoinVersus.tech (@bitcoinversus.bsky.social)</a> <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua/post/3lfxg2mzcs22l?ref_src=embed">2025-01-17T18:23:17.472Z</a></blockquote><script async src="https://embed.bsky.app/static/embed.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
