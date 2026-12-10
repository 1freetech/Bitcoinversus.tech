---
title: "Enphase Demonstrates 34.5 kV to 800 VDC Conversion for AI Data Centers"
date: 2026-12-10
category_id: 16
status: draft
seo_description: "Enphase reports a reduced-power 34.5 kV solid-state transformer test, a milestone beyond its earlier 13.8 kV demonstration."
---

Enphase Energy reported on December 10 that its experimental IQ solid-state transformer converted alternating current at 34.5 kilovolts to direct current at 800 volts. The test was performed at reduced power. It extends the voltage range of the company's earlier [13.8 kV laboratory demonstration](https://bitcoinversus.tech/2026/10/29/enphase-iq-solid-state-transformer-13-8kv-ac-800vdc-lab-test-2026/), but it does not establish that the system can already deliver megawatt-scale output continuously.

The milestone concerns a fundamental challenge for high-density computing: converting electricity arriving from a utility network into a form that can be distributed efficiently to computing equipment.

## Why distribute electricity at a higher voltage?

Power in a direct-current circuit is the product of voltage and current. Under an idealized one-megawatt load, an 800-volt bus carries 1,250 amperes, whereas a 54-volt bus would carry approximately 18,519 amperes. These are aggregate ideal current calculations, not recommended ratings for individual conductors.

Resistive heating increases with the square of current when resistance is held constant. Raising distribution voltage can therefore reduce the amount of conductor material or cooling required for a given load. Actual savings depend on circuit design, conductor sizing, operating conditions and conversion losses. Our [800 VDC architecture engineering lesson](https://bitcoinversus.tech/2026/11/16/osdcec-018-800-vdc-ai-data-center-power-architecture-conversion-protection-capacity-math/) explores those system boundaries.

A higher distribution voltage also introduces different insulation and protection requirements. Direct current does not naturally pass through zero every half-cycle as alternating current does. Interrupting a fault therefore requires equipment appropriate for the DC circuit and its available fault energy.

## Sharing voltage across modules

A solid-state transformer combines electronically controlled power conversion with magnetic components rather than relying exclusively on a conventional grid-frequency transformer. Enphase reported that its demonstration distributed the incoming voltage across multiple modules, each exposed to roughly 300 volts or less.

The company identifies gallium nitride switching devices, a custom control chip and high-frequency transformers as elements of its 5.5-kilowatt-rated module. Earlier reporting covered [Enphase and Infineon's GaN switch](https://bitcoinversus.tech/2026/10/27/enphase-infineon-900v-gan-bidirectional-switch-ai-power/) and the development of [domestically manufactured power modules](https://bitcoinversus.tech/2026/09/27/enphase-800-vdc-ai-power-modules-texas/).

Modularity can simplify scaling if additional units share voltage and power predictably. It also creates control challenges, including synchronization, imbalance detection and the handling of failed modules. Isolation and protection must function at the assembled system level.

## The next milestone is sustained power

Enphase expects a megawatt-scale demonstration before the end of 2026 and customer trials during 2027. Those remain forward-looking objectives.

A useful full-power evaluation would document efficiency over a range of loads, temperature rise, transient response, isolation performance and fault recovery. Testing must also establish how the converter behaves when a module becomes unavailable.

The December demonstration provides evidence that the architecture can operate at the specified input voltage under limited conditions. Commercial readiness requires further evidence that the same approach can deliver dependable power at the scale and duty cycle demanded by AI infrastructure.

*Source: [Company announcement](https://www.globenewswire.com/news-release/2026/12/10/3419032/20176/en/enphase-energy-demonstrates-iq-solid-state-transformer-technology-converting-34-5-kv-ac-to-800-vdc-for-ai-data-centers.html), 2026-12-10.*
