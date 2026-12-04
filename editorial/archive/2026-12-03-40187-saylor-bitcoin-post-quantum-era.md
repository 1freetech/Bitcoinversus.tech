# Michael Saylor Says Bitcoin Is Preparing for the Post-Quantum Era

- WordPress ID: 40187
- Status: publish, independently retrieved through WordPress edit and view contexts.
- Published date (site local): 2026-12-03T19:10:38
- URL: https://bitcoinversus.tech/2026/12/03/michael-saylor-bitcoin-preparing-post-quantum-era-december-2026/
- Classification: independent Bitcoin story; editor explicitly authorized publication December 3, 2026 with disclosed outstanding QA limitations and no change to any rotation cursor.
- Featured cover: 40196, 1200×630 per media metadata; conceptual generated artwork. Chart: 40194, QuickChart-rendered SmartChart-style raw signature-size comparison using BIP-340 and NIST FIPS 204 Table 2. Synced footer: 33935.
- Readback checks: {"edit_status":"publish","view_status":"publish","featured_media":40196,"view_featured_media":40196,"chart_saved":true,"chart_rendered":true,"x_saved":true,"x_rendered_reference":true,"x_embed_markup":false,"footer_saved":true,"footer_rendered":true,"internal_links":4}.
- Original X post supplied by editor; direct retrieval failed, independent reporting corroborates statement; original post text and live embed functionality not independently verified. Original approved watermark 34354 not applied. Image pixels, native SmartChart execution, complete social discovery, device testing and actual live multimedia functionality remain unverified. Independent public URL retrieval returned an internal error; no signed-out accessibility or browser-rendering claim.
- No rotation cursor modified. Prior draft QA record: qa/ledger/2026-12-03-40187-saylor-post-quantum-qa.md.

## Exact published Gutenberg source

<!-- wp:paragraph --><p>Strategy executive chairman Michael Saylor has expressed confidence that Bitcoin can adapt to emerging cryptographic threats as developers investigate post-quantum security. The remarks attributed to Saylor in an <a href="https://x.com/saylor/status/2128496979781058717">X post dated December 3, 2026</a> follow a <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/">December 2 joint statement from U.S. cybersecurity agencies</a> urging accelerated cryptographic modernization. Our <a href="https://bitcoinversus.tech/2026/10/14/coinbase-bitcoin-prepare-quantum-computers-now/">earlier Coinbase coverage</a> examined the need for advance preparation.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Saylor's remarks were reported independently by <a href="https://crypto.news/michael-saylor-says-bitcoin-can-withstand-ai-and-quantum-computing-threats/">crypto.news</a> and <a href="https://tradersunion.com/news/market-voices/show/4528470-bitcoin-cryptography-post-quantum/">Traders Union</a>. The editor-supplied transcription reads:</p><!-- /wp:paragraph -->

<!-- wp:quote --><blockquote class="wp-block-quote"><p>Bitcoin can upgrade its cryptography, and developers are already preparing for the post-quantum era.</p><p>No practical AI or quantum attack on Bitcoin’s cryptography has been publicly demonstrated.</p><p>I expect Bitcoin to keep pace with the rest of the digital world.</p><cite>Michael Saylor, December 3, 2026; statement corroborated by independent reporting, original X page not independently retrievable.</cite></blockquote><!-- /wp:quote -->

<!-- wp:embed {"url":"https://x.com/saylor/status/2128496979781058717","type":"rich","providerNameSlug":"twitter","responsive":true} --><figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://x.com/saylor/status/2128496979781058717
</div></figure><!-- /wp:embed -->

<!-- wp:heading --><h2 class="wp-block-heading">Why quantum computing matters to Bitcoin</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Bitcoin relies on elliptic-curve digital signatures to authorize spending. Legacy transactions use ECDSA, while Taproot supports Schnorr signatures over the secp256k1 curve. A sufficiently capable fault-tolerant quantum computer running Shor's algorithm could theoretically derive private keys from exposed public keys. Mining, by contrast, relies on SHA-256 hashing. Quantum attacks on hash functions involve different computational assumptions and should not be conflated with signature forgery.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>The government advisory does not establish that an attacker has compromised a Bitcoin private key using AI or quantum computing. Public evidence of a working attack at the relevant cryptographic scale would be required to establish such a claim. Our <a href="https://bitcoinversus.tech/2026/10/24/chamath-bitcoin-hacked-go-to-zero-ai-quantum-assessment-2026/">assessment of earlier quantum-security predictions</a> distinguishes hypothetical risks from demonstrated attacks.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Developers are preparing possible upgrades</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The Bitcoin Improvement Proposal repository contains <a href="https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki">BIP-360</a>, a draft for Pay-to-Merkle-Root outputs that removes Taproot's public-key spending path. The proposed output reduces long-term public-key exposure but does not independently implement a post-quantum signature algorithm. <a href="https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki">BIP-361</a> discusses a phased migration away from legacy signature schemes following introduction of a suitable post-quantum output type. Neither draft establishes a completed mainnet migration.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>NIST has already standardized two post-quantum digital signature schemes under <a href="https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved">FIPS 204 and FIPS 205</a>. Adapting cryptography to Bitcoin requires separate analysis of transaction sizes, verification costs, wallet compatibility and consensus behavior. Our <a href="https://bitcoinversus.tech/2026/12/02/fireblocks-post-quantum-bitcoin-pqb-mara-slipstream-gpu-cost-december-2026/">Fireblocks post-quantum spending report</a> examines another research approach, while our <a href="https://bitcoinversus.tech/2026/11/30/praxis-witness-encryption-bitcoin-bridges-research-paper-november-2026/">Praxis cryptography analysis</a> illustrates the importance of distinguishing proposed constructions from deployed systems.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Signature size illustrates one engineering challenge. <a href="https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki">BIP-340</a> defines a 64-byte Schnorr signature, excluding any appended sighash byte. <a href="https://doi.org/10.6028/NIST.FIPS.204">NIST FIPS 204, Table 2</a>, lists ML-DSA signatures of 2,420, 3,309 and 4,627 bytes, depending on the parameter set. Those are raw signature lengths, not full transaction sizes or a comparison at identical security levels. Bitcoin has not adopted ML-DSA as a consensus signature scheme. The following chart compares the specified lengths:</p><!-- /wp:paragraph -->

<!-- wp:image {"id":40194,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/bitcoin-post-quantum-signature-size-comparison.png" alt="Raw signature lengths: BIP-340 Schnorr 64 bytes, ML-DSA-44 2420 bytes, ML-DSA-65 3309 bytes, ML-DSA-87 4627 bytes." class="wp-image-40194" /><figcaption class="wp-element-caption">Sources: BIP-340; NIST FIPS 204, Table 2. Standardized raw signature sizes, not Bitcoin transaction sizes or an adopted upgrade.</figcaption></figure><!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">Preparation is not the same as protection</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Bitcoin can change its consensus rules through coordinated adoption of compatible software, but no individual executive can unilaterally impose a network upgrade. A migration would require technical review, implementation, testing, activation and mechanisms for holders to move funds safely. Existing outputs and exposed public keys introduce additional migration challenges.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Saylor's expectation is therefore an assessment of Bitcoin's adaptability rather than proof of present quantum resistance. Developer proposals demonstrate ongoing preparation, while their adoption, security assumptions and deployment timelines remain open questions. Featured artwork is conceptual.</p><!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
