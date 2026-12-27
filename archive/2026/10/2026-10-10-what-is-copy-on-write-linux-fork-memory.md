---
title: "What Is Copy-on-Write? How Linux Saves Memory When Processes Fork"
date: 2026-10-10
published: "2026-10-10T06:51:09"
modified: "2026-10-10T06:51:09"
wordpress_post_id: 22947
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/what-is-copy-on-write-linux-fork-memory/"
featured_media_id: 22943
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Copy-on-write</strong>, usually shortened to <strong>COW</strong>, is a memory-saving technique built around a simple idea: <strong>do not copy data until somebody actually changes it.</strong> Linux uses this idea heavily when one process creates another with <code>fork()</code>.</p>



<p class="wp-block-paragraph">If a process using several gigabytes of memory calls <code>fork()</code>, Linux does not normally duplicate every byte of that physical RAM immediately. Instead, the parent and child can temporarily point at the same physical pages while the kernel uses <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-virtual-memory-ram-pagefile-swap-page-faults/"><strong>virtual memory</strong></a> and page-table permissions to keep the two processes logically separate.</p>



<h2 class="wp-block-heading">The Big Idea: Share First, Copy Later</h2>



<p class="wp-block-paragraph">Imagine a parent process has 1 GB of private memory and calls <a href="https://bitcoinversus.tech/2026/10/08/what-are-fork-and-exec-how-linux-creates-and-launches-a-new-program/"><strong>fork()</strong></a>. The child needs to begin with what looks like the same address space. A naive implementation could allocate another 1 GB and copy everything immediately.</p>



<p class="wp-block-paragraph">Copy-on-write avoids that eager copy. Parent and child initially reference the same physical memory pages. Their page-table entries are arranged so ordinary reads can continue, but a later write to a shared COW page triggers kernel work before the modification is allowed to become private to that process.</p>



<p class="wp-block-paragraph">The Linux <a href="https://man7.org/linux/man-pages/man2/fork.2.html"><strong>fork(2) manual page</strong></a> explains that Linux implements <code>fork()</code> with copy-on-write pages, so the initial cost is dominated more by duplicating page tables and process structures than by copying all of the parent’s physical memory.</p>



<h2 class="wp-block-heading">A Write Turns Into A Page Fault</h2>



<p class="wp-block-paragraph">The interesting moment happens when the parent or child tries to modify a page that is still shared under copy-on-write rules. The page is not currently writable in the way that process expects, so the CPU’s memory-management hardware raises a <strong>page fault</strong>.</p>



<p class="wp-block-paragraph">The kernel examines the fault and recognizes that this is not necessarily a programming error. It can allocate a new physical page, copy the old page’s contents into it, update the writing process’s page table to point at the private copy, make that mapping writable, and then resume the instruction. Only the page that was changed needs to be copied.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kQ8SP1JmAhg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>State &amp; Flow walks through Linux fork(), page tables, write faults, and the copy-on-write path from shared physical pages to a private page.</em></figcaption></figure>



<h2 class="wp-block-heading">Page Tables Make The Trick Possible</h2>



<p class="wp-block-paragraph">Each process has its own virtual address space, but virtual addresses are translated to physical memory through page tables. Two different processes can therefore have virtual pages that point to the same physical frame without sharing an identical page-table structure.</p>



<p class="wp-block-paragraph">The official Linux kernel documentation on <a href="https://docs.kernel.org/next/mm/page_tables.html"><strong>page tables and page faults</strong></a> explicitly lists copy-on-write as a normal reason the MMU can trigger a fault. The kernel’s fault handler then decides whether the access should be satisfied, copied, rejected, or handled in some other way.</p>



<h2 class="wp-block-heading">fork() Is Fast Because Most Programs Do Not Need An Immediate Full Copy</h2>



<p class="wp-block-paragraph">A common Unix pattern is <code>fork()</code> followed quickly by <code>exec()</code>. The child exists briefly with the parent’s inherited address-space view, then <code>exec()</code> replaces that address space with a new program. Copying every private memory page before that replacement would often be wasted work.</p>



<p class="wp-block-paragraph">Copy-on-write therefore makes the normal <a href="https://bitcoinversus.tech/2026/10/08/what-are-fork-and-exec-how-linux-creates-and-launches-a-new-program/"><strong>fork-and-exec</strong></a> workflow much more practical. Pages that nobody modifies can remain shared until the old relationship disappears.</p>



<h2 class="wp-block-heading">COW Does Not Mean fork() Is Free</h2>



<p class="wp-block-paragraph">Linux still has work to do when a process forks. It must create a new process, duplicate or establish references to process metadata, build the child’s page-table view, and manage references to files and other resources. A very large address space can therefore make <code>fork()</code> noticeably more expensive even when physical pages are not eagerly copied.</p>



<p class="wp-block-paragraph">Writes after the fork also cost something. A workload that rapidly modifies most of its private memory can trigger many COW faults, allocations, and page copies. Copy-on-write is efficient when sharing lasts long enough to avoid unnecessary copying; it does not eliminate the cost of eventually diverging data.</p>



<h2 class="wp-block-heading">MAP_PRIVATE Uses The Same General Idea</h2>



<p class="wp-block-paragraph">Copy-on-write also appears with private <a href="https://bitcoinversus.tech/2026/10/10/what-is-memory-mapped-file-mmap-linux-file-io/"><strong>memory-mapped files</strong></a>. A mapping created with <code>MAP_PRIVATE</code> can initially reflect file-backed pages, but changes made through that private mapping are not written back as modifications to the original file.</p>



