---
title: "OSPython.047 — Logger Propagation, NullHandler, and Duplicate Messages"
date: 2026-11-14
published: "2026-11-14T20:27:42"
modified: "2026-12-11T23:13:20"
wordpress_post_id: 32407
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/14/ospython-047-logger-propagation-nullhandler-duplicate-messages/"
featured_media_id: 32401
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSPython.047</strong> addresses a persistent application-logging defect: one Python event appearing twice, or a reusable package printing messages without the host application&#8217;s permission. The cause is often a handler attached at two levels of a logger hierarchy, not two executions of the underlying operation. Python&#8217;s standard <code>logging</code> module provides a clear division of responsibility between library authors and the applications using their code.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/A3FkYRN9qog?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>



<p class="wp-block-paragraph"><em>Timnology, “Python Logging: Master the Module in Under 10 Minutes,” August 22, 2024. The tutorial introduces handlers and covers logger hierarchy from approximately 5:05. Credit: Timnology / YouTube.</em></p>



<h2 class="wp-block-heading">Logger names form a hierarchy</h2>



<p class="wp-block-paragraph">Python groups named loggers using periods. A logger called <code>app.worker</code> is a descendant of <code>app</code>, which ultimately descends from the root logger. Applications commonly use <code>logging.getLogger(__name__)</code> so module names map naturally to logger names. A message accepted by a child logger is normally offered to handlers on its ancestors because <code>propagate</code> defaults to <code>True</code>.</p>



<p class="wp-block-paragraph">Propagation does not recreate an event. The same <code>LogRecord</code> passes through multiple handler destinations. Handlers attached to both a child and an ancestor can therefore produce duplicate visible lines. Python&#8217;s <a href="https://docs.python.org/3/library/logging.html#logger-objects">Logger reference</a> further specifies that ancestor logger levels and filters are not reapplied during propagation, although ancestor <em>handler</em> levels and filters still matter. <a href="https://bitcoinversus.tech/2026/11/11/ospython-046-structured-json-logging-formatters-utc-safe-fields/">OSPython.046 on JSON logging</a> explains how the resulting record can be serialized.</p>



<h2 class="wp-block-heading">Reproduce the duplicate in a safe local script</h2>



<p class="wp-block-paragraph">The following standalone demonstration attaches one handler to <code>lesson</code>, then adds another to <code>lesson.worker</code>. The first event prints once; the second prints twice. The separate <code>lesson</code> namespace prevents the example from modifying a host application&#8217;s root logging configuration:</p>



<pre class="wp-block-code"><code>import logging

app = logging.getLogger("lesson")
app.setLevel(logging.INFO)
app.propagate = False  # Keep the demo isolated

console = logging.StreamHandler()
console.setFormatter(
    logging.Formatter("%(name)s: %(message)s")
)
app.addHandler(console)

worker = logging.getLogger("lesson.worker")
worker.info("first")  # One output line

worker.addHandler(logging.StreamHandler())
worker.info("second")  # Two output lines</code></pre>



<p class="wp-block-paragraph">A local Python 3 run produced <code>lesson.worker: first</code>, followed by <code>second</code> and <code>lesson.worker: second</code>. The differing formats expose which handler created each line. Removing the extra child handler restores one line per event without suppressing legitimate application logs.</p>



<figure class="wp-block-image size-full" style="max-width:960px;margin:1.2rem auto"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1440" height="760" data-attachment-id="32405" data-permalink="https://bitcoinversus.tech/ospython047-logging-duplicate-records-propagation-diagram/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?fit=1440%2C760&amp;ssl=1" data-orig-size="1440,760" data-comments-opened="1" data-image-title="OSPython.047 — Why one Python LogRecord appears twice" data-image-description="" data-image-caption="&lt;p&gt;Conceptual logger-propagation diagram. Credit: BitcoinVersus.Tech original technical illustration.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?fit=1024%2C540&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=1440%2C760&#038;ssl=1" alt="Diagram showing a child Python logger and ancestor root logger, with extra child handler producing duplicate output." class="wp-image-32405" style="width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?w=1440&amp;ssl=1 1440w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=768%2C405&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=1024%2C540&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=1200%2C633&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ospython047-logging-duplicate-records-propagation-diagram.png?resize=1320%2C697&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Conceptual logger flow, not a production log capture. Credit: BitcoinVersus.Tech original technical illustration.</em></figcaption></figure>



<h2 class="wp-block-heading">Library-safe logging with NullHandler</h2>



<p class="wp-block-paragraph">A reusable Python package should publish named loggers while allowing the host application to choose destinations, formats, retention and severity thresholds. The Python Logging HOWTO advises library maintainers not to configure the root logger or add ordinary output handlers within their packages. An optional <code>NullHandler</code> prevents an unconfigured library&#8217;s warnings from reaching the last-resort stderr handler.</p>



