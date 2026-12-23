---
post_id: 11536
title: "Logical Volume Management | Linux OS"
published: "2025-05-16T09:00:00"
modified: "2025-03-30T00:13:33"
canonical_url: "https://bitcoinversus.tech/2025/05/16/logical-volume-management-linux-os/"
status: publish
categories: [34922710,2509703,27318186]
featured_media: 11547
---


<p class="wp-block-paragraph" style="text-transform:none">To set up logical volume management in Linux, the first step is creating a <strong>physical volume (PV)</strong>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/MeltFN-bXrQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph" style="text-transform:none">A physical volume is typically a disk partition (like <code>/dev/sdb1</code>) that is initialized for use by the Logical Volume Manager. </p>



<p class="wp-block-paragraph" style="text-transform:none">This is done using the <code>pvcreate</code> command, which prepares the partition to be added into a volume group. </p>



<p class="wp-block-paragraph" style="text-transform:none">After initializing the PV, you can verify it with <code>pvdisplay</code> to ensure the system recognizes it as an LVM-compatible storage unit. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/N0FHlYX0fyc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph" style="text-transform:none">The physical volume serves as the foundational layer for creating flexible and scalable storage setups.</p>



<p class="wp-block-paragraph" style="text-transform:none">Once a physical volume is prepared, the next step is to create a <strong>volume group (VG)</strong>. </p>



<p class="wp-block-paragraph" style="text-transform:none">A volume group is a storage pool made from one or more physical volumes. </p>



<p class="wp-block-paragraph" style="text-transform:none">Using the command <code>vgcreate my_vg /dev/sdb1</code>, a volume group named <code>my_vg</code> is created using the initialized physical volume. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/JlWiNnuMm_4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph" style="text-transform:none">Volume groups can be expanded later by adding more physical volumes with <code>vgextend</code>, which allows the storage pool to grow dynamically. </p>



<p class="wp-block-paragraph" style="text-transform:none">This abstraction enables system administrators to manage storage more flexibly, especially in environments where disk usage fluctuates or evolves over time.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/akLeofI5lHE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph" style="text-transform:none">With a volume group in place, a <strong>logical volume (LV)</strong> can now be created. Logical volumes are the usable partitions carved from the space within a volume group. </p>



<p class="wp-block-paragraph" style="text-transform:none">The command <code>lvcreate -L 10G -n my_lv my_vg</code> creates a 10GB logical volume named <code>my_lv</code> from the <code>my_vg</code> volume group. </p>



<p class="wp-block-paragraph" style="text-transform:none">Logical volumes can be formatted using file systems like <code>ext4</code> or <code>xfs</code>, then mounted and used like traditional partitions. </p>



<p class="wp-block-paragraph" style="text-transform:none">Their size can be expanded or reduced as needed, making them ideal for systems requiring flexible storage management.</p>



<p class="has-small-font-size wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="has-small-font-size wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="has-small-font-size wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

