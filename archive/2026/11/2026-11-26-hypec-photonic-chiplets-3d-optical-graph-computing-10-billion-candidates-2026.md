---
title: "Photonic Chiplets Process 10 Billion Candidates per Second, but Can They Beat CPUs?"
date: 2026-11-26
published: "2026-11-26T12:33:49"
modified: "2026-12-17T11:53:53"
wordpress_post_id: 35806
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/hypec-photonic-chiplets-3d-optical-graph-computing-10-billion-candidates-2026/"
featured_media_id: 35803
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A research team led by Shanghai Jiao Tong University has assembled a photonic computing platform from smaller optical chips rather than concentrating every function on a single substrate. The peer-reviewed <a href="https://www.nature.com/articles/s41467-026-79044-0">Nature Communications paper</a>, published online November 25, 2026, describes HyPec, a hybrid architecture combining electrically controlled optical modulators with three-dimensional waveguides. Its experimental graph-processing system reaches a reported 311.6 trillion addition-equivalent operations per second on a specialized workload. That figure, however, is not a general-purpose processor benchmark.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=5USFoFpgKUU">The National Science Foundation’s electronic-photonic quantum chips presentation</a> illustrates a separate integrated photonics research project.</p>


<figure class="wp-block-image size-large"><a href="https://www.youtube.com/watch?v=5USFoFpgKUU"><img data-recalc-dims="1" loading="lazy" decoding="async" width="480" height="360" data-attachment-id="35804" data-permalink="https://bitcoinversus.tech/nsf-electronic-photonic-quantum-chips/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?fit=480%2C360&amp;ssl=1" data-orig-size="480,360" data-comments-opened="1" data-image-title="NSF Electronic Photonic Quantum Chips — video thumbnail" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?fit=480%2C360&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?resize=480%2C360&#038;ssl=1" alt="National Science Foundation video thumbnail on integrated electronic and photonic chips" class="wp-image-35804" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?w=480&amp;ssl=1 480w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?resize=300%2C225&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?resize=400%2C300&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nsf-electronic-photonic-quantum-chips.jpg?resize=200%2C150&amp;ssl=1 200w" sizes="auto, (max-width: 480px) 100vw, 480px" /></a><figcaption class="wp-element-caption">Technical background: National Science Foundation, Electronic Photonic Quantum Chips, April 30, 2026. A separate research project illustrating electronic-photonic integration.</figcaption></figure>



<h2 class="wp-block-heading">Why move optical connections into three dimensions?</h2>



<p class="wp-block-paragraph">A photonic integrated circuit guides light through microscopic structures. Electrical signals can modulate optical intensity or phase, encoding information that downstream components process. In a planar circuit, designers must distribute components and connections across a finite chip area. Increasing the number of optical pathways complicates routing, particularly when connections must cross.</p>



<p class="wp-block-paragraph">HyPec assigns modulation to thin-film lithium niobate devices and routing to separate chips containing laser-written waveguides. Femtosecond laser pulses can modify material inside a transparent substrate, allowing paths to occupy different depths. The architecture gives packaging engineers additional freedom when joining optical components fabricated with different processes. Scaling still depends on coupling efficiency, fabrication tolerances, signal loss and the electronic interfaces.</p>



<h2 class="wp-block-heading">Ten billion candidates per second is not ten billion solved problems</h2>



<p class="wp-block-paragraph">A graph represents relationships between vertices using edges. A minimum vertex cover is the smallest collection of vertices that touches every edge. Applications include resource allocation and analysis of interconnected systems. Checking a proposed solution and finding the smallest possible solution are different computational tasks.</p>



<p class="wp-block-paragraph">The researchers integrated eight modulation chips and four routing chips into a 40-vertex experimental configuration with 80 predefined edges. The reported candidate-evaluation rate was 10 billion per second. Arbitrary 40-vertex graphs were outside the hardware&#8217;s demonstrated capabilities. Electronics generated candidate configurations and interpreted the optical results.</p>



