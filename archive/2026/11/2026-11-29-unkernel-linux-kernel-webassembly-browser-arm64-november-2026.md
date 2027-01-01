---
post_id: 37823
title: "Unkernel Runs a Real Linux Kernel in the Browser Through WebAssembly"
date: "2026-11-29T19:40:14"
modified: "2026-11-29T19:40:36"
permalink: "https://bitcoinversus.tech/2026/11/29/unkernel-linux-kernel-webassembly-browser-arm64-november-2026/"
categories: [5812,34922710,6]
featured_media: 37827
status: publish
public_body_sha256: "12adb8834bc45382d81ebce836852ccddf23d666559d63d0d204eb823f70cc86"
---

<p class="wp-block-paragraph">Open-source developer Pooya Parsa demonstrated Chromium running within a Linux desktop hosted by a web browser in a November 23, 2026 <a href="https://twitter.com/_pi0_/status/2124666500611256601">X post</a>. His project, Unkernel, compiles the Linux kernel to WebAssembly while executing unmodified Arm64 Linux applications through an instruction emulator. On November 27, Vercel CEO Guillermo Rauch shared a separate demonstration of the system running a coding agent. The <a href="https://github.com/pithings/unkernel">public source repository</a> and <a href="https://news.sulat.com/2026/11/28/unkernel-linux-browser/">independent reporting by Sulat</a> corroborate the architecture. The project complements emerging browser-based developer environments such as <a href="https://bitcoinversus.tech/2026/11/25/cloudflare-kitesurf-open-source-rust-webassembly-ai-agent-browser-2026/">Cloudflare&#8217;s Kitesurf</a>, although the two address different engineering problems.</p>

<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">This is Chromium&#8230; inside Linux&#8230; running on my browser. 🤠<br><br>unkernel now has a GPU and a Desktop that runs unmodified Wayland, X and GL apps with hardware acceleration in high resolution. <a href="https://t.co/Aihy4pv9dQ">pic.twitter.com/Aihy4pv9dQ</a></p>&mdash; Pooya Parsa (@_pi0_) <a href="https://x.com/_pi0_/status/2124666500611256601?ref_src=twsrc%5Etfw">November 23, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Original developer demonstration: Pooya Parsa, November 23, 2026.</figcaption></figure>

<p class="wp-block-paragraph">Watch the <a href="https://twitter.com/_pi0_/status/2124666500611256601">developer&#8217;s exact demonstration on X</a>.</p>

<h2 class="wp-block-heading">Compiling the kernel instead of emulating the whole computer</h2>

<p class="wp-block-paragraph">WebAssembly provides a portable instruction format that compatible browser engines can execute. Unkernel ports Linux kernel code to that format rather than simulating a complete physical processor for every kernel operation. System calls, scheduling and file-system management therefore execute through the compiled kernel. Application binaries still contain Arm64 machine instructions, which the project&#8217;s kwemu component interprets or dynamically translates into WebAssembly. Existing Debian and Alpine packages can consequently operate without being rebuilt specifically for the web platform.</p>

<p class="wp-block-paragraph">A system call transfers control from an application to the kernel to request an operation such as reading a file or creating a process. Unkernel implements the boundary between the emulated application and the compiled operating system. Workloads that spend substantial time computing in application code remain subject to instruction-translation overhead. Our <a href="https://bitcoinversus.tech/2026/11/29/linux-command-72-nsenter-enter-existing-linux-namespaces/">Linux namespaces lesson</a> explains another operating-system mechanism relevant to isolation, but namespaces and browser-hosted execution are not interchangeable.</p>

<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr"><a href="https://t.co/YtMHvZXTZu">https://t.co/YtMHvZXTZu</a> is absolutely unreal. It runs a full Linux kernal and distro in a browser tab. No tricks. The full thing. It can run coding agents, it can even run Chrome inside Chrome 🤯 and it&#39;s… fast!? <a href="https://t.co/gJLbYVyG1t">pic.twitter.com/gJLbYVyG1t</a></p>&mdash; Guillermo Rauch (@rauchg) <a href="https://x.com/rauchg/status/2126416223592473046?ref_src=twsrc%5Etfw">November 27, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Guillermo Rauch&#8217;s separate November 27 demonstration of a browser-hosted Linux coding environment.</figcaption></figure>

<p class="wp-block-paragraph">Watch the <a href="https://twitter.com/rauchg/status/2126416223592473046">November 27 demonstration on X</a>.</p>

<h2 class="wp-block-heading">Storage, graphics and the network boundary</h2>

<p class="wp-block-paragraph">The project documentation describes a read-only distribution image combined with a writable overlay and a browser-backed persistent disk. IndexedDB provides local storage across browser sessions when persistence is enabled. A browser&#8217;s storage policies, quotas and data-clearing behavior still matter. Graphics can be presented through a framebuffer and supported graphics translation layers. Network access can use a Wisp proxy because ordinary browser applications cannot open unrestricted raw TCP sockets. Local execution therefore does not guarantee that network traffic stays on the device. Our <a href="https://bitcoinversus.tech/2026/11/29/bandwidth-delay-product-tcp-window-100gbps-rtt-network-throughput-explained/">network throughput explainer</a> examines how transport conditions can affect applications independently of their processor speed.</p>

<h2 class="wp-block-heading">A demonstration is not a universal performance benchmark</h2>

<p class="wp-block-paragraph">Sulat&#8217;s November 28 report describes Rauch&#8217;s demonstration reaching a Debian prompt with four virtual CPUs in about 1.3 seconds. The repository separately describes faster startup in a Node-based Alpine test. Those measurements use different distributions, environments and timing boundaries. Neither establishes a universal browser boot time. The application instruction emulator also makes computationally intensive workloads different from native execution. An independent comparison should control browser version, host hardware, guest distribution, caching and workload.</p>

<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:500px" ><a href="https://www.reddit.com/r/AlpineLinux/comments/1xzebpa/running_alpine_compiled_in_webassembly_literally/">Running Alpine compiled in WebAssembly (literally running Linux INSIDE a browser)</a><br> by<a href="https://www.reddit.com/user/Chester-Berkeley/">u/Chester-Berkeley</a> in<a href="https://www.reddit.com/r/AlpineLinux/">AlpineLinux</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption">Community demonstration of Alpine in Unkernel, November 18, 2026; separate from the developer&#8217;s original X post.</figcaption></figure>

<p class="wp-block-paragraph">Explore the <a href="https://www.reddit.com/r/AlpineLinux/comments/1xzebpa/running_alpine_compiled_in_webassembly_literally/">original Alpine Linux community discussion</a> or the <a href="https://unkernel.dev/">live project demonstration</a>. Browser compatibility and actual execution were not independently tested here.</p>

<p class="wp-block-paragraph">The engineering opportunity is a portable environment for experimentation, instruction and software development without installing a conventional local virtual machine. Production use would require separate assessment of compatibility, resource limits, persistence and security. Browser sandboxing alone is not proof that arbitrary guest code can safely access credentials or host resources. Our <a href="https://bitcoinversus.tech/2026/11/25/sparewall-070-open-source-linux-firewall-rollback-network-diagnostics-2026/">Linux firewall diagnostics coverage</a> illustrates why operators must verify the actual boundaries of a system rather than rely on its interface.</p>