<p class="wp-block-paragraph">When a process writes to a privately mapped page, Linux can give that process a private changed copy while preserving the original file-backed contents for other users of the file. That is the same broad COW philosophy: share an existing representation until mutation requires separation.</p>



<h2 class="wp-block-heading">Why Memory Numbers Can Be Confusing After fork()</h2>



<p class="wp-block-paragraph">After a fork, both processes may show substantial resident memory even though some of those physical pages are shared. Simply adding two processes’ RSS values can therefore overstate how much unique physical RAM the pair consumes.</p>



<p class="wp-block-paragraph">Linux exposes more detailed accounting in <code>/proc/&lt;PID&gt;/smaps</code>. Metrics such as proportional set size can help distribute the cost of shared pages across the processes using them, while private dirty pages reveal memory that has diverged from shared backing.</p>



<pre class="wp-block-code"><code>grep -E 'Rss|Pss|Private|Shared' /proc/&lt;PID&gt;/smaps_rollup</code></pre>



<h2 class="wp-block-heading">Copy-on-Write Also Appears In Storage</h2>



<p class="wp-block-paragraph">The term copy-on-write is not limited to process memory. Filesystems and storage systems can apply the same principle at a different layer: instead of overwriting an existing block in place, they can preserve the old block and write changed data somewhere else.</p>



<p class="wp-block-paragraph">That design enables efficient snapshots and clones because unchanged blocks can remain shared. It is conceptually similar to memory COW but technically distinct: one mechanism works with virtual-memory pages and process address spaces, while another works with persistent storage blocks, metadata, and filesystem consistency.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/linux/comments/1v0uqx6/how_fork_duplicates_a_process_without_copying_its/">How fork() duplicates a process without copying its memory</a><br> by<a href="https://www.reddit.com/user/Ok_Marionberry8922/">u/Ok_Marionberry8922</a> in<a href="https://www.reddit.com/r/linux/">linux</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A recent Linux community discussion focuses on the same practical question: how fork() can duplicate a process without immediately copying all of its physical memory.</em></figcaption></figure>



<h2 class="wp-block-heading">Copy-on-Write Has Security History Too</h2>



<p class="wp-block-paragraph">Because COW sits directly in the virtual-memory and page-fault path, bugs in its implementation can have serious consequences. The famous “Dirty COW” vulnerability exploited a race involving private read-only memory mappings and copy-on-write handling, demonstrating that a performance optimization can also become part of the system’s security boundary.</p>



<p class="wp-block-paragraph">The lesson is broader than that one vulnerability: memory ownership, permissions, reference counting, and page-fault behavior all have to remain correct even when many threads or processes interact with the same underlying data.</p>



<h2 class="wp-block-heading">COW Works With The Page Cache, But They Are Not The Same Thing</h2>



<p class="wp-block-paragraph">The <a href="https://bitcoinversus.tech/2026/10/09/what-is-linux-page-cache-ram-file-access/"><strong>Linux page cache</strong></a> keeps file-backed data in RAM to reduce storage I/O. Copy-on-write is a policy for delaying duplication until a write requires a separate copy. The mechanisms can interact, especially with private file mappings, but they solve different problems.</p>



<p class="wp-block-paragraph">A useful rule is: <strong>the page cache answers “can this file data stay in RAM for reuse?” while copy-on-write answers “can these users keep sharing the same underlying data until one changes it?”</strong></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="576" data-attachment-id="22944" data-permalink="https://bitcoinversus.tech/copy-on-write-body-1200x675/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?fit=1200%2C675&amp;ssl=1" data-orig-size="1200,675" data-comments-opened="1" data-image-title="Linux Copy-on-Write — Body Image" data-image-description="" data-image-caption="&lt;p&gt;Copy-on-write lets processes share physical memory until one of them changes a page, at which point Linux creates a private copy of that page.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?resize=1024%2C576&#038;ssl=1" alt="A systems engineer studying Linux process memory and virtual-memory activity on multiple monitors in a server lab." class="wp-image-22944" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/copy-on-write-body-1200x675-1.jpg?resize=1024%2C576&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Copy-on-write lets processes share physical memory until one of them changes a page, at which point Linux creates a private copy of that page.</em></figcaption></figure>



<h2 class="wp-block-heading">A Small Mental Example</h2>



<p class="wp-block-paragraph">Suppose a parent has four private memory pages: A, B, C, and D. After <code>fork()</code>, parent and child can initially reference the same physical A, B, C, and D pages. If the child modifies only page C, Linux can create a new C page for the child while A, B, and D remain shared.</p>



<p class="wp-block-paragraph">That is why COW scales better than immediately duplicating the entire address space when only a small portion will change. The amount of extra physical memory grows with the pages that actually diverge, not automatically with the full virtual size of the process.</p>



<h2 class="wp-block-heading">The Short Version</h2>



<p class="wp-block-paragraph">Copy-on-write lets Linux delay expensive copying. After <code>fork()</code>, parent and child can share physical pages. A write to a shared COW page triggers a page fault, Linux creates a private copy for the writer, updates the page tables, and execution continues.</p>



<p class="wp-block-paragraph">The sentence to remember is: <strong>share memory while it stays identical; copy only the pages that actually change.</strong></p>



<h2 class="wp-block-heading">Editor’s Note</h2>



<p class="wp-block-paragraph"><strong><em>This evergreen explains the practical Linux copy-on-write model. Exact fault paths, page-table behavior, accounting, huge-page interactions, and implementation details vary across kernel versions and architectures.</em></strong></p>



<p class="wp-block-paragraph"><strong><em>BitcoinVersus.Tech is independently maintained. Support options on the site help fund additional technical research, verification, and open educational publishing.</em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. Content is provided for informational purposes.</p>
