---
post_id: 17309
title: "Coldcard Wallet Hack Drains $88 Million, Bitcoin Network Remains Secure"
published: "2026-08-27T07:20:00"
modified: "2026-09-11T02:11:10"
canonical_url: "https://bitcoinversus.tech/2026/08/27/coldcard-wallet-hack-drains-88-million-bitcoin-network-remains-secure/"
status: publish
categories: [4269,27318186]
featured_media: 17314
---


<p class="wp-block-paragraph">A security failure involving Coldcard hardware wallets (not <a href="https://bitcoinversus.tech/2024/08/19/taproot-enables-multi-asset-transactions-on-bitcoins-lightning-network/">the Bitcoin network</a> itself) has reportedly exposed private keys controlling approximately 1,367 BTC, valued near $88.6 million at the time of reporting. </p>



<p class="wp-block-paragraph">Coldcard is a Bitcoin-only hardware-wallet brand manufactured by Canadian company <strong>Coinkite</strong>. </p>



<p class="wp-block-paragraph">On-chain researchers identified three suspected theft waves affecting thousands of Bitcoin addresses generated through vulnerable Coldcard devices. </p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2025/06/18/heritage-distilling-accepts-bitcoin-for-whiskey-sales/">Bitcoin’s blockchain</a>, mining network and consensus rules continued operating normally; the attackers gained access by exploiting weak wallet credentials rather than breaking <a href="https://bitcoinversus.tech/2025/04/24/can-fully-homomorphic-encryption-enhance-bitcoin-security/">Bitcoin’s cryptography</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kG6TJpeyI7c?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">The vulnerability was connected to how certain Coldcard firmware versions generated wallet seeds—the recovery phrases from which private keys are derived. </p>



<p class="wp-block-paragraph">Coinkite’s advisory says affected firmware produced less randomness, or entropy, than users should have received. </p>



<p class="wp-block-paragraph">This made some seeds easier for attackers to reconstruct through offline computation, allowing them to sign valid Bitcoin transactions without physically stealing the devices. </p>



<p class="wp-block-paragraph">Coldcard Mk2 and Mk3 wallets running versions 4.0.1 through 4.1.9 were specifically identified as vulnerable, while seeds generated on some Mk4, Mk5 and Q firmware releases were also affected unless users added sufficient private dice-roll entropy or protected the wallet with a strong, unique BIP-39 passphrase.</p>



<p class="wp-block-paragraph">The distinction matters: Bitcoin was not hacked, reversed or compromised. </p>



<p class="wp-block-paragraph">The affected wallets contained flawed or weakened keys, and possession of a valid private key gives an attacker legitimate control over the associated coins under Bitcoin’s rules. </p>



<p class="wp-block-paragraph">Coinkite has released corrected firmware, but updating a device cannot repair an old seed that was generated with vulnerable software. </p>



<p class="wp-block-paragraph">Users with potentially affected seeds must create a new seed using fixed firmware and move their Bitcoin to newly generated addresses; </p>



<p class="wp-block-paragraph">Coinkite also confirmed that its TAPSIGNER, OPENDIME and SATSCARD products use different codebases and were not affected by this particular bug.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a> <strong><em><sup>Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</sup></em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
