---
title: "What Is a Memory-Mapped File? How mmap Lets Linux Programs Work With Files Like Memory"
date: 2026-10-10
published: "2026-10-10T06:43:49"
modified: "2026-10-10T06:43:49"
wordpress_post_id: 22937
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/what-is-memory-mapped-file-mmap-linux-file-io/"
featured_media_id: 22932
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A <strong>memory-mapped file</strong> lets a program work with file-backed data through ordinary memory addresses instead of repeatedly calling <code>read()</code> or <code>write()</code> for every chunk. On Linux, the key system call is <strong><code>mmap()</code></strong>.</p>



<p class="wp-block-paragraph">The easiest mental model is: <strong>Linux connects part of a file to part of a process’s virtual address space.</strong> The program can then access that region as if it were memory, while the kernel handles the relationship between virtual addresses, RAM, the <a href="https://bitcoinversus.tech/2026/10/09/what-is-linux-page-cache-ram-file-access/"><strong>page cache</strong></a>, and the file on storage.</p>



<h2 class="wp-block-heading">mmap Does Not Mean “Copy The Whole File Into RAM”</h2>



<p class="wp-block-paragraph">One of the most common misunderstandings is that mapping a 20 GB file instantly loads all 20 GB into physical memory. That is not how normal demand-paged systems work. <code>mmap()</code> establishes a mapping in the process’s <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-virtual-memory-ram-pagefile-swap-page-faults/"><strong>virtual memory</strong></a>; the kernel can bring file-backed pages into RAM when the program actually touches them.</p>



<p class="wp-block-paragraph">The official Linux <a href="https://man7.org/linux/man-pages/man2/mmap.2.html"><strong>mmap(2) manual page</strong></a> defines <code>mmap()</code> as creating a new mapping in the calling process’s virtual address space. That distinction matters because a mapping reserves and describes address-space relationships before every byte necessarily exists in RAM.</p>



<h2 class="wp-block-heading">A File Descriptor Opens The Door</h2>



<p class="wp-block-paragraph">For a normal file-backed mapping, a program first opens the file and receives a <a href="https://bitcoinversus.tech/2026/10/08/what-is-file-descriptor-linux-fd-files-sockets-pipes-devices/"><strong>file descriptor</strong></a>. The program then passes that descriptor to <code>mmap()</code>, along with a length, offset, requested memory protections, and mapping flags.</p>



<pre class="wp-block-code"><code>int fd = open("data.bin", O_RDONLY);
void *p = mmap(NULL, length, PROT_READ, MAP_PRIVATE, fd, 0);</code></pre>



<p class="wp-block-paragraph"><code>mmap()</code> itself is a <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-system-call-syscall-user-mode-kernel-mode/"><strong>system call</strong></a>. It asks the kernel to create a virtual-memory region backed by a file or another supported object.</p>



<h2 class="wp-block-heading">The First Touch Can Trigger A Page Fault</h2>



<p class="wp-block-paragraph">Suppose the mapping exists but the program has not touched a particular page yet. When code first reads from an address in that mapped region, the CPU may discover that the required page is not currently present in the process’s page tables. That generates a <strong>page fault</strong>.</p>



<p class="wp-block-paragraph">The kernel then determines what belongs at that virtual address. For a file-backed mapping, it can obtain the corresponding file data, connect the physical page to the process, update the page tables, and resume the instruction. From the program’s point of view, it simply accessed memory.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/m7E9piHcfr4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Jacob Sorber demonstrates memory-mapped file I/O in C and shows how a program can access file contents through a mapped memory region.</em></figcaption></figure>



<h2 class="wp-block-heading">mmap And The Page Cache Work Together</h2>



<p class="wp-block-paragraph">Memory-mapped file I/O is closely tied to the Linux page cache. The <a href="https://bitcoinversus.tech/2026/10/09/what-is-linux-page-cache-ram-file-access/"><strong>page cache</strong></a> holds file-backed data in RAM so repeated access can often avoid another trip to the storage device.</p>



