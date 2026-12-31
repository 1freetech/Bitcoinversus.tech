---
title: "Hurricane Electric Expands Nairobi’s Internet Backbone With 100G Connections"
date: 2026-11-26
published: "2026-11-26T21:41:06"
modified: "2026-11-26T21:41:06"
wordpress_post_id: 35982
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/hurricane-electric-nairobi-ixafrica-nbox1-100g-ipv6-network-2026/"
featured_media_id: 35979
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Hurricane Electric announced on November 25 that it had opened a network point of presence at iXAfrica’s NBOX1 data center in Nairobi, Kenya. The new location provides customers with access to the company’s international IPv4 and IPv6 backbone through Ethernet interfaces rated at 1, 10 or 100 gigabits per second. It is the operator’s second Nairobi location, third in Kenya and thirteenth in Africa, according to its <a href="https://newswire.telecomramblings.com/2026/11/hurricane-electric-expands-global-network-with-new-point-of-presence-at-ixafrica-nbox1-in-nairobi/">announcement</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_Hq1jVDPxes?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">iXAfrica Data Centre campus video tour, published in 2023. Facility background, not footage of the November 2026 router installation.</figcaption></figure>



<h2 class="wp-block-heading">What a point of presence actually does</h2>



<p class="wp-block-paragraph">A point of presence, or PoP, is a physical location where a network operator makes connectivity services available. Inside a carrier-neutral facility, a customer may arrange a fiber cross-connect between its own equipment and a provider’s network interface. The connection can carry traffic toward other networks through an agreed transit or interconnection arrangement. A PoP is not necessarily an Internet exchange, which provides shared infrastructure through which multiple independent networks can interconnect.</p>



<p class="wp-block-paragraph">At the highest advertised port rate, 100 Gb/s corresponds to 12.5 gigabytes per second before protocol overhead. A theoretical 1-terabyte transfer would require about 80 seconds at that rate. Real transfers depend on congestion, transport behavior, remote system capacity and the purchased service. A 100G port does not establish how much backbone capacity the operator has installed at the site. Our <a href="https://bitcoinversus.tech/2026/11/01/optical-transceivers-complete-guide-sfp-qsfp-fiber-links-800g/">optical transceiver guide</a> explains the distinction between physical interfaces and usable network throughput.</p>



<h2 class="wp-block-heading">Routing across independent networks</h2>



<p class="wp-block-paragraph">The Border Gateway Protocol (BGP) allows autonomous networks to exchange reachability information. Operators apply routing policies to decide which paths to advertise and accept, rather than simply choosing the geographically shortest path. Hurricane Electric reports more than 40,000 BGP sessions, connectivity to over 10,500 networks and participation in more than 320 exchange locations globally. Those are company-wide figures, not statistics for the new Nairobi site. Its <a href="https://pop.he.net/?city=Nairobi">public PoP directory</a> lists both Nairobi locations.</p>



<p class="wp-block-paragraph">A second local access point can create additional routing and provisioning options, but resilience depends on independent physical fiber routes, power supplies and upstream infrastructure. Two network circuits sharing the same conduit can still fail together. Route-origin validation is another consideration, as explained in our <a href="https://bitcoinversus.tech/2026/11/21/osntc-051-rpki-bgp-route-origin-validation-roa-vrp-troubleshooting/">RPKI engineering lesson</a>.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="642" height="771" data-attachment-id="35980" data-permalink="https://bitcoinversus.tech/ixafrica-nbox1-campus-official-photo/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?fit=642%2C771&amp;ssl=1" data-orig-size="642,771" data-comments-opened="1" data-image-title="iXAfrica Nairobi NBOX1 official facility photograph" data-image-description="" data-image-caption="&lt;p&gt;Credit: iXAfrica campus specifications page.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?fit=642%2C771&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?resize=642%2C771&#038;ssl=1" alt="Exterior of the iXAfrica Nairobi NBOX1 facility" class="wp-image-35980" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?w=642&amp;ssl=1 642w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?resize=104%2C125&amp;ssl=1 104w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ixafrica-nbox1-campus-official-photo.webp?resize=250%2C300&amp;ssl=1 250w" sizes="auto, (max-width: 642px) 100vw, 642px" /><figcaption class="wp-element-caption">Source: iXAfrica campus specifications page. Exterior photograph; not an image of Hurricane Electric’s equipment.</figcaption></figure>



<h2 class="wp-block-heading">Why Nairobi is an important interconnection location</h2>



<p class="wp-block-paragraph">Kenya’s coastal subsea cable connections and terrestrial fiber routes create a gateway for regional and international traffic. The <a href="https://ixafrica.co.ke/campus-specs/">NBOX1 campus specifications</a> list 4.5 MW for the first IT phase and 18 MW for the second, totaling 22.5 MW at full development. The operator’s homepage separately reports 2.25 MW ready in the first phase. These are facility power figures and must not be confused with network bandwidth.</p>



<p class="wp-block-paragraph">The deployment adds a connectivity option for local cloud providers, enterprises and telecommunications companies without requiring a new hyperscale campus. Related developments include <a href="https://bitcoinversus.tech/2026/11/26/oasis-ipronics-programmable-dark-fiber-optical-switching-portugal-2026/">programmable dark fiber in Portugal</a> and <a href="https://bitcoinversus.tech/2026/11/25/1finity-n100-800g-optical-nic-100km-ai-data-centers-2026/">800G optical interfaces for distributed computing</a>. Hurricane Electric has not disclosed the Nairobi installation’s aggregate capacity, measured latency improvements or customer traffic volumes. Those metrics would help assess the network expansion’s practical impact.</p>



<p class="wp-block-paragraph">Cover credit: iXAfrica / Future-tech, official campus design rendering. The artwork is not a photograph of the new PoP.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
