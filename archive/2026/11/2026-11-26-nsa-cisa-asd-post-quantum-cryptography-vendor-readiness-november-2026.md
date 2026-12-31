---
title: "US and Australia Urge Buyers to Check Vendors for Quantum Readiness"
date: 2026-11-26
published: "2026-11-26T07:36:54"
modified: "2026-12-17T07:18:03"
wordpress_post_id: 35633
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/nsa-cisa-asd-post-quantum-cryptography-vendor-readiness-november-2026/"
featured_media_id: 35625
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">The United States and Australia have updated their guidance for evaluating technology suppliers ahead of the migration to post-quantum cryptography (PQC). The National Security Agency announced the joint publication with CISA and the Australian Signals Directorate on November 4, 2026. Australia published its accompanying update on November 5. The agencies want buyers to examine how suppliers will replace vulnerable cryptography before signing or renewing contracts.</p>



<p class="wp-block-paragraph">The <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4641375/nsa-joins-asds-acsc-and-cisa-to-provide-practical-questions-to-evaluate-third-p/">NSA announcement</a> emphasizes a problem that extends beyond selecting an encryption algorithm: an organization may depend on security mechanisms controlled by manufacturers, cloud operators or managed service providers. A migration plan cannot succeed if critical components cannot be upgraded. Featured illustration credit: J. Wang/NIST and Shutterstock.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=qFYap9_-RTQ">NIST’s post-quantum cryptography presentation</a> outlines migration and interoperability work.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/qFYap9_-RTQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Post-Quantum Cryptography at NIST, a 2026 presentation covering migration and interoperability work. Background material predating the November guidance.</figcaption></figure>



<h2 class="wp-block-heading">Where cryptography hides inside infrastructure</h2>



<p class="wp-block-paragraph">A network switch may use public-key cryptography to establish administrative connections, verify firmware signatures and authenticate management services. A storage appliance may use separate mechanisms to protect backups and communicate with its controllers. Hardware security modules and certificates create additional dependencies. Replacing a library in an application does not necessarily change the algorithms used by embedded firmware or external services.</p>



<p class="wp-block-paragraph">The <a href="https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors">revised vendor questionnaire</a> asks suppliers to identify their cryptographic components, including inherited libraries and hardware-bound operations. A cryptographic bill of materials can document algorithms, protocols, parameter choices and implementation locations. Procurement teams can then identify products that require firmware upgrades, component replacement or new vendor commitments.</p>



<h2 class="wp-block-heading">From inventory to controlled migration</h2>



<p class="wp-block-paragraph">The agencies organize their recommendations around discovery, assessment, prioritization, implementation and stakeholder communication. Buyers should ask when standards-based algorithms will become available, how vendors validate implementations and whether certificates or key-management processes will change. A supplier that cannot yet provide a complete answer may still have a credible plan, provided its limitations and milestones are explicit.</p>



<p class="wp-block-paragraph">For example, a data center operator purchasing equipment expected to remain in service for ten years can ask whether its secure-boot trust anchors can accept updated signature algorithms without replacing the motherboard. The answer affects maintenance budgets, deployment schedules and the risk of prematurely retiring otherwise functional hardware.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=uE_Y1C4QPU8">NIST’s quantum-resistant encryption explainer</a> describes why migration matters.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/uE_Y1C4QPU8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">NIST educational video explaining the motivation for quantum-resistant encryption, linked from the <a href="https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc">NCCoE migration project</a>. Archival background, not the new joint announcement.</figcaption></figure>



<h2 class="wp-block-heading">Why the timeline matters</h2>



<p class="wp-block-paragraph">NIST’s <a href="https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography">October 27 migration announcement</a> describes accelerated United States federal deadlines for high-value and high-impact systems: 2030 for key establishment and 2031 for digital signatures. The broader federal migration target is 2035. Those milestones are not a universal legal deadline for every private company. Organizations must assess the requirements applicable to their own jurisdictions and contracts.</p>



<p class="wp-block-paragraph">Sensitive information intercepted today may remain valuable for decades. A future sufficiently capable quantum computer could threaten conventional public-key protection of previously collected communications. The guidance addresses that risk through preparation; it does not establish that such a computer already exists or predict when one will become available.</p>



<p class="wp-block-paragraph">Related reporting includes <a href="https://bitcoinversus.tech/2026/11/22/cloudflare-post-quantum-geokey-manager-regional-encryption-2026/">Cloudflare’s quantum-resistant key management</a>, <a href="https://bitcoinversus.tech/2026/11/19/iosco-quantum-computing-finance-bitcoin-security-warning-november-2026/">financial-sector quantum readiness</a>, <a href="https://bitcoinversus.tech/2026/11/08/openssl-4-1-dtls13-grease-postquantum-cryptography-2026/">OpenSSL’s post-quantum implementation improvements</a> and <a href="https://bitcoinversus.tech/2026/11/22/lattice-quside-verified-quantum-entropy-server-root-of-trust-2026/">hardware roots of trust</a>.</p>



<p class="wp-block-paragraph">The practical measure of readiness is evidence: supported algorithms, documented dependencies, credible delivery dates, interoperability tests and an approved rollout plan. Cryptographic modernization is a supply-chain engineering project, not merely a change to an encryption setting.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
