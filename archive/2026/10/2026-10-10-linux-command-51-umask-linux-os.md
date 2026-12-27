---
title: "Linux Command #51 – umask (Linux OS)"
date: 2026-10-10
published: "2026-10-10T20:45:59"
modified: "2026-10-10T20:48:12"
wordpress_post_id: 23425
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/linux-command-51-umask-linux-os/"
featured_media_id: 23436
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>The <code>umask</code> command controls which permission bits are removed when new files and directories are created.</strong> It follows directly from <a href="https://bitcoinversus.tech/2026/10/10/linux-command-50-chmod-linux-os/">Linux Command #50 – chmod</a>: <code>chmod</code> changes permissions that already exist, while <code>umask</code> influences the defaults applied at creation time.</p>



<h2 class="wp-block-heading">What umask does</h2>



<p class="wp-block-paragraph">Run <code>umask</code> with no arguments to print the current mask. Run <code>umask -S</code> to display the effective allowed permissions symbolically. A value such as <code>0022</code> means that group write and other write permissions are masked off when a program creates a file or directory.</p>



<p class="wp-block-paragraph">The underlying rule is not ordinary subtraction. Linux clears permission bits selected by the mask. In bitwise form, the resulting mode is the program&#8217;s requested mode combined with the inverse of the mask. The Linux <a href="https://man7.org/linux/man-pages/man2/umask.2.html">umask manual page</a> describes this as permissions being turned off from the mode requested by file-creation system calls.</p>



<figure class="wp-block-image size-large"><a href="https://learn.redhat.com/t5/Red-Hat-Academy/RH199-ch04s05-lab-clarification-on-how-to-change-666-to-770/td-p/47347"><img decoding="async" src="https://learn.redhat.com/t5/image/serverpage/image-id/10350i4E5A9CD20DB09848?v=v2" alt="Red Hat Learning Community terminal example showing umask and resulting Linux file and directory permissions." /></a><figcaption class="wp-element-caption"><em>A Red Hat Learning Community example demonstrates how a restrictive umask changes the permissions of newly created files and directories.</em></figcaption></figure>



<h2 class="wp-block-heading">Why files and directories start differently</h2>



<p class="wp-block-paragraph">Programs commonly request a starting mode of <code>666</code> for ordinary files and <code>777</code> for directories. The difference matters because normal new files are not automatically executable. A <code>umask</code> can remove permissions, but it does not add execute permission that the creating program never requested.</p>



<p class="wp-block-paragraph">With <code>umask 022</code>, a typical file requested as <code>666</code> becomes <code>644</code>, while a directory requested as <code>777</code> becomes <code>755</code>. With <code>umask 027</code>, those typical results become <code>640</code> for files and <code>750</code> for directories.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/o_2aXxEqtao?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>This Linux permissions walkthrough covers chmod, ownership, default permissions, umask, ACLs, and permission troubleshooting.</em></figcaption></figure>



<h2 class="wp-block-heading">Check the current mask before changing it</h2>



<p class="wp-block-paragraph">Start with <code>umask</code>. If the shell prints <code>0022</code>, record that value before experimenting. Then create a disposable test directory and file with <code>mkdir umask-lab</code> and <code>touch umask-lab/test.txt</code>. Inspect them with <code>ls -ld umask-lab umask-lab/test.txt</code>.</p>



<p class="wp-block-paragraph">For a temporary test in the current shell, run <code>umask 027</code>, create a new file and directory, and inspect their permissions. When finished, restore the original mask you recorded. A shell-level <code>umask</code> change normally affects that shell and programs launched from it; it does not retroactively change existing files.</p>



<h2 class="wp-block-heading">Symbolic notation</h2>



