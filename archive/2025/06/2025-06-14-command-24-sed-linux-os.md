---
post_id: 12304
title: "Command #23: sed (Linux OS)"
published: "2025-06-14T08:10:00"
modified: "2026-12-11T11:08:59"
canonical_url: "https://bitcoinversus.tech/2025/06/14/command-24-sed-linux-os/"
status: publish
categories: [34922710,27318186]
featured_media: 12383
---


<p class="wp-block-paragraph">The <code>sed</code> command in Linux is a powerful stream editor used to filter, find, and modify text within files or input streams. </p>



<p class="wp-block-paragraph">Short for “stream editor,” <code>sed</code> operates line-by-line and can perform operations like search-and-replace, deletion, insertion, or even complex pattern matching using regular expressions. It is commonly used for parsing and transforming text in automation scripts or when editing files without opening a text editor.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/TFq5YxN7pE0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">In the screenshot, the user first creates a file called <code>newfile.txt</code> containing the sentence “This is an error” using the <code>echo</code> command. They confirm the file’s contents with <code>cat newfile.txt</code>. </p>



<p class="wp-block-paragraph">Next, the command <code>sed 's/error/OK/' newfile.txt</code> is used to <strong>display</strong> the modified version of the file where “error” is replaced with “OK” — but it does not actually change the file. To apply the change permanently, the user runs <code>sed -i 's/error/OK/' newfile.txt</code>, where <code>-i</code> stands for &#8220;in-place,&#8221; meaning the file is directly updated. </p>



<p class="wp-block-paragraph">Running <code>cat newfile.txt</code> afterward confirms the change has been saved. This sequence demonstrates both the power of <code>sed</code> as a tool for temporary text transformation and how to make those changes persistent in Linux.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="608" height="208" data-attachment-id="12379" data-permalink="https://bitcoinversus.tech/2025/06/14/command-24-sed-linux-os/screenshot-from-2025-04-09-14-38-25/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?fit=608%2C208&amp;ssl=1" data-orig-size="608,208" data-comments-opened="1" data-image-title="Screenshot from 2025-04-09 14-38-25" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?fit=608%2C208&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?resize=608%2C208&#038;ssl=1" alt="" class="wp-image-12379" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?w=608&amp;ssl=1 608w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?resize=125%2C43&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/04/screenshot-from-2025-04-09-14-38-25.png?resize=300%2C103&amp;ssl=1 300w" sizes="auto, (max-width: 608px) 100vw, 608px" /></figure>



<figure class="wp-block-embed is-type-rich is-provider-bluesky-social wp-block-embed-bluesky-social"><div class="wp-block-embed__wrapper">
<div class="embed-blueskysocial"><blockquote class="bluesky-embed" data-bluesky-uri="at://did:plc:szva3fmvs2n3ifkx7j57dgua/app.bsky.feed.post/3lfxg2mzcs22l" data-bluesky-cid="bafyreigqcysj3b432szbb3e3mrype4hmd3ddkt4us4gf5lcvhgsnyo6fu4"><p lang="en">Ad: Unlock 5% Off Bitcoin Mining Products 📟@ tinychiphub.com/BILLBURTONUse the Code BILLBURTON to unlock 5% Off Bitcoin Mining Productstinychiphub.com/BILLBURTONOne-time use per customer. Happy mining!</p>&mdash; <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua?ref_src=embed">BitcoinVersus.tech (@bitcoinversus.bsky.social)</a> <a href="https://bsky.app/profile/did:plc:szva3fmvs2n3ifkx7j57dgua/post/3lfxg2mzcs22l?ref_src=embed">2025-01-17T18:23:17.472Z</a></blockquote><script async src="https://embed.bsky.app/static/embed.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
