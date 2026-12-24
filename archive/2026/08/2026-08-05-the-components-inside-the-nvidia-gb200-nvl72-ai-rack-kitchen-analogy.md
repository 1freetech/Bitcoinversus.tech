---
post_id: 17139
title: "The Components Inside the NVIDIA GB200 NVL72 AI Rack (Kitchen Analogy)"
published: "2026-08-05T07:00:00"
modified: "2026-12-15T10:13:19"
canonical_url: "https://bitcoinversus.tech/2026/08/05/the-components-inside-the-nvidia-gb200-nvl72-ai-rack-kitchen-analogy/"
status: publish
categories: [2509703,6,27318186]
featured_media: 17141
---


<p class="wp-block-paragraph">NVIDIA’s GB200 NVL72 combines CPUs, GPUs, memory, storage, networking, power, and compute boards into one rack-scale AI platform. The infographic presents these systems as separate layers for clarity, although the real hardware is organized across 18 compute trays and additional support modules.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Hs2yXBlEIWs?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h3 class="wp-block-heading">CPU — The Head Chef</h3>



<p class="wp-block-paragraph">The <a href="https://bitcoinversus.tech/2025/03/07/cpu-architecture-and-microarchitecture-explained/">central processing unit</a>, or CPU, manages general-purpose computing tasks and coordinates the work performed by the rest of the system. It runs the <a href="https://bitcoinversus.tech/2025/01/21/bios-basic-input-output-system-overview/">operating system</a>, prepares workloads, manages system processes, and directs data toward the GPUs and networking devices.</p>



<p class="wp-block-paragraph">A GB200 NVL72 contains 36 NVIDIA Grace CPUs, with two Grace CPUs installed in each compute tray. Each Grace CPU is connected to two Blackwell GPUs through NVIDIA’s NVLink-C2C interface, creating a tightly integrated Grace Blackwell Superchip.</p>



<h3 class="wp-block-heading">GPU x72 — The Line Cooks</h3>



<p class="wp-block-paragraph">A graphics processing unit, or GPU, is a highly parallel processor designed to perform many mathematical operations simultaneously. In AI systems, GPUs calculate the matrix multiplications used for model training, inference, image generation, language processing, and other accelerated workloads.</p>



<p class="wp-block-paragraph">The rack contains 72 NVIDIA Blackwell GPUs, with four GPUs located in each of its 18 compute trays. Nine NVLink switch trays connect the GPUs into one large 72-GPU communication domain, allowing them to cooperate on models that may be too large or computationally demanding for a single processor.</p>



<h3 class="wp-block-heading">HBM — The Countertop</h3>



<p class="wp-block-paragraph">High-bandwidth memory, or HBM, is extremely fast memory positioned close to the GPUs. It temporarily holds model parameters, input data, activations, attention data, and intermediate calculations so the GPUs can access them without repeatedly waiting for slower storage.</p>



<p class="wp-block-paragraph">The GB200 NVL72 provides approximately 13.4 terabytes of HBM3E with an aggregate memory bandwidth of 576 terabytes per second. Unlike the separate shelf shown in the infographic, HBM is integrated closely with the GPU packages rather than installed as a traditional rack-level memory bank.</p>



<h3 class="wp-block-heading">SSD — The Pantry</h3>



<p class="wp-block-paragraph">A <a href="https://bitcoinversus.tech/2025/09/06/ssd-vs-hdd-explained-2/">solid-state drive</a>, or <a href="https://bitcoinversus.tech/tag/ssd-installation/">SSD</a>, provides persistent local storage for the system. It can hold operating-system files, software, cached datasets, model checkpoints, temporary training data, and other information that must remain available after the system is restarted.</p>



<p class="wp-block-paragraph">Each GB200 compute tray includes four 3.84-terabyte E1.S NVMe drives for local data caching and one 1.92-terabyte M.2 NVMe boot drive. The local NVMe storage can stage or cache frequently used data, reducing the need to retrieve the same information repeatedly from remote storage systems.</p>



<h3 class="wp-block-heading">NIC — The Waiter</h3>



<p class="wp-block-paragraph">A <a href="https://bitcoinversus.tech/2025/04/08/network-interface-card-nic/">network interface card</a>, or NIC, connects the compute tray to other servers, storage systems, management networks, and larger AI clusters. Its role is to move data into and out of the rack quickly enough that the GPUs remain supplied with work rather than sitting idle while waiting for information.</p>



<p class="wp-block-paragraph">Each compute tray includes four NVIDIA ConnectX-7 single-port 400-gigabit NICs for the primary cluster network. It also includes two NVIDIA BlueField-3 data-processing units that support storage and management networking through InfiniBand or Ethernet connections.</p>



<h3 class="wp-block-heading">PSU — The Power Source</h3>



<p class="wp-block-paragraph">A <a href="https://bitcoinversus.tech/2025/04/09/power-supply-types-ratings-and-features/">power supply unit</a>, or PSU, converts incoming electrical power into the controlled direct-current power required by <a href="https://bitcoinversus.tech/2026/03/31/cache-memory-in-modern-computing/">processors</a>, memory, networking equipment, fans, storage devices, and control electronics. Multiple power supplies are used so the rack can continue operating when an individual unit or power path requires maintenance.</p>



<p class="wp-block-paragraph">The GB200 rack uses eight power shelves containing six air-cooled 5.5-kilowatt PSUs per shelf. These shelves convert incoming AC electricity into approximately 50–51 volts DC and distribute it through a rack-level bus bar, while redundant power arrangements help improve system availability.</p>



<h3 class="wp-block-heading">Motherboard — The Kitchen Floor</h3>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2025/03/30/motherboard-overview/">The motherboard</a> is the primary circuit board that electrically and mechanically connects processors, memory interfaces, networking devices, storage controllers, management electronics, and other components. It distributes data signals, control signals, and electrical power between the devices mounted on or connected to it.</p>



<p class="wp-block-paragraph">In the GB200 NVL72, “compute board” is a more accurate term than one single rack-wide motherboard. </p>



<p class="wp-block-paragraph">The compute boards are installed inside the 18 compute trays and carry the Grace Blackwell processing hardware and the high-speed interfaces needed to connect each tray to storage, networking, cooling, power, and the NVLink system.</p>



<h3 class="wp-block-heading">Important Supporting Systems</h3>



<p class="wp-block-paragraph">The rack also depends on NVLink switch trays, liquid-cooling manifolds, cold plates, copper cable cartridges, management switches, fans, power bus bars, and leak-detection equipment. These systems are not simple accessories: they allow the <a href="https://bitcoinversus.tech/2026/07/27/nvidia-vs-amd-battle-for-ai-infrastructure-leadership/">72 GPUs</a> to communicate, receive power, remain within safe operating temperatures, and function as one rack-scale AI computer.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a> <strong><em><sup>Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</sup></em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
