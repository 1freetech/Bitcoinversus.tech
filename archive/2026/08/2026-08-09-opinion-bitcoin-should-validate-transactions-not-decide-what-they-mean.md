---
post_id: 17456
title: "Opinion: Bitcoin Should Validate Transactions, Not Decide What They Mean"
published: "2026-08-09T01:19:32"
modified: "2026-09-10T21:32:38"
canonical_url: "https://bitcoinversus.tech/2026/08/09/opinion-bitcoin-should-validate-transactions-not-decide-what-they-mean/"
status: publish
categories: [57414501,27318186]
featured_media: 17462
---


<p class="wp-block-paragraph">The debate surrounding <strong>BIP-110, Bitcoin Ordinals, inscriptions, and arbitrary blockchain data</strong> is becoming increasingly philosophical. BIP-110 proposes a temporary consensus-level soft fork that would restrict several methods of embedding large amounts of data into Bitcoin transactions. The proposal specifically argues that Bitcoin should remain focused on its primary purpose as permissionless money rather than becoming a general-purpose data-storage network.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">With only 2.6% miner signaling, BIP-110 has failed to earn broad miner support. At block 961,632, its nodes will reject non-signaling blocks. BIP-110 will then stall or fork into irrelevance while Bitcoin continues normally. Bitcoin is working as designed.</p>&mdash; Michael Saylor (@saylor) <a href="https://x.com/saylor/status/2086057411056447861?ref_src=twsrc%5Etfw">August 8, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">I understand that argument, but I am not convinced Bitcoin needs to care so much about what users <em>interpret</em> a transaction to represent.</p>



<p class="wp-block-paragraph">Consider a simple example. Someone sends another person <strong>$100 worth of Bitcoin</strong>. From the recipient&#8217;s perspective, what matters is that the transaction is valid, the sender controlled the inputs, the BTC was not double-spent, the outputs are mathematically correct, and the transaction was accepted into the Bitcoin blockchain.</p>



<p class="wp-block-paragraph">Whether some external protocol describes one of those satoshis as an <strong>Ordinal, inscription, token, collectible, or something else entirely does not fundamentally change the bitcoin being transferred</strong>.</p>



<p class="wp-block-paragraph">Bitcoin does not maintain separate categories such as “Ordinal Bitcoin” and “regular Bitcoin.” At the consensus level, Bitcoin nodes validate transactions, scripts, signatures, inputs, outputs, and UTXOs. Ordinals and similar systems add an additional layer of interpretation on top of that same blockchain.</p>



<h2 class="wp-block-heading">The Difference Between Bitcoin and the Protocol Built on Top</h2>



<p class="wp-block-paragraph">This distinction is important.</p>



<p class="wp-block-paragraph">A Bitcoin wallet may simply see:</p>



<p class="wp-block-paragraph"><strong>Input → Bitcoin transaction → Output → Spendable BTC</strong></p>



<p class="wp-block-paragraph">Meanwhile, specialized Ordinals software may examine the exact same blockchain information and interpret particular satoshis or witness data differently.</p>



<p class="wp-block-paragraph">That does not necessarily mean Bitcoin itself needs to understand or endorse that interpretation.</p>



<p class="wp-block-paragraph">In other words, Bitcoin can process the transaction without knowing whether humans believe some bytes represent:</p>



<ul class="wp-block-list">
<li>an image,</li>



<li>an inscription,</li>



<li>a token,</li>



<li>a financial contract,</li>



<li>encrypted information,</li>



<li>or nothing meaningful at all.</li>
</ul>



<p class="wp-block-paragraph">That is why I tend to favor a relatively simple principle:</p>



<p class="wp-block-paragraph"><strong>If a Bitcoin transaction satisfies the network&#8217;s consensus rules and pays for the block space it consumes, Bitcoin should generally be concerned with whether the transaction is valid—not with deciding what the transaction is “supposed” to mean.</strong></p>



<h2 class="wp-block-heading">The Strongest Argument for BIP-110</h2>



<p class="wp-block-paragraph">There is, however, a legitimate technical argument on the other side.</p>



<p class="wp-block-paragraph">Bitcoin block space is finite.</p>



<p class="wp-block-paragraph">Every transaction included in the blockchain consumes bandwidth, disk space, validation resources, and ultimately some amount of infrastructure operated by Bitcoin nodes around the world. BIP-110&#8217;s authors argue that large arbitrary-data storage creates unnecessary external costs for node operators and competes with Bitcoin&#8217;s monetary transactions for scarce block space.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/GUvpIBMR234?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">BIP-110 therefore proposes limits including a <strong>256-byte ceiling on certain data pushes and witness items</strong>, restrictions on some Taproot structures, and an <strong>83-byte allowance for OP_RETURN outputs</strong>. The proposed soft fork is explicitly temporary, lasting approximately one year if activated.</p>



<p class="wp-block-paragraph">That reasoning should not simply be dismissed.</p>



<p class="wp-block-paragraph">If storing large files on Bitcoin eventually makes running a full node significantly more expensive, proponents can reasonably argue that the consequences affect everyone—even people who have no interest in Ordinals.</p>



<p class="wp-block-paragraph">There is also a legitimate question about whether Bitcoin should be optimized primarily for monetary settlement rather than becoming an expensive decentralized file-storage system.</p>



<h2 class="wp-block-heading">Where I Disagree With BIP-110</h2>



