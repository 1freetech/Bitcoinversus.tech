---
title: "OSPython.037: QueueHandler and QueueListener — Non-Blocking Logging with Background Queues"
date: 2026-10-11
published: "2026-10-11T20:16:46"
modified: "2026-10-11T20:20:36"
wordpress_post_id: 23732
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/ospython-037-queuehandler-queuelistener-non-blocking-logging-background-queues/"
featured_media_id: 23730
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>Python logging is normally synchronous: when your code emits a record, one or more handlers may format it and write it before execution continues. That is fine for many scripts, but slow handlers can become a bottleneck in web services, worker systems, threaded applications, and other latency-sensitive programs. QueueHandler and QueueListener solve that problem by moving handler work onto a separate queue-processing thread.</strong></p>



<p class="wp-block-paragraph">This lesson continues directly from <a href="https://bitcoinversus.tech/2026/10/11/ospython-036-logging-configuration-dictconfig-handlers-formatters-loggers-json/">OSPython.036 on dictConfig logging configuration</a>. The new idea is architectural: the application thread should create the LogRecord and enqueue it quickly, while a separate listener performs potentially slower output work.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/9L77QExPmI0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>mCoding’s Modern Python Logging walkthrough includes QueueHandler as the solution for moving slow logging work off the main application thread.</em></figcaption></figure>



<h2 class="wp-block-heading">Why synchronous handlers can slow an application</h2>



<p class="wp-block-paragraph">A logger does not write directly to a file or console by itself. It creates a LogRecord and passes that record to handlers. A StreamHandler may write to stderr. A FileHandler may write to disk. Other handlers can send records across a network or even trigger email.</p>



<p class="wp-block-paragraph">If the handler takes time, the calling thread can spend time waiting on logging instead of doing useful application work. One slow disk, network destination, or remote service can therefore increase request latency even though logging is supposed to be observational.</p>



<p class="wp-block-paragraph">Python’s <a href="https://docs.python.org/3.15/library/logging.handlers.html#queuehandler">official QueueHandler documentation</a> specifically calls out web and service applications where threads servicing clients should return quickly while slower logging operations happen elsewhere.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="601" height="203" data-attachment-id="23731" data-permalink="https://bitcoinversus.tech/python-logo-master-v3/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?fit=601%2C203&amp;ssl=1" data-orig-size="601,203" data-comments-opened="1" data-image-title="Python Programming Language" data-image-description="&lt;p&gt;Official Python logo from python.org used as an educational body image.&lt;/p&gt;
" data-image-caption="&lt;p&gt;&lt;em&gt;QueueHandler and QueueListener are included in Python’s standard logging library. Image: Python Software Foundation.&lt;/em&gt;&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?fit=601%2C203&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?resize=601%2C203&#038;ssl=1" alt="Official Python programming language logo." class="wp-image-23731" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?w=601&amp;ssl=1 601w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?resize=125%2C42&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/python-logo-master-v3.png?resize=300%2C101&amp;ssl=1 300w" sizes="auto, (max-width: 601px) 100vw, 601px" /><figcaption class="wp-element-caption"><em>QueueHandler and QueueListener are included in Python’s standard logging library. Image: Python Software Foundation.</em></figcaption></figure>



<h2 class="wp-block-heading">QueueHandler is the producer side</h2>



<p class="wp-block-paragraph"><code>QueueHandler</code> is attached to the logger just like another handler, but instead of writing the record to its final destination, it prepares the LogRecord and places it onto a queue.</p>



<p class="wp-block-paragraph">The application thread can then continue. In the common case, the queue operation is much faster than performing file I/O, network I/O, or another expensive handler action inline.</p>



<h2 class="wp-block-heading">QueueListener is the consumer side</h2>



<p class="wp-block-paragraph"><code>QueueListener</code> watches the queue from its own internal thread. When records arrive, it removes them and sends them to the real output handlers you supplied—perhaps a console handler, rotating file handler, or several handlers at once.</p>



<p class="wp-block-paragraph">The architecture therefore looks like this:</p>



<p class="wp-block-paragraph"><strong>Application → Logger → QueueHandler → Queue → QueueListener → Final Handler(s)</strong></p>



<h2 class="wp-block-heading">A minimal working example</h2>



<p class="wp-block-paragraph"><strong>Minimal example:</strong><br><code>import logging</code><br><code>import queue</code><br><code>from logging.handlers import QueueHandler, QueueListener</code><br><br><code>log_queue = queue.Queue()</code><br><br><code>console_handler = logging.StreamHandler()</code><br><code>console_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))</code><br><br><code>queue_handler = QueueHandler(log_queue)</code><br><br><code>logger = logging.getLogger("app")</code><br><code>logger.setLevel(logging.INFO)</code><br><code>logger.addHandler(queue_handler)</code><br><code>logger.propagate = False</code><br><br><code>with QueueListener(log_queue, console_handler, respect_handler_level=True):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;logger.info("application started")</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;logger.warning("example warning")</code></p>



