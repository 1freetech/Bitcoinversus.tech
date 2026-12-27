---
title: "MIT Targets Idle Data Center Hardware"
date: "2026-10-09T12:05:05"
wordpress_id: 22691
slug: "mit-targets-idle-data-center-hardware"
canonical_url: "https://bitcoinversus.tech/2026/10/09/mit-targets-idle-data-center-hardware/"
author: 233334105
categories: [5177360]
featured_media: 22689
---


<p class="wp-block-paragraph"><strong>MIT researchers are attacking one of the least visible sources of data-center waste: expensive servers that are powered, cooled, and maintained even when much of their computing capacity sits unused.</strong></p>



<p class="wp-block-paragraph"><a href="https://news.mit.edu/2026/mitigating-environmental-threat-of-data-centers-christina-delimitrou-1008"><strong>MIT profiled</strong></a> associate professor Christina Delimitrou’s work on October 8. Her group uses machine learning to improve resource scheduling, application performance, security, and server architecture so cloud systems can do more useful work with the hardware already installed.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/datacenter/comments/1utogjx/should_we_be_more_suspicious_of_pue_numbers/">Should we be more suspicious of PUE numbers?</a><br> by<a href="https://www.reddit.com/user/Agreeable_Tank_9681/">u/Agreeable_Tank_9681</a> in<a href="https://www.reddit.com/r/datacenter/">datacenter</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>Data-center operators regularly debate the limits of PUE because facility efficiency does not automatically mean the servers inside are being used efficiently.</em></figcaption></figure>



<h2 class="wp-block-heading">Many Large Systems Were Running At About 15% Capacity</h2>



<p class="wp-block-paragraph">Delimitrou’s earlier work with Stanford professor Christos Kozyrakis found that many large computing systems were operating at only about <strong>15% utilization</strong>. The reason is not that operators deliberately want idle hardware. Cloud systems are difficult to schedule because thousands of applications compete for CPU cores, memory, storage, network bandwidth, and accelerators while their demand changes constantly.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="3000" height="2000" data-attachment-id="22690" data-permalink="https://bitcoinversus.tech/mit-christina-delimitrou-data-center-body/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?fit=3000%2C2000&amp;ssl=1" data-orig-size="3000,2000" data-comments-opened="1" data-image-meta="{&quot;copyright&quot;:&quot;2026 Adam Glanzman&quot;}" data-image-title="MIT Christina Delimitrou — Body Image" data-image-description="" data-image-caption="&lt;p&gt;MIT associate professor Christina Delimitrou develops machine-learning systems to improve cloud performance and hardware utilization. Credit: Adam Glanzman / MIT.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?fit=1024%2C683&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=3000%2C2000&#038;ssl=1" alt="MIT associate professor Christina Delimitrou, whose research focuses on improving cloud and data center efficiency." class="wp-image-22690" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?w=3000&amp;ssl=1 3000w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=125%2C83&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=300%2C200&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=768%2C512&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=1024%2C683&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=1536%2C1024&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=2048%2C1365&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=1200%2C800&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/mit-christina-delimitrou-data-center-body.jpg?resize=1320%2C880&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>MIT associate professor Christina Delimitrou develops machine-learning systems to improve cloud performance and hardware utilization. Credit: Adam Glanzman / MIT.</em></figcaption></figure>



<p class="wp-block-paragraph">Operators also leave headroom because running out of resources can be worse than wasting them. A service that suddenly needs more CPU or memory can slow down or fail if every server is already saturated. That pushes cloud platforms toward conservative allocations that protect reliability but leave large amounts of capacity unused.</p>



<h2 class="wp-block-heading">MIT Uses Machine Learning To Schedule Resources Better</h2>



<p class="wp-block-paragraph">Delimitrou’s group uses machine learning to automate resource-management decisions that become too complicated for a human operator to optimize across tens of thousands of machines. The goal is to place workloads where they fit best while maintaining the latency, reliability, and performance targets users expect.</p>



<p class="wp-block-paragraph">One system developed by her group, <strong>Seer</strong>, uses deep learning to predict performance problems in large web applications before the slowdown spreads through the service. Another tool, <strong>Ditto</strong>, creates replicas of proprietary applications so researchers can study the behavior of modern cloud workloads without needing direct access to a hyperscaler’s private production stack.</p>



<h2 class="wp-block-heading">Software Bloat Can Waste Physical Power</h2>



