---
title: "OSPython.033: Logging Filters — Select Records by Logger Name and Custom Rules"
date: 2026-10-09
published: "2026-10-09T22:30:06"
modified: "2026-10-09T22:34:48"
wordpress_post_id: 22843
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/09/ospython-033-logging-filters-select-records-custom-rules/"
featured_media_id: 22842
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Python logging filters let an application decide which records reach a logger or handler. After <a href='https://bitcoinversus.tech/2026/10/08/ospython-032-custom-log-formatting-logging-formatter-timestamps-levels-logger-names-message-layout/'>OSPython.032: Custom Log Formatting</a>, the next practical step is learning to select records without changing their display format. A filter can enforce a precise policy, such as accepting records from one subsystem or excluding known-noisy messages.</p>
<h2 class="wp-block-heading">Learning objectives</h2>
<p class="wp-block-paragraph">Explain where filters run, distinguish a level threshold from a custom filter, implement a filter with the standard library, test it, and identify common mistakes.</p>
<h2 class="wp-block-heading">What a filter does</h2>
<p class="wp-block-paragraph">A logging.Filter object exposes a filter(record) method that returns a truthy value to retain a log record or a false value to discard it. Logger filters act on events logged directly to that logger; they do not automatically filter every record from descendants during propagation. Handler filters are applied to records processed by that handler. A logger or handler can have multiple filters, all of which must allow a record.</p>
<h2 class="wp-block-heading">Example: keep only one subsystem</h2>
<p class="wp-block-paragraph">The following small example configures a stream handler with a custom filter that accepts records only when their logger name begins with app.network. The prefix check includes child loggers such as app.network.dns.</p>
<p class="wp-block-paragraph"><code>import logging</code></p>
<p class="wp-block-paragraph"><code>class NetworkOnly(logging.Filter):</code></p>
<p class="wp-block-paragraph"><code>&nbsp;&nbsp;&nbsp;&nbsp;def filter(self, record):</code></p>
<p class="wp-block-paragraph"><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return record.name == 'app.network' or record.name.startswith('app.network.')</code></p>
<p class="wp-block-paragraph"><code>handler = logging.StreamHandler()</code></p>
<p class="wp-block-paragraph"><code>handler.addFilter(NetworkOnly())</code></p>
<p class="wp-block-paragraph"><code>logging.basicConfig(level=logging.DEBUG, handlers=[handler], force=True)</code></p>
<p class="wp-block-paragraph"><code>logging.getLogger('app.network.dns').info('DNS ready')</code></p>
<p class="wp-block-paragraph"><code>logging.getLogger('app.storage').info('Disk ready')</code></p>
<p class="wp-block-paragraph">Only the DNS message reaches this handler. In an application with multiple handlers, a separate handler may still process the storage message. Use <a href='https://docs.python.org/3/library/logging.html#filter-objects'>Python&#8217;s logging filter documentation</a> for precise behavior, including newer Python versions where filters may return a replacement LogRecord.</p>
<h2 class="wp-block-heading">Filters versus severity levels</h2>
<p class="wp-block-paragraph">A handler level such as WARNING selects messages based on severity; a custom filter can inspect logger names, attributes, or message metadata. Filters are not a substitute for protecting secrets: avoid logging passwords, access tokens, or private data in the first place. Keep filtering deterministic and lightweight because it runs on the logging path.</p>
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/jxmzY9soFXg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>

<p class="wp-block-paragraph"><em>Corey Schafer&#8217;s advanced Python logging tutorial demonstrates named loggers, handlers, and formatters—the components to which custom filters are attached.</em></p>
<h2 class="wp-block-heading">Lab</h2>
<p class="wp-block-paragraph">Create two named loggers and one stream handler. First, emit INFO and WARNING records without a custom filter. Next, attach NetworkOnly to the handler and repeat. Add a second handler without the filter to compare their output. Record which messages appear, and explain why. To extend the exercise, allow only records with an explicitly added component attribute.</p>
<h2 class="wp-block-heading">Knowledge check</h2>
<p class="wp-block-paragraph"><strong>1.</strong> What return value rejects a record? <strong>2.</strong> Does a filter on a parent logger automatically filter propagated child records? <strong>3.</strong> How does a handler level differ from a custom filter?</p>
<h2 class="wp-block-heading">Answers</h2>
<p class="wp-block-paragraph"><strong>1.</strong> A false value. <strong>2.</strong> No; attach filtering to the appropriate handler or descendant loggers. <strong>3.</strong> A handler level uses severity, while a custom filter can inspect record attributes.</p>
<h2 class="wp-block-heading">References</h2>
<p class="wp-block-paragraph">Read <a href='https://docs.python.org/3/library/logging.html'>Python logging documentation</a> and revisit <a href='https://bitcoinversus.tech/2026/10/07/ospython-028-python-logging-basics/'>OSPython.028: Python Logging Basics</a>. Next rotation subject: Linux.</p>