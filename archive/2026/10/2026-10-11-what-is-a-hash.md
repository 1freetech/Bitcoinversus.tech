---
title: "What Is a Hash?"
date: 2026-10-11
published: "2026-10-11T16:46:16"
modified: "2026-10-11T16:46:16"
wordpress_post_id: 23662
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/what-is-a-hash/"
featured_media_id: 23658
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>A hash is a fixed-size digital fingerprint produced from data. Give a cryptographic hash function some input—a word, a file, a transaction, or a Bitcoin block header—and it transforms that input into a seemingly random output. The same input always produces the same hash, but changing even one small part of the input produces a dramatically different result.</strong></p>



<p class="wp-block-paragraph">Bitcoin depends on hashes everywhere. Transactions are identified with hashes. Blocks are linked using hashes. Merkle trees compress thousands of transaction identifiers into a single root. And Bitcoin miners perform enormous numbers of hash calculations while searching for a block header whose hash falls below the network’s target.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/b4b8ktEV4Bg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Computerphile explains the basic properties of cryptographic hash functions and why small changes to input data produce completely different outputs.</em></figcaption></figure>



<h2 class="wp-block-heading">A hash turns data into a fixed-size result</h2>



<p class="wp-block-paragraph">A cryptographic hash function accepts data of almost any practical size and produces an output with a fixed length. Bitcoin uses SHA-256 extensively. SHA-256 produces a 256-bit result, commonly displayed as 64 hexadecimal characters.</p>



<p class="wp-block-paragraph">The <a href="https://csrc.nist.gov/pubs/fips/180-4/upd1/final">NIST Secure Hash Standard</a> defines SHA-256 as one of the standardized secure hash algorithms. NIST describes hash outputs as message digests that can be used to detect whether data has changed.</p>



<p class="wp-block-paragraph">The input can be short or huge. SHA-256 still returns a 256-bit digest. That fixed output size is one reason hashes are useful as compact identifiers.</p>



<h2 class="wp-block-heading">One tiny change gives a completely different hash</h2>



<p class="wp-block-paragraph">Consider two inputs that differ only by one capital letter. A single SHA-256 calculation of <strong>Bitcoin</strong> produces <strong>b4056df6691f8dc72e56302ddad345d65fead3ead9299609a826e2344eb63aa4</strong>.</p>



<p class="wp-block-paragraph">Change the first letter to lowercase—<strong>bitcoin</strong>—and the SHA-256 output becomes <strong>6b88c087247aa2f07ee1c5956b8e1a9f4c7f892a70e324f1bb3d161e05ca107b</strong>.</p>



<p class="wp-block-paragraph">The outputs do not look slightly different. They look unrelated. This behavior is commonly called the avalanche effect: a small change in the input produces a large, unpredictable change in the digest.</p>



<h2 class="wp-block-heading">A hash is not encryption</h2>



<p class="wp-block-paragraph">Encryption is designed so authorized users can reverse the operation with a key and recover the original data. A cryptographic hash function is designed to be one-way. You can easily calculate the hash of known data, but the hash itself is not meant to provide a practical method for reconstructing the original input.</p>



