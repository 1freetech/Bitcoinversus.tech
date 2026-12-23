---
post_id: 11551
title: "Troubleshoot Slow Linux Performance With File Cleanup"
published: "2025-05-17T08:00:00"
modified: "2026-11-03T16:13:21"
canonical_url: "https://bitcoinversus.tech/2025/05/17/troubleshoot-slow-linux-performance-with-file-cleanup/"
status: publish
categories: [34922710,2509703]
featured_media: 11562
---


<p class="wp-block-paragraph" style="text-transform:none">When a <a href="https://bitcoinversus.tech/2025/03/22/command-11-uname-linux-os/">Linux machine</a> starts feeling slower than normal, it&#8217;s often a sign that system resources are strained. </p>



<p class="wp-block-paragraph" style="text-transform:none">In this case, the user decided to troubleshoot by checking memory usage and cleaning up unused files. </p>



<p class="wp-block-paragraph" style="text-transform:none">After running the <code>free</code> command to get a snapshot of RAM and swap usage, they used <code>find</code> to delete all empty <code>.txt</code> and <code>.zip</code> files. </p>



<p class="wp-block-paragraph" style="text-transform:none">A follow-up memory check showed a noticeable increase in available RAM and swap, confirming that even small actions like removing empty files can help improve system performance.</p>



<p class="wp-block-paragraph" style="text-transform:none">In the screenshot provided, the user begins by running the <code>free</code> command, which displays system memory usage in kilobytes, including physical memory (Mem) and swap space (Swap). </p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="895" height="241" data-attachment-id="11556" data-permalink="https://bitcoinversus.tech/2025/05/17/troubleshoot-slow-linux-performance-with-file-cleanup/screenshot-from-2025-03-27-19-14-54/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?fit=895%2C241&amp;ssl=1" data-orig-size="895,241" data-comments-opened="1" data-image-title="" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?fit=895%2C241&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?resize=895%2C241&#038;ssl=1" alt="" class="wp-image-11556" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?w=895&amp;ssl=1 895w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?resize=125%2C34&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?resize=300%2C81&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-19-14-54.png?resize=768%2C207&amp;ssl=1 768w" sizes="auto, (max-width: 895px) 100vw, 895px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none">At this initial point, the system showed 117,544 KB of free memory and 102,548 KB of free swap space. This provides a baseline snapshot of memory conditions prior to any cleanup actions.</p>



<p class="wp-block-paragraph" style="text-transform:none">Next, the user executes a command pipeline using <code>find</code> to search for and delete all <strong>empty <code>.txt</code> and <code>.zip</code> files</strong> recursively from the current directory downward. The exact syntax used was:</p>



<p class="has-medium-font-size wp-block-paragraph" style="text-transform:none"><em>find . ( -name &#8220;.txt&#8221; -o -name &#8220;.zip&#8221; ) -type f -empty -delete</em></p>



<p class="wp-block-paragraph" style="text-transform:none">This is best described as a <strong>command line pipeline</strong> or <strong>command string</strong>, as it is a single compound command executed in one go without internal piping (<code>|</code>). </p>



<p class="wp-block-paragraph" style="text-transform:none">The <code>find</code> utility, combined with logical OR conditions inside parentheses, instructs the system to identify all files ending in <code>.txt</code> or <code>.zip</code> that are both regular files (<code>-type f</code>) and empty (<code>-empty</code>), then delete them using the <code>-delete</code> flag.</p>



<p class="wp-block-paragraph" style="text-transform:none">Following the deletion command, the user reruns the <code>free</code> command to assess changes in memory. </p>



<p class="wp-block-paragraph" style="text-transform:none">After running the <code>find</code> command to delete all empty <code>.txt</code> and <code>.zip</code> files, the system showed a noticeable increase in free memory. </p>



<p class="wp-block-paragraph" style="text-transform:none">Free RAM rose from 117,544 KB to 385,368 KB, a gain of approximately <strong>7.82%</strong>. Swap space increased from 102,548 KB to 1,719,100 KB, which amounts to a <strong>47.25%</strong> improvement. </p>



<p class="wp-block-paragraph" style="text-transform:none">The cleanup not only removed unused files but also helped the system reclaim memory and swap resources.</p>



<p class="has-small-font-size wp-block-paragraph" style="text-transform:none"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="has-small-font-size wp-block-paragraph" style="text-transform:none"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="has-small-font-size wp-block-paragraph" style="text-transform:none">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>



<p class="wp-block-paragraph"></p>

