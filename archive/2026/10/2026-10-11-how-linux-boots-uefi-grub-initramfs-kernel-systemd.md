---
title: "How Linux Boots"
date: 2026-10-11
published: "2026-10-11T14:48:21"
modified: "2026-10-11T14:48:21"
wordpress_post_id: 23596
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/how-linux-boots-uefi-grub-initramfs-kernel-systemd/"
featured_media_id: 23592
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Linux does not jump straight from the power button to a desktop or shell. A modern system moves through a chain of stages: firmware starts the machine, a boot loader finds Linux, the kernel initializes hardware, initramfs prepares the real root filesystem, and an init system such as systemd starts user-space services.</strong></p>



<p class="wp-block-paragraph">Understanding that chain is useful because every stage can fail in a different way. A machine that never reaches GRUB has a different problem from one that drops into an initramfs shell, and both are different from a machine that reaches systemd but hangs while starting a service.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Masm_ec0JiQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>This Linux boot-process walkthrough follows the same major stages covered in this lesson: firmware, GRUB, kernel initialization, initramfs, and systemd.</em></figcaption></figure>



<h2 class="wp-block-heading">1. Firmware starts before Linux exists</h2>



<p class="wp-block-paragraph">When power reaches the machine, the operating system is not running yet. The motherboard firmware—normally UEFI on modern computers—initializes enough hardware to locate something bootable. On a UEFI system, that usually means reading the EFI System Partition and launching a boot application such as GRUB.</p>



<p class="wp-block-paragraph">Older BIOS-based systems followed a different path through the master boot record, but the goal was similar: find a boot loader and transfer control to it. <a href="https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/installation_guide/ch-boot-init-shutdown">Red Hat’s boot-process documentation</a> describes both BIOS and UEFI paths and shows how the early boot stages differ by platform.</p>



<h2 class="wp-block-heading">2. GRUB chooses what to boot</h2>



<p class="wp-block-paragraph">GRUB is a boot loader and boot manager. It can present a menu containing Linux kernels, recovery entries, firmware settings, or other operating systems. When an entry is selected, GRUB loads the chosen Linux kernel into memory and normally loads an initramfs image alongside it.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="640" data-attachment-id="23593" data-permalink="https://bitcoinversus.tech/grub-2-boot-menu/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?fit=1280%2C800&amp;ssl=1" data-orig-size="1280,800" data-comments-opened="1" data-image-title="GRUB 2 Boot Menu" data-image-description="&lt;p&gt;GRUB 2 boot menu screenshot by Sizyffe, dated January 26, 2026, licensed CC BY 4.0 via Wikimedia Commons.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;A current GRUB 2 boot menu. GRUB runs before the Linux kernel and lets the system select what to boot. Source: Sizyffe/Wikimedia Commons, CC BY 4.0.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?fit=1024%2C640&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=1024%2C640&#038;ssl=1" alt="GNU GRUB 2 boot menu showing Arch Linux, advanced options, and UEFI firmware settings." class="wp-image-23593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?w=1280&amp;ssl=1 1280w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=125%2C78&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=300%2C188&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=768%2C480&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=1024%2C640&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/grub-2-boot-menu.png?resize=1200%2C750&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>A current GRUB 2 boot menu. GRUB runs before the Linux kernel and lets the system select what to boot. Source: Sizyffe/Wikimedia Commons, CC BY 4.0.</em></figcaption></figure>



<p class="wp-block-paragraph">The kernel image is commonly stored under <code>/boot</code>, often with a name beginning with <code>vmlinuz</code>. The initramfs image is usually nearby. Distribution tools normally maintain the GRUB configuration automatically, so editing the generated <code>grub.cfg</code> file directly is usually the wrong first move.</p>



<h2 class="wp-block-heading">3. The kernel takes control</h2>