<p class="wp-block-paragraph">Consider an exhaustive search over all subsets of 40 vertices. There are 2 to the power of 40 possible subsets, approximately 1.1 trillion. Even at 10 billion evaluations per second, traversing every subset would require about 110 seconds before any additional overhead. A conventional solver that discards large regions of the search space may finish earlier despite evaluating individual candidates more slowly. The paper&#8217;s electronic comparisons confirm that higher optical evaluation throughput does not guarantee shorter total solution time.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=Qph-yrOu014">Opticore’s photonic inference chip presentation</a> provides industry context for energy-efficient inference.</p>


<figure class="wp-block-image size-large"><a href="https://www.youtube.com/watch?v=Qph-yrOu014"><img data-recalc-dims="1" loading="lazy" decoding="async" width="480" height="360" data-attachment-id="35805" data-permalink="https://bitcoinversus.tech/opticore-photonic-inference-chip-video/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?fit=480%2C360&amp;ssl=1" data-orig-size="480,360" data-comments-opened="1" data-image-title="Opticore photonic inference chip — video thumbnail" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?fit=480%2C360&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?resize=480%2C360&#038;ssl=1" alt="Opticore technical presentation thumbnail about photonic inference chips" class="wp-image-35805" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?w=480&amp;ssl=1 480w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?resize=300%2C225&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?resize=400%2C300&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/opticore-photonic-inference-chip-video.jpg?resize=200%2C150&amp;ssl=1 200w" sizes="auto, (max-width: 480px) 100vw, 480px" /></a><figcaption class="wp-element-caption">Related industry background: Opticore, How We Built AI Inference Chips That Use 100x Less Energy, May 21, 2026. The title expresses the company&#8217;s own claim; it is not a HyPec benchmark.</figcaption></figure>



<h2 class="wp-block-heading">Measure the entire system</h2>



<p class="wp-block-paragraph">The accepted manuscript reports 72 milliwatts of modulator-load power for the larger configuration. That measurement excludes much of the equipment required to operate the experiment. Including light sources, amplification, drivers, control circuitry and detection reduces the reported efficiency to 0.876 trillion addition-equivalent operations per second per watt. Equivalent-operation rates also depend on the authors&#8217; chosen workload accounting model.</p>



<p class="wp-block-paragraph">The team applied its graph method to a model of the amyloid-beta peptide. The resulting candidate residues overlapped known disease-associated positions when combined with a separate energy-based analysis. The experiment demonstrates a computational screening application, not a validated treatment or clinical discovery.</p>



<p class="wp-block-paragraph">Related engineering coverage includes <a href="https://bitcoinversus.tech/2026/11/25/hyperon-photonic-ai-chip-32-8-tmac-optical-computing-2026/">HyperON photonic computing</a>, <a href="https://bitcoinversus.tech/2026/11/22/photonic-processors-1107-bit-hardware-fingerprint-silicon-puf-2026/">optical hardware fingerprints</a>, <a href="https://bitcoinversus.tech/2026/11/22/nist-two-laser-microcomb-chip-optical-frequency-clock-portable-2026/">NIST&#8217;s microcomb frequency technology</a> and <a href="https://bitcoinversus.tech/2026/11/26/ekinops-ptm300-32-tbps-3ru-optical-data-center-interconnect-2026/">high-density optical networking</a>.</p>



<p class="wp-block-paragraph">HyPec&#8217;s significance is its modular approach to optical integration. It suggests that specialized optical functions could be distributed across interoperating components, much as electronic chiplets distribute different processor functions. Future comparisons should measure application completion time, total energy, numerical accuracy and manufacturing cost against optimized electronic alternatives. The experiment establishes a hardware architecture worth investigating rather than proof that light-based computers outperform conventional processors across all workloads.</p>



<p class="wp-block-paragraph">Featured image: original conceptual colored-pencil artwork, not a photograph of the experimental apparatus. Video thumbnails link to their original sources; in-page playback has not been independently verified.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