<p class="wp-block-paragraph">This means buffered <code>read()</code> I/O and memory-mapped I/O are not two completely separate universes. Both can ultimately work with file-backed pages that Linux caches in memory. The difference is primarily in how the application addresses and accesses that data.</p>



<h2 class="wp-block-heading">MAP_PRIVATE And MAP_SHARED Are Very Different</h2>



<p class="wp-block-paragraph">Two of the most important mapping modes are <code>MAP_PRIVATE</code> and <code>MAP_SHARED</code>.</p>



<ul class="wp-block-list"><li><strong>MAP_PRIVATE:</strong> changes made through the mapping are private to the process. Linux can use copy-on-write behavior so writes do not update the underlying file.</li><li><strong>MAP_SHARED:</strong> changes can be visible to other processes mapping the same region and can propagate to the underlying file according to the operating system’s writeback and synchronization rules.</li></ul>



<p class="wp-block-paragraph">The POSIX <a href="https://www.man7.org/linux/man-pages/man3/mmap.3p.html"><strong>mmap specification</strong></a> describes the mapping relationship between a process address space and a memory object. That general model is why memory mapping can support ordinary files, shared memory, and other operating-system facilities.</p>



<h2 class="wp-block-heading">Why Developers Use Memory-Mapped Files</h2>



<p class="wp-block-paragraph">Memory mapping can simplify programs that need random access to large files. Instead of manually seeking, allocating a separate buffer, reading a chunk, keeping track of offsets, and repeating the process, code can often treat the mapped region like an array of bytes or structured records.</p>



<p class="wp-block-paragraph">This can be especially attractive for large indexes, model weights, databases, binary assets, scientific data, compilers, and operating-system tools. It can also reduce some explicit copying and buffering work, although whether it is actually faster depends heavily on access pattern, filesystem behavior, storage, memory pressure, and implementation details.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:500px" ><a href="https://www.reddit.com/r/programming/comments/12ek8dw/we_modified_llamacpp_to_load_weights_using_mmap/">&#34;We modified llama.cpp to load weights using mmap() instead of C&#43;&#43; standard I/O. That enabled us to load LLaMA 100x faster using half as much memory.&#34;</a><br> by<a href="https://www.reddit.com/user/alexeyr/">u/alexeyr</a> in<a href="https://www.reddit.com/r/programming/">programming</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A programming-community discussion around llama.cpp highlights a practical use of mmap for loading very large model weights efficiently.</em></figcaption></figure>



<h2 class="wp-block-heading">Memory Mapping Can Also Share Data Between Processes</h2>



<p class="wp-block-paragraph">With an appropriate shared mapping, two processes can map the same underlying object and communicate through shared pages instead of copying an entire payload through a pipe or socket. Synchronization is still required when multiple processes can modify the same data, because shared memory does not automatically solve race conditions.</p>



<p class="wp-block-paragraph">Mappings also interact with process creation. Linux preserves mappings across <a href="https://bitcoinversus.tech/2026/10/08/what-are-fork-and-exec-how-linux-creates-and-launches-a-new-program/"><strong>fork()</strong></a> with the same mapping attributes, which is one reason copy-on-write and shared-memory behavior are central operating-system concepts.</p>



<h2 class="wp-block-heading">Files Still Have Filesystem Metadata</h2>



<p class="wp-block-paragraph">Memory mapping does not replace the filesystem. The file still has metadata, permissions, ownership, size, timestamps, and an <a href="https://bitcoinversus.tech/2026/10/09/it-what-is-inode-linux-file-metadata/"><strong>inode</strong></a>. The mapping simply gives the process a memory-oriented way to access file-backed contents.</p>