<p class="wp-block-paragraph">That does not mean hashes are mathematically unique. A finite 256-bit output space means collisions must theoretically exist because there are more possible inputs than outputs. The security goal is that finding a useful collision or reversing a strong hash is computationally infeasible.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="1024" data-attachment-id="23660" data-permalink="https://bitcoinversus.tech/makerldate2017-9-14ver5lenskan03actkan02e-y/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?fit=2847%2C2848&amp;ssl=1" data-orig-size="2847,2848" data-comments-opened="1" data-image-meta="{&quot;aperture&quot;:&quot;1.8&quot;,&quot;camera&quot;:&quot;Pixel 2&quot;,&quot;caption&quot;:&quot;Maker:L,Date:2017-9-14,Ver:5,Lens:Kan03,Act:Kan02,E-Y&quot;,&quot;created_timestamp&quot;:&quot;1529853534&quot;,&quot;focal_length&quot;:&quot;4.442&quot;,&quot;iso&quot;:&quot;400&quot;,&quot;shutter_speed&quot;:&quot;0.049969&quot;,&quot;title&quot;:&quot;Maker:L,Date:2017-9-14,Ver:5,Lens:Kan03,Act:Kan02,E-Y&quot;,&quot;latitude&quot;:&quot;32.785458333333&quot;,&quot;longitude&quot;:&quot;-96.773238888889&quot;}" data-image-title="Antminer S9 SHA-256 ASIC Miner" data-image-description="&lt;p&gt;Antminer ASIC Miner photo by Steve Rainwater, June 24, 2018, via Wikimedia Commons under CC BY-SA 2.0.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;An Antminer S9 performs SHA-256 hashing with dedicated ASIC chips. Photo: Steve Rainwater/Wikimedia Commons, CC BY-SA 2.0.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?fit=1024%2C1024&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=1024%2C1024&#038;ssl=1" alt="A Bitmain Antminer S9 Bitcoin ASIC miner with exposed hashboards and cooling fans." class="wp-image-23660" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?w=2847&amp;ssl=1 2847w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=125%2C125&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=300%2C300&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=768%2C768&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=1024%2C1024&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=1536%2C1536&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=2048%2C2048&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=1200%2C1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=800%2C800&amp;ssl=1 800w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=600%2C600&amp;ssl=1 600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=400%2C400&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=200%2C200&amp;ssl=1 200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/antminer-s9-sha256-asic.jpg?resize=1320%2C1320&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>An Antminer S9 performs SHA-256 hashing with dedicated ASIC chips. Photo: Steve Rainwater/Wikimedia Commons, CC BY-SA 2.0.</em></figcaption></figure>



<h2 class="wp-block-heading">Bitcoin uses SHA-256 twice for proof of work</h2>



<p class="wp-block-paragraph">Bitcoin mining does not simply hash the word “Bitcoin.” Miners work with an 80-byte block header containing the block version, previous block hash, Merkle root, timestamp, encoded target, and nonce.</p>



<p class="wp-block-paragraph">The <a href="https://developer.bitcoin.org/reference/block_chain.html">Bitcoin developer reference</a> specifies that the serialized block header is hashed as part of proof of work and that block-header hashes use SHA256(SHA256()). In other words, the header is passed through SHA-256 twice.</p>



<p class="wp-block-paragraph">The resulting 256-bit number must be less than or equal to the current network target. If it is too high, the miner changes data that affects the header and tries again.</p>



<h2 class="wp-block-heading">What miners are actually doing</h2>



<p class="wp-block-paragraph">A Bitcoin ASIC is essentially an extremely specialized machine built to calculate SHA-256 hashes at extraordinary speed. It receives candidate block-header work and repeatedly changes values to generate new hash outputs.</p>



<p class="wp-block-paragraph">The most familiar changing field is the nonce. But a modern miner can exhaust the 32-bit nonce range quickly, so mining software also changes extra-nonce data in the coinbase transaction. That changes the Merkle root, which changes the block header and gives the ASIC an entirely new search space.</p>



<p class="wp-block-paragraph">This is the physical meaning behind the SHA-256 mining hardware we covered in <a href="https://bitcoinversus.tech/2024/11/18/sha-256-and-scrypt-algorithms-drive-asic-mining-profits-in-bitcoin-bull-market/">our 2024 look at SHA-256 and Scrypt ASIC mining</a>. The ASIC is not solving a traditional equation step by step. It is testing vast numbers of candidate hashes until one happens to satisfy the target.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/qcuc3rgwZAE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Computerphile connects hashes, Merkle trees, blocks, and distributed consensus in a broader explanation of Bitcoin’s blockchain structure.</em></figcaption></figure>



<h2 class="wp-block-heading">Hash vs. hashrate</h2>



<p class="wp-block-paragraph">A <strong>hash</strong> is one output from the hash function. <strong>Hashrate</strong> describes how many hash attempts a miner or network can perform per second.</p>



<ul class="wp-block-list"><li><strong>1 H/s:</strong> one hash per second.</li><li><strong>1 kH/s:</strong> one thousand hashes per second.</li><li><strong>1 MH/s:</strong> one million hashes per second.</li><li><strong>1 GH/s:</strong> one billion hashes per second.</li><li><strong>1 TH/s:</strong> one trillion hashes per second.</li><li><strong>1 PH/s:</strong> one quadrillion hashes per second.</li><li><strong>1 EH/s:</strong> one quintillion hashes per second.</li></ul>