<p class="wp-block-paragraph">My concern is where Bitcoin moves from <strong>resource management</strong> into <strong>interpreting acceptable use</strong>.</p>



<p class="wp-block-paragraph">There is a major difference between saying:</p>



<p class="wp-block-paragraph"><strong>“My node does not want to relay this transaction.”</strong></p>



<p class="wp-block-paragraph">and saying:</p>



<p class="wp-block-paragraph"><strong>“Bitcoin consensus should make a block containing this transaction invalid.”</strong></p>



<p class="wp-block-paragraph">Relay policy gives individual node operators discretion.</p>



<p class="wp-block-paragraph">Consensus rules determine what Bitcoin itself considers valid.</p>



<p class="wp-block-paragraph">That distinction matters because Bitcoin Core has historically had configurable transaction-relay policies. Bitcoin Core 30, for example, increased the default <code>-datacarriersize</code> setting to effectively remove the previous restrictive OP_RETURN policy limit while continuing to allow node operators to configure their own limits. It also permitted multiple data-carrier outputs subject to the aggregate configured limit.</p>



<p class="wp-block-paragraph">BIP-110 goes much further by proposing <strong>consensus-level restrictions</strong>.</p>



<p class="wp-block-paragraph">Once Bitcoin consensus begins distinguishing between desirable and undesirable structures based partly on their perceived use, the debate becomes less about whether a transaction is technically valid and more about what Bitcoin <em>ought to be used for</em>.</p>



<p class="wp-block-paragraph">That is where I become skeptical.</p>



<h2 class="wp-block-heading">A JPEG Does Not Change the Bitcoin</h2>



<p class="wp-block-paragraph">Suppose someone sends me $100 in BTC from an output that Ordinals software associates with an inscription.</p>



<p class="wp-block-paragraph">Unless I specifically participate in the Ordinals ecosystem, that additional interpretation may be completely irrelevant to me.</p>



<p class="wp-block-paragraph">My Bitcoin wallet sees spendable bitcoin.</p>



<p class="wp-block-paragraph">The blockchain sees transaction inputs and outputs.</p>



<p class="wp-block-paragraph">Ordinals software may see something additional.</p>



<p class="wp-block-paragraph">Those three observations can coexist.</p>



<p class="wp-block-paragraph">The Bitcoin network does not necessarily need to settle which interpretation is philosophically correct.</p>



<p class="wp-block-paragraph">This is one of the characteristics that makes Bitcoin powerful: <strong>different applications can derive additional meaning from the same neutral settlement layer without requiring Bitcoin consensus itself to understand every application.</strong></p>



<h2 class="wp-block-heading">Block Space Already Has a Price</h2>



<p class="wp-block-paragraph">There is also an economic argument against aggressively policing transaction purpose.</p>



<p class="wp-block-paragraph">Bitcoin already has a mechanism for allocating scarce block space:</p>



<p class="wp-block-paragraph"><strong>transaction fees.</strong></p>



<p class="wp-block-paragraph">When demand increases, fees generally increase. Users who value confirmation more highly can offer higher fees, while miners choose transactions based largely on economic incentives and their own policies.</p>



<p class="wp-block-paragraph">From that perspective, an inscription transaction paying the appropriate market fee is purchasing block space just like another transaction.</p>



<p class="wp-block-paragraph">Critics can reasonably respond that fees do not eliminate every externality, particularly long-term storage and node-operation costs. That is true.</p>



<p class="wp-block-paragraph">But it raises an important question:</p>



<p class="wp-block-paragraph"><strong>Should Bitcoin solve those externalities with neutral technical limits, or should consensus attempt to distinguish monetary activity from non-monetary activity?</strong></p>



<p class="wp-block-paragraph">I strongly prefer the first approach whenever technically possible.</p>



<h2 class="wp-block-heading">BIP-110 Raises a Bigger Question Than Ordinals</h2>



<p class="wp-block-paragraph">Ultimately, the most important BIP-110 debate is not really about JPEGs.</p>



<p class="wp-block-paragraph">It is about <strong>what Bitcoin consensus should be responsible for deciding</strong>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/QYFDoGHKc7U?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Supporters of BIP-110 see arbitrary-data restrictions as protecting Bitcoin&#8217;s decentralization, affordability, and identity as a monetary network.</p>



<p class="wp-block-paragraph">Opponents can reasonably view the same restrictions as unnecessary consensus intervention into transactions that would otherwise satisfy Bitcoin&#8217;s technical rules and pay their required fees.</p>



<p class="wp-block-paragraph">Both arguments involve legitimate concerns.</p>



<p class="wp-block-paragraph">My position is simply that Bitcoin should remain as neutral as practical.</p>



<p class="wp-block-paragraph">If someone sends me $100 worth of valid Bitcoin, I generally do not care whether another piece of software calls one of those satoshis an Ordinal, a Rune, an inscription, or something else.</p>



<p class="wp-block-paragraph"><strong>The BTC still moved.</strong></p>



<p class="wp-block-paragraph">Bitcoin should verify the transaction.</p>



<p class="wp-block-paragraph">Miners should compete for fees.</p>



<p class="wp-block-paragraph">Node operators should retain meaningful control over their own relay policies.</p>



<p class="wp-block-paragraph">And whenever possible, the base protocol should avoid becoming an arbiter of what people are allowed to mean when they use it.</p>



<p class="wp-block-paragraph">That may ultimately be the more important principle to protect.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a> <strong><em><sup>Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</sup></em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.v</p>