<pre class="wp-block-code"><code># In a reusable package, for example acme/__init__.py
import logging

logging.getLogger(__name__).addHandler(
    logging.NullHandler()
)

# In acme/worker.py
logger = logging.getLogger(__name__)
logger.warning("retry requested")</code></pre>



<p class="wp-block-paragraph"><strong>Important:</strong> <code>NullHandler</code> does not block propagation. Once the application configures an ancestor handler, matching library records can reach it normally. Turning <code>propagate=False</code> is appropriate only when a logger deliberately owns a complete, isolated handler configuration; otherwise records can disappear. <a href="https://bitcoinversus.tech/2026/11/06/ospython-045-logrecordfactory-application-wide-logging-context/">OSPython.045</a> documents record customization, a separate concern from delivery paths.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/-YelOky3ZRE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>



<p class="wp-block-paragraph"><em>MathByte Academy, “Python Logging Demystified: Part 2 — Coding,” August 28, 2024. Code walkthroughs demonstrate logger configuration and propagation at approximately 22:18. Credit: MathByte Academy / YouTube.</em></p>



<h2 class="wp-block-heading">Production checklist</h2>



<ol class="wp-block-list"><li>Inspect each logger&#8217;s name, <code>propagate</code> setting and directly attached <code>handlers</code>. Compare its parents before changing configuration.</li><li>Assign each required destination handler at one intentional level; verify both logger and handler severity thresholds.</li><li>Use an application-owned configuration, such as <a href="https://bitcoinversus.tech/2026/10/11/ospython-036-logging-configuration-dictconfig-handlers-formatters-loggers-json/">OSPython.036 on <code>dictConfig</code></a>, rather than mutating shared handlers inside a library.</li><li>Run repeatable tests, including warnings and exceptions. Review <a href="https://bitcoinversus.tech/2026/10/18/ospython-041-logging-secrets-safely-redaction-filters-and-credential-protection/">OSPython.041 on credential-safe logging</a> before storing live diagnostic records.</li></ol>



<p class="wp-block-paragraph">Duplicated lines can mislead alert thresholds, disk-usage estimates and incident timelines. Conversely, turning propagation off indiscriminately can hide failures. The objective is accurate, controlled delivery of each event to every intended destination—not necessarily a single output destination.</p>



<p class="wp-block-paragraph"><strong>Check your understanding.</strong> Why can one call print twice? A <em>handler</em> delivers a log record to a destination. In the example, the child and its parent each have a handler, so propagation passes the same record through both; the event does not execute twice. Can a parent logger’s level reject a record already accepted by its child? Not during propagation: the record goes straight to ancestor handlers, whose own levels and filters still apply. Does a NullHandler silence a library after the application configures logging? No. It emits nothing itself, but does not prevent the record from reaching application handlers higher in the hierarchy.</p>



<p class="wp-block-paragraph"><em><strong>Primary sources:</strong> <a href="https://docs.python.org/3/howto/logging.html#configuring-logging-for-a-library">Python Logging HOWTO — configuring libraries</a>; <a href="https://docs.python.org/3/library/logging.html#logger-objects">Python Logger Objects reference</a>; <a href="https://docs.python.org/3/howto/logging-cookbook.html#patterns-to-avoid">Python Logging Cookbook — patterns to avoid</a>. Example output was reproduced locally in Python 3. External tutorial videos are independently produced educational demonstrations, not Python Software Foundation endorsements.</em></p>



<p class="wp-block-paragraph"><em><strong>Editor’s Note:</strong> OSPython.047 follows the published OSPython.046 structured-logging lesson. Technical claims were checked against the Python project&#8217;s logging documentation, and the illustrative example was executed locally. The 1200 × 630 colored-pencil featured cover and in-story logging diagram are original conceptual artwork with a neon-green Bitcoinversus.tech watermark. YouTube tutorial identities and their cited sections were checked against public listings; successful playback inside WordPress and mobile-browser layouts require separate live verification. No production logger or deployed application was modified.</em></p>



<figure class="wp-block-image size-full" style="max-width:960px;margin:1.2rem auto"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech donation QR for an optional 5,000-satoshi Bitcoin contribution." class="wp-image-24043" style="width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech 5,000-satoshi donation QR. Independently verify the recipient and amount.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is volunteer-run and publishes independent technical education. An optional 5,000-satoshi donation supports further research. Scan the original QR from a second screen with a compatible Bitcoin wallet. On the same phone, use a wallet that can import a saved QR image when supported. Independently verify recipient address <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> and 5,000 sats before sending. Bitcoin payments are generally irreversible.</em></p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on BitcoinVersus.Tech is Verifiably True. Educational articles are not a substitute for approved engineering changes or independent operational tests. BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
