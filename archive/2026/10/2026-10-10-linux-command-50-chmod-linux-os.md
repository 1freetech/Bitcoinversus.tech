---
title: "Linux Command #50 – chmod (Linux OS)"
date: 2026-10-10
published: "2026-10-10T20:39:07"
modified: "2026-10-10T20:39:07"
wordpress_post_id: 23404
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/linux-command-50-chmod-linux-os/"
featured_media_id: 23403
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong>The <code>chmod</code> command changes who can read, write, or execute a file in Linux.</strong> It is the natural follow-up to <a href="https://bitcoinversus.tech/2026/10/09/linux-command-49-chown-linux-os/">Linux Command #49 – chown</a>, which changes ownership. Ownership and permissions work together, but they are different controls.</p>
<h2 class="wp-block-heading">What chmod means</h2>
<p class="wp-block-paragraph"><code>chmod</code> means <em>change mode</em>. It changes file permission bits for the owner (<code>u</code>), group (<code>g</code>), others (<code>o</code>), or everyone (<code>a</code>). Permissions are read (<code>r</code>), write (<code>w</code>), and execute (<code>x</code>). For directories, execute means permission to traverse or search the directory.</p>
<h2 class="wp-block-heading">Syntax and examples</h2>
<p class="wp-block-paragraph">The basic syntax is <code>chmod MODE FILE</code>. Run <code>ls -l filename</code> before and after changing permissions.</p>
<ul class="wp-block-list"><li><code>chmod u+x script.sh</code> — give the owner execute permission.</li><li><code>chmod g-w report.txt</code> — remove group write permission.</li><li><code>chmod 644 report.txt</code> — owner can read and write; group and others can read.</li><li><code>chmod 755 script.sh</code> — owner can read, write and execute; group and others can read and execute.</li><li><code>chmod 600 secrets.txt</code> — owner can read and write; group and others have no permissions.</li></ul>
<h2 class="wp-block-heading">Understanding numeric modes</h2>
<p class="wp-block-paragraph">Numeric permissions add <strong>read = 4</strong>, <strong>write = 2</strong>, and <strong>execute = 1</strong>. Each digit applies to the owner, group, or others. Thus <code>7 = 4+2+1</code>, <code>6 = 4+2</code>, and <code>5 = 4+1</code>. A mode of <code>755</code> is <code>rwxr-xr-x</code> for a regular file.</p>
<h2 class="wp-block-heading">Changing directories safely</h2>
<p class="wp-block-paragraph">Be cautious with recursive permissions. <code>chmod -R</code> changes every item below a directory, potentially affecting files that should not be executable or writable. For a directory tree that needs access without making every ordinary file executable, GNU chmod supports <code>chmod -R u+rwX directory/</code>: uppercase <code>X</code> adds execute/search only to directories and files that already have execute permission for someone.</p>
<p class="wp-block-paragraph">Never run an unreviewed recursive chmod against system directories or use <code>chmod -R 777</code> as a quick fix. World-writable permissions can expose sensitive data and undermine service security. File access can also depend on ACLs and other system controls.</p>
<h2 class="wp-block-heading">Guided lab</h2>
<ol class="wp-block-list"><li>In a disposable practice folder, create a file with <code>touch demo.sh</code>.</li><li>Check its current permissions with <code>ls -l demo.sh</code>.</li><li>Run <code>chmod u+x demo.sh</code> and inspect the permissions again.</li><li>Run <code>chmod 644 demo.sh</code> and confirm the execute bits are gone.</li><li>Run <code>chmod 600 demo.sh</code> and explain who can read the file.</li></ol>
<h2 class="wp-block-heading">Knowledge check and answers</h2>
<p class="wp-block-paragraph"><strong>1. What does <code>chmod</code> change?</strong> File mode or permission bits, not the file owner. <strong>2. What does 7 represent?</strong> Read, write, and execute (4+2+1). <strong>3. Why is uppercase X useful?</strong> It can grant directory traversal without indiscriminately making ordinary files executable. <strong>4. Which command changes ownership instead?</strong> <code>chown</code>.</p>
<h2 class="wp-block-heading">Further learning</h2>
<p class="wp-block-paragraph">Read the <a href="https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html">GNU Coreutils chmod manual</a> and <a href="https://man7.org/linux/man-pages/man1/chmod.1.html">Linux chmod(1) manual page</a> for symbolic and octal modes, recursion, and special permission bits. Review the preceding <a href="https://bitcoinversus.tech/2026/10/09/linux-command-49-chown-linux-os/">chown lesson</a> and <a href="https://bitcoinversus.tech/2026/10/08/linux-command-48-chgrp-linux-os/">chgrp lesson</a> to understand how owner, group, and permission settings fit together.</p>