<p class="wp-block-paragraph">A data center can have efficient chillers, pumps, fans, UPS systems, and power distribution while still wasting electricity at the computing layer. If an application requires twice as many servers as necessary because its software architecture is inefficient, improving facility PUE alone does not fix the underlying problem.</p>



<p class="wp-block-paragraph">That distinction connects directly with BitcoinVersus.Tech’s <a href="https://bitcoinversus.tech/2026/10/04/osdcec-002-data-center-capacity-planning-it-load-pue-rack-density-growth-headroom/">data-center capacity-planning lesson on IT load, PUE, rack density, and headroom</a>. PUE measures how much facility energy is required to support IT equipment. It does not measure how much useful computation that IT equipment performs.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/4tYIbDG3KUY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Upsite Technologies explains why data-center energy efficiency cannot be reduced to PUE alone and why the IT workload itself matters.</em></figcaption></figure>



<h2 class="wp-block-heading">Modern Applications Made The Scheduling Problem Harder</h2>



<p class="wp-block-paragraph">Cloud applications used to look more like large programs running on individual servers. Modern services are often split into many small microservices that communicate across the network and may move between machines. That makes deployment faster, but it creates a harder resource-management problem.</p>



<p class="wp-block-paragraph">A single video call, streaming session, search request, or AI workflow can trigger work across many services and hardware components. One overloaded microservice can slow the entire application even when other servers have spare capacity.</p>



<h2 class="wp-block-heading">The Hardware Is Also Becoming Less Standard</h2>



<p class="wp-block-paragraph">Delimitrou says academic researchers face a second problem: large cloud providers increasingly use proprietary servers, accelerators, networking systems, and software. A scheduling method that works on commodity hardware in a university lab may not behave the same way inside a hyperscale production cluster.</p>



<p class="wp-block-paragraph">That makes realistic modeling and system replication increasingly important. It also means data-center efficiency is becoming a hardware-and-software co-design problem rather than something that can be solved by facilities engineering alone.</p>



<h2 class="wp-block-heading">This Could Reduce Pressure To Build More Capacity</h2>



<p class="wp-block-paragraph">The practical implication is simple. If an existing cluster can perform substantially more useful work without increasing its server count, the operator can delay adding racks, transformers, cooling equipment, generators, and new utility capacity.</p>



<p class="wp-block-paragraph">That does not eliminate the need for new data centers, especially as AI and cloud demand continue growing. It changes the first question operators should ask from “How much more hardware do we need?” to “How much of the hardware we already own are we actually using?”</p>



<p class="wp-block-paragraph">The same systems-level thinking appears in BitcoinVersus.Tech’s coverage of <a href="https://bitcoinversus.tech/2026/10/07/data-centers-what-is-ups-battery-backup-grid-generator/">UPS systems bridging utility power and generators</a>, <a href="https://bitcoinversus.tech/2026/10/05/osdcec-003-data-center-cooling-engineering-airflow-deltat-containment-psychrometrics-economization-liquid-cooling/">cooling engineering and liquid cooling</a>, and <a href="https://bitcoinversus.tech/2026/10/07/osdcec-005-data-center-monitoring-controls-bms-epms-dcim-snmp-modbus-alarms-trending/">BMS, EPMS, DCIM, SNMP, and Modbus monitoring</a>. Those systems make infrastructure efficient and observable; MIT’s work asks whether the compute sitting behind them is equally efficient.</p>



<h2 class="wp-block-heading">What Comes Next</h2>



<p class="wp-block-paragraph">Delimitrou’s group is now adding more explainability to its machine-learning tools so operators can understand why a scheduling or optimization system made a particular decision. That matters in production infrastructure, where an opaque recommendation is difficult to trust if it can affect thousands of servers.</p>



<p class="wp-block-paragraph">The long-term target is not a perfectly utilized data center running every server at 100%. Real systems still need redundancy and headroom. The goal is to stop paying the electrical and capital cost of large amounts of avoidable idle capacity.</p>



<h4 class="wp-block-heading">Editor’s Note</h4>



<p class="wp-block-paragraph">The featured image is original photorealistic editorial artwork created specifically for this story and is not reused in the body. The body photograph is an MIT image of Christina Delimitrou credited to Adam Glanzman. The YouTube video is implemented as a responsive native Gutenberg player, and the Reddit discussion is embedded directly in the article. No normal story text is placed inside cards, panels, callouts, or text boxes.</p>



<p class="wp-block-paragraph">BitcoinVersus.Tech content is provided for informational and educational purposes.</p>