<p class="wp-block-paragraph"><code>umask -S</code> shows the allowed permissions in symbolic form. For example, a mask equivalent to <code>022</code> commonly displays <code>u=rwx,g=rx,o=rx</code>. This is often easier to read than octal notation when you are learning the relationship between users, groups, and others.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Linux file permissions cheat sheet  (SUID, SGID, and Stick Bit permissions): <a href="https://t.co/TThQCS2FuK">pic.twitter.com/TThQCS2FuK</a></p>&mdash; sysxplore (@sysxplore) <a href="https://x.com/sysxplore/status/1700958206552580223?ref_src=twsrc%5Etfw">September 10, 2023</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A Linux file-permissions reference covering owner, group, others, and special permission bits.</em></figcaption></figure>



<h2 class="wp-block-heading">umask does not replace chmod</h2>



<p class="wp-block-paragraph"><code>umask</code> affects permissions when new objects are created. <code>chmod</code> changes the permissions on an existing file or directory. If <code>touch report.txt</code> creates a file as <code>644</code> because of your current mask, changing the mask later will not alter <code>report.txt</code>. You would use <code>chmod</code> for that existing file.</p>



<p class="wp-block-paragraph">This also connects to ownership. <a href="https://bitcoinversus.tech/2026/10/09/linux-command-49-chown-linux-os/">Linux Command #49 – chown</a> changes the owner, while <a href="https://bitcoinversus.tech/2026/10/08/linux-command-48-chgrp-linux-os/">Linux Command #48 – chgrp</a> changes group ownership. Together, <code>chown</code>, <code>chgrp</code>, <code>chmod</code>, and <code>umask</code> form a core Linux permissions toolkit.</p>



<h2 class="wp-block-heading">Default ACLs can change the result</h2>



<p class="wp-block-paragraph">If the parent directory has a default access-control list, the resulting permissions may not match the simple umask examples above. The Linux manual notes that a default ACL can take precedence over the process umask for inherited permissions. When the result looks unexpected, inspect the directory with <code>getfacl DIRECTORY</code> and look for entries beginning with <code>default:</code>.</p>



<h2 class="wp-block-heading">Practice lab</h2>



<ol class="wp-block-list"><li>Run <code>umask</code> and record the current value.</li><li>Create <code>lab-file-a</code> with <code>touch</code> and <code>lab-dir-a</code> with <code>mkdir</code>.</li><li>Inspect both with <code>ls -ld</code>.</li><li>Temporarily run <code>umask 027</code>.</li><li>Create <code>lab-file-b</code> and <code>lab-dir-b</code>.</li><li>Compare the permissions of the A and B objects.</li><li>Restore the original mask before leaving the shell.</li></ol>



<h2 class="wp-block-heading">Knowledge check</h2>



<ol class="wp-block-list"><li>What does <code>umask</code> control?</li><li>What typical file permission results from a requested mode of <code>666</code> with <code>umask 022</code>?</li><li>What typical directory permission results from <code>777</code> with <code>umask 027</code>?</li><li>Can changing <code>umask</code> modify a file that already exists?</li><li>Why does <code>umask 000</code> not automatically make a normal new file executable?</li></ol>



<h2 class="wp-block-heading">Answer guide</h2>



<ol class="wp-block-list"><li>It controls which permission bits are masked off when new files and directories are created.</li><li>Typically <code>644</code>.</li><li>Typically <code>750</code>.</li><li>No. Use <code>chmod</code> to change permissions on an existing object.</li><li>Because ordinary file-creation tools commonly request <code>666</code>, which contains no execute bits for the mask to preserve.</li></ol>



<h2 class="wp-block-heading">Key takeaway</h2>



<p class="wp-block-paragraph"><strong><code>umask</code> sets a permission filter for newly created files and directories; <code>chmod</code> edits permissions after creation.</strong> Check the current mask before changing it, test in a disposable location, and remember that ACLs or service-specific settings can affect the final permissions.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>Advertisement</strong></p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Follow BitcoinVersus.Tech for independent technology reporting and open-source technical education.</em></figcaption></figure>



<p class="wp-block-paragraph"><strong><em><sup>BitcoinVersus.Tech Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</sup></em></strong></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
