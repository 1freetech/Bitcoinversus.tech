# Bitesize #10 Linux, Windows & Software — Fedora 43 draft QA

December 3, 2026. WordPress draft #40164 https://bitcoinversus.tech/?p=40164. Status DRAFT/BLOCKED. Current Bitesize cursor #10 verified; previous #40127. No cursor advance.

- Fedora release-engineering community report https://communityblog.fedoraproject.org/this-week-in-fedora-2026-11-23/ and official start page https://fedoraproject.org/start/ confirm December 2 EOL; December 9 superseded. Fedora official release announcements give dates Oct 28 2025, Apr 28 2026, Nov 3 2026; elapsed days as of Dec 2 400, 218, 29. Age not remaining support. Direct discussion and DNF documentation fetch blocked; no untested upgrade commands given.
- WordPress all relevant statuses search Fedora and GitHub targeted search returned no dedicated matching EOL article; previous Fedora 45 launch linked. Historical dedup not exhaustive. Master Engineer v13 exact path 404; v12.1 and current prompt applied; LieTracker README and first 65 master ledger lines read. All 100 SmartChart definitions reviewed (40+40+20); selected #9 bar for discrete elapsed ages. Chart #40160 QuickChart rendering, not native SmartChart. 
- Approx 439 words including headings, captions and URL text. 4 internal links, chart and historical Fedora 44 release party video RuxNnfllxco (Apr 24) labeled as context. Targeted social searches across named platforms; TikTok blocked, exact originating EOL social post not verified. Cover #40162 metadata 1200×630; original watermark download failed DNS (curl 6). Prior #9 cover QA described oil painting; anime chosen for candidate, exact intervening artwork sequence not established. Actual cover/chart pixels and browser playback/desktop/mobile not independently verified. 
- Saved/view QA: {"status":"draft","cover":40162,"links":[{"url":"https://bitcoinversus.tech/2026/11/05/fedora-linux-45-stratis-installer-rpm-signatures-gnome51/","status":200},{"url":"https://bitcoinversus.tech/2024/11/14/top-linux-distributions-and-their-key-features/","status":200},{"url":"https://bitcoinversus.tech/2026/11/16/suse-linux-enterprise-16-1-immutable-mcp-ai-agent-preview-2026/","status":200},{"url":"https://bitcoinversus.tech/2026/11/28/cachyos-november-2026-signed-easy-anti-cheat-kernel-btrfs-recovery/","status":200}],"chart":true,"video":true,"footer":true,"rendered":{"chart":true,"iframe":true,"footer":true}}.
- No exception authorized for this draft. Hold #10 pending release checks or explicit editor exception; next #11 Programming.

## Exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Fedora Linux 43 reached its scheduled end of life on December 2, 2026, according to the Fedora Project's <a href="https://communityblog.fedoraproject.org/this-week-in-fedora-2026-11-23/">release-engineering report</a>. The decision ends routine project maintenance for the version released on October 28, 2025. Fedora 44 and Fedora 45 remain supported alternatives, with the latter introduced on November 3, 2026. Our earlier report on <a href="https://bitcoinversus.tech/2026/11/05/fedora-linux-45-stratis-installer-rpm-signatures-gnome51/">Fedora 45</a> examined changes to installation and package verification.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The cutoff matters for administrators because a functioning operating system is not necessarily a maintained one. An unsupported installation can continue booting and running applications while losing the normal distribution channel for fixes. Fedora's November 30 announcement, linked from its <a href="https://fedoraproject.org/start/">official start page</a>, confirms the December 2 date. A previously listed December 9 schedule was superseded by the engineering decision.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Understanding the maintenance window</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Fedora's <a href="https://fedoramagazine.org/announcing-fedora-linux-43/">43 release announcement</a>, <a href="https://fedoramagazine.org/announcing-fedora-linux-44/">44 release announcement</a> and <a href="https://fedoramagazine.org/announcing-fedora-linux-45/">45 release announcement</a> establish three release dates: October 28, 2025; April 28, 2026; and November 3, 2026. At the December 2 cutoff, the releases were respectively 400, 218 and 29 elapsed calendar days old. The latter two figures represent age, not their remaining support duration.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40160,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/fedora-43-eol-release-age-smartchart.png" alt="Fedora 43: 400 elapsed days and end of life; Fedora 44: 218 days; Fedora 45: 29 days, both supported." class="wp-image-40160" /><figcaption class="wp-element-caption">Elapsed days as of December 2, 2026, calculated from Fedora's official release dates. Age is not remaining support.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Distribution maintainers integrate upstream corrections, build packages and distribute updates for supported versions. A kernel or application might still receive fixes from its original developers after a distribution reaches end of life, but those fixes are not automatically incorporated into every retired distribution package. The distinction explains why lifecycle policy matters alongside the characteristics discussed in our <a href="https://bitcoinversus.tech/2024/11/14/top-linux-distributions-and-their-key-features/">Linux distribution comparison</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Planning an upgrade</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Before changing releases, administrators should identify the installed edition and version, verify backups, review available disk space and record custom repositories. Fedora Workstation and Server use package-based upgrade mechanisms, whereas Atomic Desktop editions use image-based rebasing. Selecting the correct process matters: instructions intended for a conventional RPM-managed installation should not be applied blindly to an image-based system.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=RuxNnfllxco","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=RuxNnfllxco
</div><figcaption class="wp-element-caption">Fedora community's April 24, 2026, release party for Fedora 44; historical context, not footage of the end-of-life announcement.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Consult Fedora's edition-specific upgrade documentation before proceeding. Test critical services and dependencies on a representative machine where practical. System administrators should verify network interfaces, authentication, storage mounts, scheduled jobs and application health after the upgrade, then retain an appropriate recovery path. Our <a href="https://bitcoinversus.tech/2026/11/16/suse-linux-enterprise-16-1-immutable-mcp-ai-agent-preview-2026/">SUSE immutable-system coverage</a> provides context for alternative deployment approaches.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Recovery and update design are related engineering concerns, as illustrated by our <a href="https://bitcoinversus.tech/2026/11/28/cachyos-november-2026-signed-easy-anti-cheat-kernel-btrfs-recovery/">CachyOS recovery report</a>. Fedora 43's retirement is therefore a maintenance deadline rather than a shutdown event. Administrators should plan migration to a maintained release instead of relying on an installation that merely continues functioning.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->