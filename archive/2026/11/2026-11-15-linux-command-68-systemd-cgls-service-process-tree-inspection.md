---
title: "Linux Command #68 – systemd-cgls: Inspect Service and Process Trees (Linux OS)"
date: 2026-11-15
published: "2026-11-15T17:33:19"
modified: "2026-12-11T18:16:45"
wordpress_post_id: 32741
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/15/linux-command-68-systemd-cgls-service-process-tree-inspection/"
featured_media_id: 32735
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Linux Command #68</strong> introduces <code>systemd-cgls</code>, a read-only tool that recursively displays Linux control groups and their member processes as a tree. Control groups (cgroups) organize processes for accounting and resource management. The command complements <a href="https://bitcoinversus.tech/2026/11/06/linux-command-67-systemd-cgtop-cgroup-cpu-memory-io/">Linux Command #67 on <code>systemd-cgtop</code></a>: one reveals the process hierarchy; the other shows sampled CPU, memory and I/O statistics where accounting supports them.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/FTHz3PktxTA?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Sander van Vugt, “Understanding Systemd Cgroups,” July 23, 2023. Linux Foundation administration instructor explains systemd control-group concepts. Credit: RhatCertification / YouTube. The upstream manual remains the authority for current options.</em></p>



<h2 class="wp-block-heading">Services, scopes and slices</h2>



<p class="wp-block-paragraph">The upstream <a href="https://systemd.io/CONTROL_GROUP_INTERFACE/">systemd control-group interface</a> identifies three key units: services manage processes started by systemd, scopes group externally created processes, and slices arrange services and scopes hierarchically. The root slice is <code>-.slice</code>; typical hosts also expose <code>system.slice</code> for system services and <code>user.slice</code> for user sessions. A printed process is not automatically a separate systemd service.</p>



<p class="wp-block-paragraph">The official <a href="https://www.freedesktop.org/software/systemd/man/latest/systemd-cgls.html">systemd-cgls manual</a> says invoking the command without arguments normally displays the visible systemd control-group hierarchy. <code>--all</code> includes empty groups, <code>--full</code> prevents abbreviated process lines, and <code>--no-pager</code> prints directly to the terminal. The <code>--unit</code> option selects a system unit&#8217;s subtree when a suitable system manager is accessible.</p>



<h2 class="wp-block-heading">Read-only lab and tested container result</h2>



<p class="wp-block-paragraph">The commands below inspect hierarchy and version information; they do not create groups or modify service limits. The final command is an example for a host with a working systemd manager and an actual <code>ssh.service</code> unit; names vary by distribution.</p>



<pre class="wp-block-code"><code>systemd-cgls --version
systemd-cgls --no-pager
systemd-cgls --all --no-pager
systemd-cgls --unit ssh.service --no-pager</code></pre>



<p class="wp-block-paragraph">A local Debian 13 test returned systemd <strong>257.9</strong> and successfully printed the container&#8217;s visible root group with <code>systemd-cgls --no-pager</code>. A separate <code>--unit ssh.service</code> attempt failed because the isolated environment runs a different PID 1 and cannot contact the host system manager. The result demonstrates command behavior, <strong>not</strong> a validated host-level service inventory.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1600" height="900" data-attachment-id="32737" data-permalink="https://bitcoinversus.tech/linux_command_68_authentic_systemd_cgls_terminal/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?fit=1600%2C900&amp;ssl=1" data-orig-size="1600,900" data-comments-opened="1" data-image-title="Linux systemd-cgls actual Debian 13 container terminal capture" data-image-description="&lt;p&gt;Original BitcoinVersus.Tech screenshot-style typesetting of the actual systemd-cgls &amp;#8211;no-pager output captured on November 15 2026. The command ran within an isolated Debian 13 container, visibility restricted to that namespace.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=1600%2C900&#038;ssl=1" alt="Authentic output of systemd-cgls --no-pager from a Debian 13 container, showing the limited visible root cgroup and its processes" class="wp-image-32737" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?w=1600&amp;ssl=1 1600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=1024%2C576&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=1536%2C864&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=1200%2C675&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/linux_command_68_authentic_systemd_cgls_terminal.png?resize=1320%2C743&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Read-only terminal capture from Debian 13, systemd 257.9, November 15, 2026. The isolated container does not show the complete host&#8217;s cgroup tree. Original capture: BitcoinVersus.Tech.</em></figcaption></figure>