<p class="wp-block-paragraph">Once GRUB transfers control, the Linux kernel begins executing. It initializes the CPU, memory management, interrupt handling, device drivers, storage, and other core subsystems. At this point Linux itself is running, but the normal user-space environment is not ready yet.</p>



<p class="wp-block-paragraph">The kernel also receives a command line from the boot loader. You can inspect the command line used for the current boot with:</p>



<pre class="wp-block-code"><code>cat /proc/cmdline</code></pre>



<p class="wp-block-paragraph">Those parameters can tell the kernel where the root filesystem is, enable or disable features, select recovery behavior, or change logging. When troubleshooting, comparing the current command line with a known-good boot can reveal why the system behaved differently.</p>



<h2 class="wp-block-heading">4. initramfs builds a temporary early userspace</h2>



<p class="wp-block-paragraph">The kernel may need drivers, storage discovery, encryption tools, LVM support, RAID assembly, or other utilities before it can mount the real root filesystem. That is the job of initramfs: a small temporary filesystem loaded into RAM during early boot.</p>



<p class="wp-block-paragraph">Once initramfs has made the real root filesystem available, the system switches from that temporary environment to the installed operating system. If this stage fails, Linux may stop at an initramfs or emergency shell instead of continuing to the normal system.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/linuxquestions/comments/xj05gg/what_is_the_first_thing_that_gets_run_when_i_boot/">What is the first thing that gets run when I boot up a linux system?</a><br> by<a href="https://www.reddit.com/user/Luxvoo/">u/Luxvoo</a> in<a href="https://www.reddit.com/r/linuxquestions/">linuxquestions</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A LinuxQuestions discussion walks through the handoff from GRUB to the kernel, initramfs, the real root filesystem, and finally the init system.</em></figcaption></figure>



<h2 class="wp-block-heading">5. systemd becomes PID 1</h2>



<p class="wp-block-paragraph">After the real root filesystem is ready, the kernel starts the first normal user-space process. On most current Linux distributions that process is systemd, running as process ID 1. Its job is to bring up the rest of user space: filesystems, networking, login services, daemons, graphical sessions, and other units required by the selected boot target.</p>



<p class="wp-block-paragraph">The <a href="https://www.freedesktop.org/software/systemd/man/latest/systemd.html">systemd documentation</a> defines systemd as the system and service manager that acts as the init system when it runs as PID 1. If you want a deeper foundation before continuing, see our earlier lesson on <a href="https://bitcoinversus.tech/2026/10/08/what-is-systemd-how-linux-starts-stops-and-watches-background-services/">what systemd does and how it manages background services</a>.</p>



<p class="wp-block-paragraph">Linux process creation becomes especially important after this point. Our lesson on <a href="https://bitcoinversus.tech/2026/10/08/what-are-fork-and-exec-how-linux-creates-and-launches-a-new-program/">how fork() and exec() create and launch programs</a> explains how user-space processes multiply once the system is running. The related lesson on <a href="https://bitcoinversus.tech/2026/10/08/what-is-file-descriptor-linux-fd-files-sockets-pipes-devices/">Linux file descriptors</a> shows how those processes interact with files, devices, pipes, and sockets.</p>



<h2 class="wp-block-heading">6. Targets determine the operating state</h2>



<p class="wp-block-paragraph">systemd groups related units into targets. A server may normally boot to <code>multi-user.target</code>, while a desktop commonly reaches <code>graphical.target</code>. You can see the configured default target with:</p>



<pre class="wp-block-code"><code>systemctl get-default</code></pre>



<p class="wp-block-paragraph">This is the modern equivalent of choosing a broad system state. Targets do not simply run one script after another; systemd uses dependencies and can start independent units in parallel when their ordering rules allow it.</p>



<h2 class="wp-block-heading">7. Use the boot itself as troubleshooting data</h2>



<p class="wp-block-paragraph">A successful boot leaves evidence. The following commands are useful because each answers a different question:</p>



