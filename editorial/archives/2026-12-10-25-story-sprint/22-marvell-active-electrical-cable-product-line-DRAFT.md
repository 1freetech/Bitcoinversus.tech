---
title: "Marvell Samples Active Electrical Cables With Up to 12-Meter Reach at 800 Gbps"
date: 2026-12-10
category_id: 9
status: draft
seo_description: "Marvell's December 8 active electrical cable launch extends copper connectivity options for AI racks, with commercial availability expected in 2027."
---

Marvell introduced a branded active electrical cable product line on December 8, targeting short-distance connections within and between AI computing racks. The company reports maximum distances of 12 meters at 800 gigabits per second and nine meters at 1.6 terabits per second when an optional link-extension feature is used. Samples are available, with general availability planned for the first quarter of 2027.

The launch moves beyond earlier development of high-speed signal-processing components toward complete cable assemblies. That distinction matters to infrastructure operators, who must qualify the entire connection rather than simply select a semiconductor capable of transmitting at a particular speed.

## Why copper has a distance limit

A direct attach cable connects equipment through copper conductors. A passive cable contains no active signal-conditioning electronics in the data path. It is relatively simple, but electrical losses and distortion increase with distance and signaling frequency.

Attenuation is the reduction in signal strength as it travels through a medium. At high data rates, different frequency components can experience different losses, making the received waveform harder to interpret. Reflections from impedance discontinuities and interference between conductors can further reduce the available signal margin.

An active electrical cable integrates electronics that help compensate for these effects. A digital signal processor, or DSP, can apply mathematical operations to recover information from a distorted waveform. Equalization adjusts the response of a communication channel to compensate for particular forms of signal degradation.

## What the advertised reach means

Without the optional extension, Marvell specifies nine meters at 800 Gbps and six meters at 1.6 Tbps using 25 American Wire Gauge conductors. The optional configuration increases those limits to 12 and nine meters respectively, according to the company. These figures describe particular cable configurations, not every possible combination of endpoints.

American Wire Gauge is a system for identifying conductor sizes; a higher gauge number corresponds to a smaller conductor diameter. Thinner cables can simplify routing in crowded racks, although the complete assembly's power consumption, bend limitations and thermal behavior must also be considered.

Optical connections remain another option. They can support longer distances, but require optical conversion equipment and have different cost, power and maintenance characteristics. Choosing between copper and fiber depends on the physical layout and the requirements of each link.

## Qualification before scale

Marvell says its assemblies are tuned for specific customer environments. That approach recognizes that transmitter, receiver and firmware behavior can affect interoperability even when interfaces share a nominal data rate.

A deployment engineer should validate link establishment, sustained traffic, error counters, operating temperatures and compatibility with the intended switch and adapter firmware. Advertised reach does not by itself establish acceptable error performance under production conditions.

The December product announcement expands the available design choices for dense computing infrastructure. Its practical value will depend on measured reliability, total energy consumption and installation performance across actual deployments, rather than maximum distance alone.

## Related technical reading

[OIF’s 224G copper interface specifications](https://bitcoinversus.tech/2026/11/29/oif-cei-6-0-224g-pam4-medium-long-reach-november-2026/) · [Credo’s optical cable approach](https://bitcoinversus.tech/2026/10/13/credo-1-6t-zeroflap-light-cable-ai-links/) · [800G optical engine tapeouts](https://bitcoinversus.tech/2026/12/05/ayar-mediatek-tsmc-coupe-optical-engine-tapeout-200g-wavelength-december-2026/) · [Bandwidth and latency explained](https://bitcoinversus.tech/2026/11/29/bandwidth-delay-product-tcp-window-100gbps-rtt-network-throughput-explained/).

*Source: [Primary announcement or technical report](https://www.marvell.com/company/newsroom/marvell-introduces-industry-leading-active-electrical-cable-product-line.html), 2026-12-08.*
