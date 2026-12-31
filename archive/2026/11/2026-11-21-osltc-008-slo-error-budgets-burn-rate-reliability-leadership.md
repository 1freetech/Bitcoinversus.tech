---
title: "OSLTC.008: Setting Reliability Goals With SLOs and Error Budgets"
date: 2026-11-21
published: "2026-11-21T10:46:18"
modified: "2026-12-12T11:47:42"
wordpress_post_id: 34379
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/osltc-008-slo-error-budgets-burn-rate-reliability-leadership/"
featured_media_id: 51243
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSLTC.008</strong> teaches technical leaders how to choose reliability targets and use error budgets to decide when to release features, improve systems or escalate service risk. Site reliability engineering (SRE) replaces vague promises such as “never go down” with measurable objectives tied to user experience. Three related concepts matter: service-level indicators (SLIs), service-level objectives (SLOs) and service-level agreements (SLAs). The framework is useful for web services, internal APIs and production platforms, but its measurements must match what users actually experience.</p>



<p class="wp-block-paragraph">Earlier lessons covered <a href="https://bitcoinversus.tech/2026/11/08/osltc-006-leading-technical-incidents-roles-escalation-communication-recovery/">incident leadership</a> and <a href="https://bitcoinversus.tech/2026/11/19/osltc-007-blameless-postmortems-corrective-actions/">blameless postmortems</a>. An SLO adds an explicit definition of acceptable service behavior before the next incident occurs. Google&#8217;s <a href="https://sre.google/workbook/implementing-slos/">SRE Workbook</a> recommends starting with indicators relevant to the user rather than every available infrastructure metric.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/y2ILKr8kCJU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Google Cloud Tech, “Risk and Error Budgets (class SRE implements DevOps)” (2018). Seth Vargo and Liz Fong-Jones explain reliability risk and the relationship between error budgets and development velocity. Public video listing checked before publication.</em></figcaption></figure>



<h2 class="wp-block-heading">SLI, SLO and SLA are not interchangeable</h2>



<p class="wp-block-paragraph">An <strong>SLI</strong> measures behavior, such as the fraction of eligible API requests served successfully. An <strong>SLO</strong> sets the target: for example, at least <strong>99.9%</strong> of eligible requests should succeed over a rolling 30-day period. An <strong>SLA</strong> is a contractual agreement that may specify remedies when a service fails its commitments. Google&#8217;s <a href="https://cloud.google.com/blog/products/devops-sre/sre-fundamentals-sli-vs-slo-vs-sla">comparison</a> separates the three concepts.</p>



<p class="wp-block-paragraph">The numerator and denominator are critical. Monitoring must define which requests count, which outcomes qualify as good, and how missing telemetry is handled. A CPU-utilization graph is not automatically a valid availability SLI. A user-facing latency objective can also be valuable even when availability is high.</p>



<h2 class="wp-block-heading">Worked example: a 99.9% error budget</h2>



<p class="wp-block-paragraph">Imagine a <em>fictional service</em> receiving <strong>1,000,000 eligible requests</strong> in 30 days. A 99.9% success objective permits at most <strong>1,000 failed requests</strong>: 1,000,000 × (1 − 0.999) = 1,000. After 300 failures, the service has used <strong>30%</strong> of its allowed failures and has <strong>700</strong> remaining. Those values assume a request-based SLI and fixed observed request volume, not a guaranteed number of outage minutes.</p>



<p class="wp-block-paragraph">Changing the target to 99.99% would permit only 100 failures for the same request count. Reliability targets therefore represent consequential engineering and staffing decisions. A more stringent SLO is not automatically better if customers have no corresponding need or the costs crowd out valuable work. Google&#8217;s <a href="https://sre.google/workbook/error-budget-policy/">example error-budget policy</a> connects an exhausted budget to a documented response rather than blaming individuals.</p>



<h2 class="wp-block-heading">Burn rate measures how quickly risk accumulates</h2>



<p class="wp-block-paragraph"><strong>Burn rate = observed failure fraction ÷ allowed failure fraction.</strong> With a 99.9% SLO, the allowed fraction is 0.1%. An observed failure fraction of <strong>0.6%</strong> produces a <strong>6× burn rate</strong>. Google&#8217;s <a href="https://sre.google/workbook/alerting-on-slos/">SLO alerting chapter</a> gives reference examples such as 14.4× over a one-hour window and 6× over a six-hour window, commonly paired with shorter confirmation windows. Alert thresholds depend on traffic, time horizon and operational priorities; they are not universal paging rules.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/iOoxtpVBQ4I?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>USENIX SREcon16, “Service Levels and Error Budgets.” Google engineers Chris Jones and Niall Murphy explain service targets and balancing product development against reliability. USENIX&#8217;s conference program independently confirms the presentation.</em></figcaption></figure>



<h2 class="wp-block-heading">Turn measurements into responsible decisions</h2>



<p class="wp-block-paragraph">A leader should establish the affected customer journey, objective period, owner, alerting approach and written response policy before using an error budget to influence a release. Rapid burn may justify pausing a risky rollout; healthy margin may permit controlled experimentation. The decision should consider severity and customer impact, not simply a dashboard color. <a href="https://bitcoinversus.tech/2026/11/06/osltc-005-delegation-accountability-technical-teams/">OSLTC.005 on accountability</a> and <a href="https://bitcoinversus.tech/2026/10/08/osltc-002-how-to-set-clear-expectations/">OSLTC.002 on expectations</a> explain how to assign ownership without confusing accountability with punishment.</p>



<p class="wp-block-paragraph">For a read-only exercise, calculate an error budget from a sample of successful and failed requests, chart budget use across four weeks, and compare whether short and long alert windows would trigger. State assumptions explicitly. <strong>Checkpoint:</strong> A 99.9% objective covers 10,000 requests, and 25 fail. What fraction of the error budget was spent? <strong>Answer:</strong> 250%. The error budget is the number of failures the objective permits: 0.1% of 10,000, or 10 failures. The 25 failures consume 25 ÷ 10 = 2.5 times that allowance. A percentage above 100% means the window missed its objective; it does not show when failures clustered. <strong>Learning conclusion:</strong> reliable technical leadership turns service measurements into transparent trade-offs while preserving evidence, customer focus and a blameless improvement culture.</p>