<p class="wp-block-paragraph">In Python 3.14 and newer, <code>QueueListener</code> can be used as a context manager. Entering the <code>with</code> block starts the listener. Leaving the block stops it and waits for the listener thread to finish.</p>



<p class="wp-block-paragraph">That automatic shutdown is important. If a program exits without stopping the listener, records can remain in the queue and never reach the final handler.</p>



<h2 class="wp-block-heading">The older explicit start/stop pattern</h2>



<p class="wp-block-paragraph">On Python versions before 3.14, or when you want explicit lifecycle control, start and stop the listener manually:</p>



<p class="wp-block-paragraph"><strong>Explicit start/stop:</strong><br><code>listener = QueueListener(log_queue, console_handler)</code><br><code>listener.start()</code><br><br><code>try:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;logger.info("work begins")</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;# application work here</code><br><code>finally:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;listener.stop()</code></p>



<p class="wp-block-paragraph">The <code>finally</code> block matters because it gives the listener a chance to drain and shut down even if the application raises an exception.</p>



<h2 class="wp-block-heading">respect_handler_level controls downstream filtering</h2>



<p class="wp-block-paragraph">A QueueListener can feed more than one real handler. For example, INFO and higher might go to a file while ERROR and higher also go to stderr.</p>



<p class="wp-block-paragraph">If you create the listener with <code>respect_handler_level=True</code>, each downstream handler’s own level is checked before the record is passed to it.</p>



<p class="wp-block-paragraph"><strong>Handler-level filtering example:</strong><br><code>file_handler.setLevel(logging.INFO)</code><br><code>error_handler.setLevel(logging.ERROR)</code><br><br><code>listener = QueueListener(</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;log_queue,</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;file_handler,</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;error_handler,</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;respect_handler_level=True,</code><br><code>)</code></p>



<p class="wp-block-paragraph">Without that option, QueueListener forwards records to each handler regardless of the handler-level filtering behavior used in the newer mode.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/learnpython/comments/1e5he3k/on_perfecting_logging/">On &#34;perfecting&#34; logging</a><br> by<a href="https://www.reddit.com/user/Diapolo10/">u/Diapolo10</a> in<a href="https://www.reddit.com/r/learnpython/">learnpython</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div><figcaption class="wp-element-caption"><em>A learnpython discussion shows a practical dictConfig pattern where a configured QueueHandler exposes its listener and the application starts and stops that listener during startup and shutdown.</em></figcaption></figure>



<h2 class="wp-block-heading">QueueHandler works well with dictConfig</h2>



<p class="wp-block-paragraph">Since Python 3.12, a QueueHandler created through <code>dictConfig()</code> can expose an associated <code>listener</code> attribute. That makes queue-based logging easier to integrate with centralized configuration rather than wiring every object manually.</p>



<p class="wp-block-paragraph">This is why QueueHandler is a natural next step after our previous dictConfig lesson: configuration defines the graph of formatters and handlers, while the queue separates fast record creation from slower output work.</p>



<h2 class="wp-block-heading">What QueueHandler does to a LogRecord</h2>



<p class="wp-block-paragraph">A LogRecord may contain objects that cannot safely cross a queue boundary. QueueHandler therefore runs a <code>prepare()</code> step before enqueueing the record.</p>



<p class="wp-block-paragraph">The standard implementation merges the message and arguments, prepares the record for pickling, and clears fields such as <code>args</code>, <code>exc_info</code>, and <code>exc_text</code>. That is useful for transport, but it can matter if you planned to perform custom exception formatting on the listener side.</p>



<p class="wp-block-paragraph">Advanced applications can subclass QueueHandler and override <code>prepare()</code> to emit a dictionary or JSON-ready structure instead. That is especially useful for centralized logging pipelines.</p>



<h2 class="wp-block-heading">Threads and processes are not the same problem</h2>



<p class="wp-block-paragraph">For threads inside one process, <code>queue.Queue</code> is a natural choice. For multiple processes, Python’s documentation recommends <code>multiprocessing.Queue</code> rather than <code>SimpleQueue</code>.</p>



<p class="wp-block-paragraph">There is also a specific multiprocessing warning: the multiprocessing module has its own internal logger, and <code>multiprocessing.Queue</code> can itself emit DEBUG messages. If that internal logging is routed through a QueueHandler using the exact same multiprocessing queue, the configuration can recurse or deadlock.</p>