<pre class="wp-block-code"><code>ls -lh /boot
cat /proc/cmdline
systemctl get-default
systemd-analyze
systemd-analyze blame
journalctl -b</code></pre>



<ul class="wp-block-list"><li><code>ls -lh /boot</code> shows installed kernel and initramfs files.</li><li><code>cat /proc/cmdline</code> shows the kernel parameters used for this boot.</li><li><code>systemctl get-default</code> shows the target the system normally tries to reach.</li><li><code>systemd-analyze</code> summarizes boot timing.</li><li><code>systemd-analyze blame</code> ranks units by activation time, although a slow unit is not automatically the root cause of a slow boot.</li><li><code>journalctl -b</code> displays logs from the current boot.</li></ul>



<h2 class="wp-block-heading">A practical troubleshooting map</h2>



<ul class="wp-block-list"><li><strong>No firmware or vendor screen:</strong> investigate power, hardware, display, or firmware first.</li><li><strong>Firmware appears but no boot loader:</strong> inspect boot order, the EFI System Partition, and boot-loader installation.</li><li><strong>GRUB appears but the kernel will not start:</strong> check the selected kernel, kernel command line, and matching initramfs.</li><li><strong>The machine drops into initramfs:</strong> investigate root-filesystem discovery, storage drivers, encryption, LVM, RAID, UUIDs, and filesystem health.</li><li><strong>The kernel boots but services fail:</strong> inspect systemd unit status and the journal.</li><li><strong>The desktop never appears:</strong> determine whether the system reached <code>graphical.target</code> and whether the display manager or graphics stack failed.</li></ul>



<h2 class="wp-block-heading">Exercise</h2>



<p class="wp-block-paragraph">On a Linux machine you can safely inspect the current boot without changing anything. Run the six diagnostic commands above and answer these questions: Which kernel is installed? What root-device argument was passed to the kernel? What is the default systemd target? How long did userspace take to initialize? Which five units show the longest activation times? What errors or warnings appear in the current boot journal?</p>



<p class="wp-block-paragraph">Do not change boot-loader configuration simply because a unit appears near the top of <code>systemd-analyze blame</code>. First establish which stage is actually slow or failing. Boot troubleshooting becomes much easier when you identify the handoff where progress stopped.</p>



<h2 class="wp-block-heading">Knowledge check</h2>



<ol class="wp-block-list"><li>What runs first: GRUB or the Linux kernel?</li><li>Why does Linux use initramfs?</li><li>What is special about PID 1 on a typical systemd-based distribution?</li><li>Which file exposes the kernel command line used for the current boot?</li><li>Which command shows logs from the current boot only?</li></ol>



<h3 class="wp-block-heading">Answers</h3>



<ol class="wp-block-list"><li>GRUB runs before the Linux kernel and loads the kernel into memory.</li><li>initramfs provides a temporary early user space containing the drivers and tools needed to make the real root filesystem available.</li><li>PID 1 is the first normal user-space process; systemd uses that role to start and supervise the rest of the system.</li><li><code>/proc/cmdline</code>.</li><li><code>journalctl -b</code>.</li></ol>



<h2 class="wp-block-heading">The boot chain in one line</h2>



<p class="wp-block-paragraph"><strong>Power → UEFI/BIOS → boot loader → Linux kernel → initramfs → real root filesystem → systemd/PID 1 → services and targets → login or desktop.</strong></p>



<p class="wp-block-paragraph">Memorizing that sequence is less important than understanding the handoffs. Once you know which component owns each stage, a failed boot stops looking like one giant mystery and becomes a smaller, testable problem.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> Linux distributions can use different firmware paths, boot loaders, initramfs implementations, and init systems. This lesson describes the common UEFI + GRUB + initramfs + systemd path used by many modern distributions.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for Linux, networking, data-center, semiconductor, firmware, and open-source technical lessons.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology education:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology education and analysis for informational purposes only.</em></p>