<h2 class="wp-block-heading">What the tree can—and cannot—prove</h2>



<p class="wp-block-paragraph">A tree helps identify unexpected descendants, check process placement and distinguish a user session from a managed service. It does not itself prove excessive resource consumption, show process history or establish why a service restarted. To investigate a busy branch, compare with <code>systemd-cgtop</code>, then consult service logs and configuration. The related <a href="https://bitcoinversus.tech/2026/10/30/linux-command-66-coredumpctl-linux-os/">Command #66 <code>coredumpctl</code> lesson</a> explains post-crash evidence, while <a href="https://bitcoinversus.tech/2026/10/28/linux-command-65-systemd-analyze-linux-os/">Command #65 <code>systemd-analyze</code></a> covers boot timing.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/3yZDmelSU4w?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Red Hat Enterprise Linux, “Systemd | Red Hat Enterprise Linux Presents 53,” March 8, 2023. Official discussion and demonstration; the cgroup CPU/memory allocation segment begins around 30:24. Credit: Red Hat / YouTube.</em></p>



<p class="wp-block-paragraph">A container or restricted namespace may expose only part of the host hierarchy. Missing branches therefore do not establish that a workload is absent. The Linux kernel&#8217;s <a href="https://docs.kernel.org/admin-guide/cgroup-v2.html">cgroup v2 documentation</a> describes unified hierarchy mechanics; <a href="https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html">systemd resource-control guidance</a> explains how units consume the kernel interfaces.</p>



<h2 class="wp-block-heading">Operating procedure</h2>



<p class="wp-block-paragraph">For authorized diagnostics, record the systemd and kernel versions, command and timestamp; inspect the tree without elevated privileges when feasible; then correlate process names with unit status and logs. Do not terminate processes or adjust cgroup limits merely because a branch looks unfamiliar. <a href="https://bitcoinversus.tech/2026/11/12/linux-systemd-run-transient-services-scopes-cpu-memory-resource-limits/">The <code>systemd-run</code> lesson</a> covers transient services and scopes, while <a href="https://bitcoinversus.tech/2026/10/11/how-linux-boots-uefi-grub-initramfs-kernel-systemd/">How Linux Boots</a> provides the PID 1 background.</p>



<p class="wp-block-paragraph"><strong>Knowledge check with explained answers</strong><br><strong>What is a control group?</strong> It is a kernel grouping of processes that can be used to account for or limit resources.<br><strong>Does a tree listing measure pressure on the CPU or memory?</strong> No. It shows what belongs to the visible groups; usage and pressure require separate accounting information.<br><strong>Why might a service be absent inside a container?</strong> A namespace can hide other portions of the host hierarchy, so absence from that view is not proof that the service is stopped.</p>



<p class="wp-block-paragraph"><strong>Conclusion:</strong> <code>systemd-cgls</code> answers which processes appear beneath a visible control-group branch. Reliable troubleshooting then requires accounting data, unit context and an awareness of namespace restrictions.</p>



<p class="wp-block-paragraph"><em><strong>Editor&#8217;s Note:</strong> Commands and limitations were checked against upstream systemd documentation and a local read-only Debian 13 systemd 257.9 test. The original 1200 × 630 watercolor-and-ink cover contains a conceptual tree and the neon-green Bitcoinversus.tech watermark; the in-story terminal capture shows a real restricted environment, not an entire production host. YouTube publisher identities were verified through public listings. WordPress-rendered embeds and actual player playback are separately audited.</em></p>



<figure class="wp-block-image size-medium" style="max-width:260px;margin:1.25rem auto"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech QR code for an optional donation of 5,000 satoshis" class="wp-image-24043" style="width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech 5,000-satoshi donation QR.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is volunteer-run and publishes independent technical education. An optional <strong>5,000-satoshi</strong> donation supports research. Display the QR on a second screen and scan it with a compatible Bitcoin wallet. On the same phone, use a wallet that supports importing a saved QR image. Independently verify recipient <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> and the amount; Bitcoin transactions are generally irreversible.</em></p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on BitcoinVersus.Tech is Verifiably True. Reporting is educational and informational, not authorization to modify production infrastructure, certified engineering advice, financial advice or investment advice.</em></p>
