---
post_id: 37923
title: "Dune 3.25 Tightens OCaml Build Isolation and Unifies Dependency Versions Across Platforms"
date: "2026-11-30T09:12:04"
modified: "2026-11-30T09:12:04"
permalink: "https://bitcoinversus.tech/2026/11/30/dune-3-25-ocaml-build-isolation-landlock-portable-lockfiles-november-2026/"
categories: [44329]
featured_media: 37921
status: publish
public_body_sha256: "b3a04a80bd0690919328899be1da8ea9e7936a42cd1df3bfa56429a093ff103b"
---

<p class="wp-block-paragraph">The OCaml ecosystem received a significant build-system update on November 12, 2026, when the Dune team released <a href="https://ocaml.org/changelog/2026-11-12-dune3250">Dune 3.25.0</a>. The release changes how build actions discover installed packages, adds filesystem write restrictions on supported Linux kernels and improves package-version selection across platforms. The work addresses a challenge shared with <a href="https://bitcoinversus.tech/2026/11/15/rust-1-100-never-type-cargo-dependency-cooldown-november-2026/">Rust&#8217;s evolving Cargo dependency controls</a>: software must declare and manage the inputs needed to build reliably.</p>

<h2 class="wp-block-heading">From implicit dependencies to declared inputs</h2>

<p class="wp-block-paragraph">A build system translates source files, package definitions and compiler options into executable programs or libraries. If a test or generator can silently access a package installed by a different build step, the dependency graph becomes incomplete. The build might pass on a developer&#8217;s workstation and fail on a clean continuous-integration worker because the latter lacks the incidental package.</p>

<p class="wp-block-paragraph">Dune 3.25 removes the shared installation staging area from the environment exposed to build actions. Actions requiring packages now need explicit package dependencies, including when a documentation test loads a library or a rule calls another installed tool. The declared packages and their library dependency closure determine the relevant environment. Developers migrating an existing project should review failed tests and generators for undeclared requirements rather than restoring unrestricted access to every installed package.</p>

<p class="wp-block-paragraph">The following OCaml Workshop presentation explains the earlier introduction of package management directly into Dune:</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/cgpnBdXsW2c?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<h2 class="wp-block-heading">Operating-system enforcement</h2>

<p class="wp-block-paragraph">Projects selecting Dune language version 3.25 gain additional write restrictions for sandboxed actions on Linux systems supporting Landlock ABI version 3 or later. Landlock is a kernel mechanism that allows processes to restrict their own access to filesystem resources. The release limits writes to designated sandbox, temporary and action-trace locations, together with the documented device-directory exception. The protection is conditional on the operating system and project configuration; it does not establish complete network isolation or guarantee that arbitrary third-party code is safe.</p>

<p class="wp-block-paragraph">Build isolation also matters when teams accelerate their toolchains. Our coverage of <a href="https://bitcoinversus.tech/2026/11/23/rust-nightly-parallel-frontend-two-threads-44-percent-check-time-2026/">parallel Rust compiler checking</a> illustrates why dependency correctness must remain independent of execution order. Dune now allows RPC build requests to proceed concurrently rather than placing them in a queue, while watch servers can accept additional forwarded requests. The release also displays batch-build duration and average process parallelism. No universal speedup is claimed by the changelog.</p>

<p class="wp-block-paragraph">The following earlier tutorial introduces a typical Dune project workflow:</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/F_PRxXJFyMI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<h2 class="wp-block-heading">One dependency version across platforms</h2>

<p class="wp-block-paragraph">Portable lock directories now select a package version that satisfies every requested platform, failing when no common version exists. Consider a library that requires one release on Linux but an incompatible release on another platform. Rejecting the inconsistent lock configuration exposes the conflict before separate builds produce incompatible artifacts. Teams should still test each target because platform-specific compiler, system-library and runtime differences remain possible.</p>

<p class="wp-block-paragraph">Generated files are now read-only even for projects using older Dune language versions, and shell completion has been expanded. The <a href="https://ocaml.org/docs/your-first-program">official first-program tutorial</a> documents the basic compile-and-run workflow. The following historical introduction covers Jbuilder, the predecessor name of Dune, rather than the new release:</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/BNZhmMAJarw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<p class="wp-block-paragraph">The release&#8217;s compatibility changes warrant staged adoption. The experience of <a href="https://bitcoinversus.tech/2026/11/29/rust-1-100-1-iterator-trait-regression-fix-november-2026/">Rust&#8217;s recent iterator regression correction</a> demonstrates why maintainers should distinguish new features from migration risk. Dune users can evaluate clean builds, test outcomes and repeatability across supported targets, much as <a href="https://bitcoinversus.tech/2026/11/29/smartchart-100-data-driven-charts-six-advanced-methods/">SmartChart&#8217;s expanded Python toolchain</a> depends on repeatable execution and valid inputs. The November update strengthens the structure of OCaml builds; actual performance and compatibility remain project-specific.</p>

<p class="wp-block-paragraph">Cover reference: OCaml Workshop 2025 presentation thumbnail, historical context.</p>

<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please scan the QR code below.</em></p>
<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>