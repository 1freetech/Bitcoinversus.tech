---
title: "VS Code 1.144 Lets Coding Agents Keep Working Across Devices"
date: 2026-10-31
published: "2026-10-31T05:02:16"
modified: "2026-11-06T13:58:17"
wordpress_post_id: 27675
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/31/vs-code-1-144-coding-agents-session-continuity-model-comparisons-2026/"
featured_media_id: 27671
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><a href="https://code.visualstudio.com/updates/v1_144">Microsoft released Visual Studio Code 1.144</a> on October 28, 2026, expanding the free code editor&#8217;s AI-assisted development tools with persistent agent sessions, multi-model comparisons and experimental desktop-app control. Developers can now follow supported coding tasks across VS Code, GitHub&#8217;s website, its mobile app and the Copilot command-line interface without restarting the conversation each time they switch tools.</p>



<p class="wp-block-paragraph">The update continues GitHub&#8217;s shift from AI autocomplete toward agents that can edit files, run tools and carry work through a software-development workflow. <a href="https://github.blog/changelog/2026-10-28-github-copilot-in-vs-code-universe-releases/">GitHub&#8217;s October 28 release notes</a> also introduce new controls for reviewing changes and choosing the models that perform a task. Not every feature is generally available; several remain previews or experiments.</p>



<h2 class="wp-block-heading">Agent Sessions Can Outlive the Editor Window</h2>



<p class="wp-block-paragraph">The new <a href="https://code.visualstudio.com/updates/v1_144">Agent Host</a> runs separately from the editor window, allowing supported local sessions to continue after that window closes. Cloud sessions run on GitHub infrastructure and can be reopened from another client even when the developer&#8217;s computer is offline. Local and remote-hosted sessions still require their respective machines to remain running. An open <a href="https://microsoft.github.io/agent-host-protocol/">Agent Host Protocol</a> lets compatible clients communicate with those sessions.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="904" height="493" data-attachment-id="27674" data-permalink="https://bitcoinversus.tech/vscode-1144-remote-environments-microsoft/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?fit=904%2C493&amp;ssl=1" data-orig-size="904,493" data-comments-opened="1" data-image-title="VS Code 1.144 Remote Environments Dialog — Official Microsoft Screenshot" data-image-description="&lt;p&gt;Official product screenshot from Microsoft Visual Studio Code 1.144 release notes, October 28, 2026, https://code.visualstudio.com/updates/v1_144&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?fit=904%2C493&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?resize=904%2C493&#038;ssl=1" alt="Official screenshot of VS Code remote environments showing WSL distributions, SSH hosts, dev tunnels and GitHub environments" class="wp-image-27674" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?w=904&amp;ssl=1 904w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?resize=125%2C68&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?resize=300%2C164&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-remote-environments-microsoft.webp?resize=768%2C419&amp;ssl=1 768w" sizes="auto, (max-width: 904px) 100vw, 904px" /><figcaption class="wp-element-caption"><em>VS Code 1.144 groups remote development environments in one dialog. Screenshot: Microsoft.</em></figcaption></figure>



<p class="wp-block-paragraph">The practical benefit is continuity: a programmer can begin investigating a failing test on a workstation, check the agent&#8217;s progress from a phone and return to inspect changes in the editor. GitHub notes that its new cloud experience requires a paid Copilot plan and may be restricted by organizational policy.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/KT6p0MNXoCE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Patrick Nikoletich demonstrates cross-device Copilot sessions and the Agent Host Protocol during GitHub Copilot Day.</em></p>



<p class="wp-block-paragraph">The open protocol also matters to developers building their own interfaces. Rather than binding an agent to a single chat window, a client can reconnect to an existing session and receive its current state.</p>



<h2 class="wp-block-heading">Copilot Fusion Chooses Models for Coding Tasks</h2>



<p class="wp-block-paragraph"><a href="https://code.visualstudio.com/updates/v1_144">Copilot Fusion</a> is now generally available and can choose one or more models, reasoning effort and execution patterns for a request. The accompanying model-comparison interface runs the same prompt against different models so developers can examine alternative solutions. Fusion&#8217;s higher effort levels depend on the subscription tier, and multiple model calls can incur separate charges.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1133" height="524" data-attachment-id="27673" data-permalink="https://bitcoinversus.tech/vscode-1144-model-comparisons-official-microsoft/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?fit=1133%2C524&amp;ssl=1" data-orig-size="1133,524" data-comments-opened="1" data-image-title="VS Code 1.144 Model Comparison Picker — Official Microsoft Screenshot" data-image-description="&lt;p&gt;Official product screenshot from Microsoft Visual Studio Code 1.144 release notes, October 28, 2026, https://code.visualstudio.com/updates/v1_144&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?fit=1024%2C474&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?resize=1133%2C524&#038;ssl=1" alt="Official VS Code screenshot showing a model comparison picker and judge configuration" class="wp-image-27673" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?w=1133&amp;ssl=1 1133w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?resize=125%2C58&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?resize=300%2C139&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?resize=768%2C355&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/vscode-1144-model-comparisons-official-microsoft.webp?resize=1024%2C474&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>The model comparison picker lets developers compare alternate agent results. Screenshot: Microsoft.</em></figcaption></figure>



<p class="wp-block-paragraph">This does not remove the need for code review or tests. A generated patch may pass a benchmark yet introduce security issues, regressions or incompatible dependencies. VS Code&#8217;s experimental working set adds controls to keep or undo agent edits, although edits made through terminal commands do not appear there.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/xbCa0aa4tRM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>GitHub&#8217;s October 2026 Universe keynote recap demonstrates Copilot Fusion and other new developer tools.</em></p>



<p class="wp-block-paragraph">Another experimental feature allows Copilot agents on macOS and Windows to interact with desktop applications, subject to user approval and organizational controls. Separately, assisted permissions can approve tool actions assessed as low risk, while higher-risk or uncertain actions still require confirmation. The result is a more capable coding workflow—but one where permissions, test evidence and a developer&#8217;s final review remain essential.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support our work and help further secure the integrity of our research initiatives, please scan the QR code below to donate 5,000 sats. For best results, scan the QR code from a laptop or larger screen.</em></p>



<p class="wp-block-paragraph"><em>Bitcoin address: <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong>. Confirm the destination address before sending.</em></p>



<p class="wp-block-paragraph">To scan the QR code below, open this page on another screen and scan it with your mobile Bitcoin wallet. If your wallet supports scanning a saved image, you can save the QR image and scan it from your phone instead.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech 5,000-satoshi Bitcoin donation QR" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech original donation QR code.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
