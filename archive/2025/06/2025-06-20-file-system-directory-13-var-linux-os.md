---
post_id: 12927
title: "File System Directory #13: /var (Linux OS)"
published: "2025-06-20T08:06:00"
modified: "2026-12-11T11:09:08"
canonical_url: "https://bitcoinversus.tech/2025/06/20/file-system-directory-13-var-linux-os/"
status: publish
categories: [34922710,2509703]
featured_media: 12932
---


<p class="wp-block-paragraph">The <code>/var</code> directory in Linux is where variable, constantly changing files are stored. It contains logs, mail spools, databases, temporary caches, and other files that grow or update as the system runs. Subdirectories like <code>/var/log</code> hold system logs, <code>/var/spool</code> manages queued jobs like print tasks or mail, and <code>/var/tmp</code> temporarily holds files that should survive reboots but aren’t permanent. Unlike static directories like <code>/usr</code> or <code>/etc</code>, which remain relatively fixed, <code>/var</code> is designed for files that change frequently. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="810" height="402" data-attachment-id="12930" data-permalink="https://bitcoinversus.tech/2025/06/20/file-system-directory-13-var-linux-os/screenshot-from-2025-04-26-14-07-53/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?fit=810%2C402&amp;ssl=1" data-orig-size="810,402" data-comments-opened="1" data-image-title="Screenshot from 2025-04-26 14-07-53" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?fit=810%2C402&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?resize=810%2C402&#038;ssl=1" alt="" class="wp-image-12930" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?w=810&amp;ssl=1 810w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?resize=125%2C62&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?resize=300%2C149&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-26-14-07-53.png?resize=768%2C381&amp;ssl=1 768w" sizes="auto, (max-width: 810px) 100vw, 810px" /></figure>



<p class="wp-block-paragraph"><br><br>In the screenshot, the user types <code>/var</code>, and the terminal responds by informing them that <code>/var</code> is a directory. The user then uses <code>ls /var</code> to list the contents of the <code>/var</code> directory, which includes important subdirectories like <code>log</code>, <code>mail</code>, <code>spool</code>, and <code>tmp</code>. Afterward, the user runs <code>ls /var/log</code> to view the detailed contents of the <code>log</code> folder, displaying system log files such as <code>kern.log</code>, <code>dmesg</code>, and several compressed <code>.gz</code> archives, which are critical for monitoring system health and troubleshooting.</p>



<figure class="wp-block-embed is-type-rich is-provider-bluesky-social wp-block-embed-bluesky-social"><div class="wp-block-embed__wrapper">
<div class="embed-blueskysocial"><blockquote class="bluesky-embed" data-bluesky-uri="at://did:plc:szva3fmvs2n3ifkx7j57dgua/app.bsky.feed.post/3lfxg2mzcs22l" data-bluesky-cid="bafyreigqcysj3b432szbb3e3mrype4hmd3ddkt4us4gf5lcvhgsnyo6fu4"><p lang="en">Ad: Unlock 5% Off Bitcoin Mining Products 📟@ tinychiphub.com/BILLBURTONUse the Code BILLBURTON to unlock 5% Off Bitcoin Mining Productstinychiphub.com/BILLBURTONOne-time use per customer. Happy mining!</p>&mdash; <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua?ref_src=embed">BitcoinVersus.tech (@bitcoinversus.bsky.social)</a> <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua/post/3lfxg2mzcs22l?ref_src=embed">2025-01-17T18:23:17.472Z</a></blockquote><script async src="https://embed.bsky.app/static/embed.js" charset="utf-8"></script></div>
</div></figure>