<p class="wp-block-paragraph">If another process truncates a file while a mapping still covers addresses beyond the new end of that file, access can fail dramatically. On Linux, touching an invalid portion of a file-backed mapping can result in <code>SIGBUS</code>. That is one reason memory mapping requires careful ownership and lifecycle rules.</p>



<h2 class="wp-block-heading">mmap Is Not Automatically Faster</h2>



<p class="wp-block-paragraph">Memory mapping is powerful, but it is not a universal performance switch. Sequential buffered I/O can already be extremely efficient. The kernel performs read-ahead, caching, writeback, and other optimizations for ordinary file access.</p>



<p class="wp-block-paragraph">A mapping can also generate many page faults, create virtual-memory-area overhead, complicate error handling, and behave poorly when access patterns are sparse or unpredictable. Large mappings compete for cache residency just like other file-backed pages. Benchmark the real workload instead of assuming that <code>mmap()</code> wins by definition.</p>



<h2 class="wp-block-heading">How To See A Process’s Mappings</h2>



<p class="wp-block-paragraph">Linux exposes a process’s current memory mappings through <code>/proc</code>. You can inspect your shell’s mappings or another process you have permission to examine.</p>



<pre class="wp-block-code"><code>cat /proc/$$/maps

# or
cat /proc/&lt;PID&gt;/maps</code></pre>



<p class="wp-block-paragraph">The output shows address ranges, permissions, file offsets, device and inode information, and the mapped pathname when one exists. That makes <code>/proc/&lt;PID&gt;/maps</code> one of the simplest ways to connect virtual-memory theory to a real running Linux process.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="576" data-attachment-id="22933" data-permalink="https://bitcoinversus.tech/mmap-body-1200x675/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?fit=1200%2C675&amp;ssl=1" data-orig-size="1200,675" data-comments-opened="1" data-image-title="Linux Memory Mapping — Body Image" data-image-description="" data-image-caption="&lt;p&gt;Memory-mapped files connect file-backed storage to a process’s virtual address space so the program can work with file data through memory addresses.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?resize=1024%2C576&#038;ssl=1" alt="Two IT professionals reviewing Linux memory and storage activity beside open server hardware in a data center." class="wp-image-22933" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mmap-body-1200x675-1.jpg?resize=1024%2C576&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Memory-mapped files connect file-backed storage to a process’s virtual address space so the program can work with file data through memory addresses.</em></figcaption></figure>



<h2 class="wp-block-heading">What Happens When The Mapping Is Finished</h2>



<p class="wp-block-paragraph">A process can remove a mapping with <code>munmap()</code>. When the process exits, its mappings are also torn down. Unmapping removes that virtual-address relationship; it does not mean Linux must immediately evict every corresponding file-backed page from the page cache.</p>



<p class="wp-block-paragraph">For writable shared mappings, applications that require strong durability guarantees need to understand synchronization and storage semantics rather than assuming that a memory store is already safely committed to persistent media.</p>



<h2 class="wp-block-heading">The Short Version</h2>



<p class="wp-block-paragraph">A memory-mapped file lets Linux connect file-backed data to a process’s virtual address space. <code>mmap()</code> creates the mapping, page faults can bring needed pages into RAM, the page cache can hold file-backed data, and mapping flags determine whether writes are private or shared.</p>



<p class="wp-block-paragraph">The sentence to remember is: <strong>mmap lets a program address file data like memory, while the kernel manages the paging, caching, and file-backed relationship underneath.</strong></p>



<h2 class="wp-block-heading">Editor’s Note</h2>



<p class="wp-block-paragraph"><strong><em>This evergreen explains the practical Linux memory-mapping model. Exact performance, fault behavior, filesystem semantics, and durability requirements vary by kernel version, filesystem, architecture, and workload.</em></strong></p>



<p class="wp-block-paragraph"><strong><em>BitcoinVersus.Tech is independently maintained. Support options on the site help fund additional technical research, verification, and open educational publishing.</em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. Content is provided for informational purposes.</p>