<p class="wp-block-paragraph">So a 200 TH/s Bitcoin miner is capable of roughly 200 trillion SHA-256 hash attempts per second under its rated conditions. Our <a href="https://bitcoinversus.tech/2024/09/21/bitmains-new-s21e-xp-hyd-3u-will-be-the-first-bitcoin-miner-capable-of-1-ph-s/">2024 coverage of petahash-scale ASIC hardware</a> showed how far individual machine throughput had progressed beyond the terahash era.</p>



<h2 class="wp-block-heading">More hashes mean more chances—not a smarter guess</h2>



<p class="wp-block-paragraph">Mining hardware does not know which nonce will produce a winning hash. Each valid attempt is effectively another draw from the possible SHA-256 output space. More hashrate simply gives a miner more attempts per second and therefore a larger statistical share of the network’s block-finding probability.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">LATEST: ⚡ A solo Bitcoin miner earned a $200,000 block reward after spending just $75 to rent 1 petahash per second of computing power, successfully mining block 938092 using CKPool. <a href="https://t.co/Rc7o7pioVA">pic.twitter.com/Rc7o7pioVA</a></p>&mdash; CoinMarketCap (@CoinMarketCap) <a href="https://x.com/CoinMarketCap/status/2026635059642450086?ref_src=twsrc%5Etfw">February 25, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A 2026 CKPool solo block illustrates the probabilistic nature of hashing: rented hashrate supplied more attempts, but the successful block still depended on one candidate hash landing below the network target.</em></figcaption></figure>



<p class="wp-block-paragraph">This is also why overclocking raises hashrate: the chips perform more work per unit of time. In our <a href="https://bitcoinversus.tech/2025/02/20/bitaxe-overclock-increases-hashrate-by-35-reduces-energy-consumption-by-24-mining-engineer-report/">2025 Bitaxe overclocking test</a>, changing operating conditions increased the miner’s measured hash throughput. The underlying job remained the same—calculate candidate hashes faster.</p>



<h2 class="wp-block-heading">Difficulty decides how rare a winning hash must be</h2>



<p class="wp-block-paragraph">A miner does not win merely by producing a hash. Every ASIC produces hashes constantly. A block is valid only when its header hash is numerically at or below the network target.</p>



<p class="wp-block-paragraph">When Bitcoin’s mining difficulty rises, the target effectively becomes harder to hit. More attempts are expected before the network finds a successful result. When difficulty falls, the acceptable target becomes easier. Bitcoin adjusts this difficulty every 2,016 blocks to keep average block production near 10 minutes.</p>



<h2 class="wp-block-heading">Hashes link Bitcoin’s history together</h2>



<p class="wp-block-paragraph">Every Bitcoin block header contains the hash of the previous block header. That means changing an older block changes its hash, which causes the next block’s stored previous-block hash to stop matching.</p>



<p class="wp-block-paragraph">The chain therefore behaves like linked cryptographic fingerprints. Rewriting old history is not as simple as editing a database row. The attacker would have to recreate valid proof of work from the altered block forward and catch the honest chain.</p>



<h2 class="wp-block-heading">The easiest way to remember it</h2>



<p class="wp-block-paragraph"><strong>A hash is a digital fingerprint. Hashrate is how fast a miner can generate fingerprints. Mining difficulty controls how rare the acceptable fingerprint must be.</strong></p>



<p class="wp-block-paragraph">Bitcoin takes those three ideas and turns them into proof of work. ASICs generate enormous numbers of hashes. The network sets a target. Eventually one miner produces a block-header hash below that target, broadcasts the block, and the process starts again.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> The two text examples in this article show one SHA-256 operation to demonstrate how a hash changes with its input. Bitcoin proof of work applies SHA-256 twice to the serialized block header. “Hashrate” is an estimate of computational throughput and should not be confused with the hash output itself.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for Bitcoin mining, ASIC hardware, firmware, networking, semiconductors, energy, and open-source infrastructure coverage.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology reporting:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology news and education for informational purposes only.</em></p>
