---
post_id: 12306
title: "Command #22 mkfifo (Linux OS)"
published: "2025-06-13T08:00:00"
modified: "2025-04-09T08:32:44"
canonical_url: "https://bitcoinversus.tech/2025/06/13/command-23-mkfifo-linux-os/"
status: publish
categories: [34922710,2509703,27318186]
featured_media: 12313
---


<p class="wp-block-paragraph">The <code>mkfifo</code> command in Linux is used to create <strong>named pipes</strong>, also known as <strong>FIFOs</strong> (First In, First Out). Unlike regular files, a FIFO behaves like a pipe that allows data to flow between processes. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ykER3Ow9V0U?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">You can think of it as a communication tunnel where one process writes data and another reads it. </p>



<p class="wp-block-paragraph">For example, running <code>mkfifo fi_fo</code> creates a named pipe called <code>fi_fo</code>. If one terminal sends data into it with <code>echo "Bitcoinversus.tech" &gt; fi_fo</code>, another terminal can read that data using <code>cat fi_fo</code>. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="354" data-attachment-id="12309" data-permalink="https://bitcoinversus.tech/2025/06/13/command-23-mkfifo-linux-os/screenshot-from-2025-04-08-22-25-01/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?fit=1214%2C420&amp;ssl=1" data-orig-size="1214,420" data-comments-opened="1" data-image-title="Screenshot from 2025-04-08 22-25-01" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?fit=1024%2C354&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=1024%2C354&#038;ssl=1" alt="" class="wp-image-12309" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?w=1214&amp;ssl=1 1214w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=125%2C43&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=300%2C104&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=768%2C266&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=1024%2C354&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-08-22-25-01.png?resize=1200%2C415&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">The read operation will wait until something is written, and the write will pause until a reader is present, allowing synchronized data transfer. This is useful for scripting, logging, and building custom workflows between processes. </p>



<p class="wp-block-paragraph">For Linux+ candidates, understanding how <code>mkfifo</code> works provides insight into how Linux handles low-level process communication cleanly and efficiently.</p>



<figure class="wp-block-embed is-type-rich is-provider-bluesky-social wp-block-embed-bluesky-social"><div class="wp-block-embed__wrapper">
<div class="embed-blueskysocial"><blockquote class="bluesky-embed" data-bluesky-uri="at://did:plc:szva3fmvs2n3ifkx7j57dgua/app.bsky.feed.post/3lfxg2mzcs22l" data-bluesky-cid="bafyreigqcysj3b432szbb3e3mrype4hmd3ddkt4us4gf5lcvhgsnyo6fu4"><p lang="en">Ad: Unlock 5% Off Bitcoin Mining Products 📟@ tinychiphub.com/BILLBURTONUse the Code BILLBURTON to unlock 5% Off Bitcoin Mining Productstinychiphub.com/BILLBURTONOne-time use per customer. Happy mining!</p>&mdash; <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua?ref_src=embed">BitcoinVersus.tech (@bitcoinversus.bsky.social)</a> <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua/post/3lfxg2mzcs22l?ref_src=embed">2025-01-17T18:23:17.472Z</a></blockquote><script async src="https://embed.bsky.app/static/embed.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