<p class="wp-block-paragraph">The rule is simple: <strong>do not route the multiprocessing module’s internal queue diagnostics back through the same queue they are describing.</strong></p>



<h2 class="wp-block-heading">Queue logging does not guarantee infinite capacity</h2>



<p class="wp-block-paragraph">Queues can be bounded. If producers generate records faster than the listener can process them, a bounded queue can fill.</p>



<p class="wp-block-paragraph">The default QueueHandler enqueue method uses <code>put_nowait()</code>. If that operation fails, normal logging error handling applies. Depending on <code>logging.raiseExceptions</code>, the record may be dropped silently in production or an error may be written to stderr during development.</p>



<p class="wp-block-paragraph">For high-volume systems, queue size, backpressure, record-dropping policy, and destination throughput should therefore be deliberate engineering decisions.</p>



<h2 class="wp-block-heading">Why this pattern matters in real applications</h2>



<ul class="wp-block-list"><li><strong>Web APIs:</strong> avoid making request threads wait on slow log destinations.</li><li><strong>Background workers:</strong> centralize logging from many worker threads.</li><li><strong>Desktop applications:</strong> keep UI work responsive while files or network logs are written elsewhere.</li><li><strong>Services:</strong> separate operational work from observability output.</li><li><strong>Multiprocessing systems:</strong> funnel records toward one controlled logging path instead of letting every worker compete for the same file.</li></ul>



<p class="wp-block-paragraph">If you are running Python from Linux while practicing this lesson, our older <a href="https://bitcoinversus.tech/2025/03/06/how-to-use-python-linux-os-edition/">2025 Python on Linux guide</a> covers the command-line basics for checking your Python version and launching scripts from the terminal.</p>



<h2 class="wp-block-heading">Exercise</h2>



<p class="wp-block-paragraph">Create a script with one QueueHandler and one QueueListener. Attach both a StreamHandler and FileHandler to the listener. Set the console to WARNING and the file to INFO. Run a loop that generates INFO, WARNING, and ERROR records. Confirm that the file receives all three levels while the console receives only WARNING and ERROR.</p>



<p class="wp-block-paragraph">Then change <code>respect_handler_level</code> between <code>True</code> and <code>False</code> and observe how the downstream handlers behave. Finally, remove the listener shutdown call in a disposable test and compare whether the final queued messages consistently appear before process exit.</p>



<h2 class="wp-block-heading">Knowledge check</h2>



<ol class="wp-block-list"><li>What is the main job of QueueHandler?</li><li>What is the main job of QueueListener?</li><li>Why can queue-based logging reduce request latency?</li><li>Why should the listener be stopped before application exit?</li><li>Which queue type should be preferred for multiprocessing?</li><li>What multiprocessing configuration can create recursion or deadlock?</li></ol>



<h3 class="wp-block-heading">Answers</h3>



<ol class="wp-block-list"><li>It prepares LogRecords and places them onto a queue instead of doing the final slow output work inline.</li><li>It consumes records from the queue on a separate thread and passes them to the real output handlers.</li><li>The application thread can return to useful work after a fast enqueue instead of waiting for slower disk, network, email, or other handlers.</li><li>Stopping the listener allows queued records to be processed before the process terminates.</li><li><code>multiprocessing.Queue</code>.</li><li>Routing multiprocessing’s own internal queue-logging messages through a QueueHandler that uses that same multiprocessing queue.</li></ol>



<h2 class="wp-block-heading">The engineering rule</h2>



<p class="wp-block-paragraph"><strong>Let the application produce LogRecords quickly. Let one controlled background path handle the slow destinations.</strong></p>



<p class="wp-block-paragraph">QueueHandler and QueueListener do not make logging magically free, but they move the expensive part away from the latency-sensitive execution path. That separation becomes increasingly valuable as Python programs grow from small scripts into services, worker systems, and production applications.</p>



<hr class="wp-block-separator has-alpha-channel-opacity" />



<p class="wp-block-paragraph"><strong>BitcoinVersus.Tech Editor’s Note:</strong> QueueListener gained context-manager support in Python 3.14. Python 3.12 added listener integration for QueueHandler instances created through dictConfig. Always check behavior against the Python version actually deployed in production.</p>



<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><a class="twitter-timeline" data-width="500" data-height="750" data-dnt="true" href="https://x.com/bitcoinversus?ref_src=twsrc%5Etfw">Posts by bitcoinversus</a><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph"><em>Follow BitcoinVersus.Tech for Python, Linux, software engineering, networking, firmware, data centers, and open-source technical lessons.</em></p>



<p class="wp-block-paragraph"><strong>Support independent technology education:</strong> Bitcoin donations help fund BitcoinVersus.Tech research and publishing.</p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech provides technology education and analysis for informational purposes only.</em></p>
