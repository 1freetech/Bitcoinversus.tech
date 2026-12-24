---
post_id: 15899
title: "Source‑series resistance (Rₛ) and Drain‑series resistance (Rᴅ)"
published: "2026-03-02T04:38:08"
modified: "2025-12-07T00:48:29"
canonical_url: "https://bitcoinversus.tech/2026/03/02/source-series-resistance-r%e2%82%9b-and-drain-series-resistance-r%e1%b4%85/"
status: publish
categories: [233999,1212,284207,27318186]
featured_media: 15905
---


<p class="wp-block-paragraph">The source‑series resistance (<em>R</em>ₛ) and drain‑series resistance (<em>R</em>ᴅ) are the parasitic resistances that appear in series with the source and drain terminals of a MOSFET. </p>



<p class="wp-block-paragraph">They arise from the silicon substrate, metallization layers, and package leads that connect the internal transistor to the external pins. </p>



<p class="wp-block-paragraph">When the device is turned on, the total on‑resistance (<em>R</em>ₒₙ) measured between drain and source consists of three components: the intrinsic channel resistance (<em>R</em>ᴅₛ(on)), plus <em>R</em>ₛ and <em>R</em>ᴅ. </p>



<p class="wp-block-paragraph">Accurately determining <em>R</em>ₛ and <em>R</em>ᴅ is important for predicting voltage drops, calculating power dissipation, and creating realistic circuit simulations.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/UdQHFeLSCOo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><br>When a MOSFET conducts, the current does not travel through a perfect <a href="https://bitcoinversus.tech/tag/conductor/">conductor</a>; instead, it encounters small but measurable resistances associated with the source and drain connections. These parasitic elements—known as the source‑series resistance (<em>R</em>ₛ) and the drain‑series resistance (<em>R</em>ᴅ)—are introduced by the silicon substrate, the metal interconnects, and the external package leads that link the transistor’s internal structure to its pins. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/5u9tpFAu89o?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">In practice, the total on‑resistance (<em>R</em>ₒₙ) observed across the drain‑source terminals is the sum of three contributions: the intrinsic channel resistance (<em>R</em>ᴅₛ(on)), which is governed by the gate bias and device geometry, plus the two series resistances <em>R</em>ₛ and <em>R</em>ᴅ. </p>



<p class="wp-block-paragraph">Determining these series resistances typically involves biasing the MOSFET fully on, applying a known current, measuring the resulting <a href="https://bitcoinversus.tech/tag/voltage/">voltage</a> drop, and subtracting the datasheet‑specified <em>R</em>ᴅₛ(on) from the measured total. The remaining value represents the combined source‑and‑drain resistance, which can be split into individual <em>R</em>ₛ and <em>R</em>ᴅ values by assuming symmetry, swapping source and drain in a second measurement, or using a four‑wire (Kelvin) technique. </p>



<p class="wp-block-paragraph">Knowing <em>R</em>ₛ and <em>R</em>ᴅ enables designers to accurately predict voltage losses, compute power dissipation, and build precise simulation models, ultimately leading to more reliable and efficient electronic designs.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True.&nbsp;</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>If you would like to support to help further secure the integrity of our research initiatives, please donate here: bc1qrved9tfquym6u3age7xhmnkjs2lq8j9aulperagkuhtuk5w5c35ssfpge8</sup></em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
