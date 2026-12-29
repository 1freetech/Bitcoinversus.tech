---
title: "OpenAI, Google, Microsoft and Anthropic Back Shared AI Training Opt-Out"
date: 2026-11-01
published: "2026-11-01T12:15:23"
modified: "2026-11-06T14:00:02"
wordpress_post_id: 27948
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/01/openai-google-microsoft-anthropic-shared-ai-training-opt-out-2026/"
featured_media_id: 27940
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Google, Microsoft, OpenAI and Anthropic have backed a shared method for website owners to express objections to the use of their content in generative AI training. Announced on October 30, 2026, the proposal introduces a common <code>robots.txt</code> policy token intended to replace separate training opt-outs for every participating AI provider.</p>



<p class="wp-block-paragraph">The proposal comes from an <a href="https://datatracker.ietf.org/doc/draft-kelley-aipref-training-preference-signal/">Internet-Draft by Anthropic’s Kevin Kelley</a>. It is not yet an approved IETF standard, and implementation schedules vary between companies.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1100" height="800" data-attachment-id="27933" data-permalink="https://bitcoinversus.tech/google-shared-ai-training-control-oct2026-official-screenshot/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?fit=1100%2C800&amp;ssl=1" data-orig-size="1100,800" data-comments-opened="1" data-image-title="Google Search Central Shared AI Training Control Announcement Screenshot" data-image-description="&lt;p&gt;Screen capture of original public announcement, editorial evidence&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?fit=1024%2C745&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?resize=1100%2C800&#038;ssl=1" alt="Screenshot of Google Search Central’s October 30 official announcement supporting a shared AI training preference" class="wp-image-27933" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?w=1100&amp;ssl=1 1100w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?resize=125%2C91&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?resize=300%2C218&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?resize=768%2C559&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/google-shared-ai-training-control-oct2026-official-screenshot.jpg?resize=1024%2C745&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>Google Search Central announces support for the common training-preference signal; source: Google, October 30, 2026.</em></p>



<h2 class="wp-block-heading">One Rule, Several AI Providers</h2>



<p class="wp-block-paragraph">A publisher could add <code>User-Agent: __usage_ai-training</code> followed by <code>Disallow: /</code> to its site’s <code>robots.txt</code> file. That communicates a preference against training on the site’s contents. More specific path rules could allow selected material, such as a press kit.</p>



<p class="wp-block-paragraph">Crucially, the token <strong>does not itself block web crawling</strong>. It expresses a preference about training use. An existing wildcard crawler instruction is not a substitute, and the draft creates no independent technical enforcement mechanism. Existing crawler-specific policies remain relevant.</p>



<p class="wp-block-paragraph"><a href="https://developers.google.com/search/blog/2026/10/ai-training-control">Google says</a> the shared opt-out will function like a Google-Extended disallow unless the website explicitly sets a different Google-Extended preference. This preserves room for publishers to tailor decisions by provider.</p>



<h2 class="wp-block-heading">When the New Controls Arrive</h2>



<p class="wp-block-paragraph"><a href="https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/">Microsoft plans support beginning February 1, 2027</a>, as sites are recrawled. It will also offer separate page-level controls over AI grounding: using live website material to inform generated answers rather than train model parameters. Publishers relying on its older NoArchive or NoCache settings face a March 1 transition deadline.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1100" height="700" data-attachment-id="27931" data-permalink="https://bitcoinversus.tech/microsoft-bing-ai-preferences-official-announcement-screenshot-png/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?fit=1100%2C700&amp;ssl=1" data-orig-size="1100,700" data-comments-opened="1" data-image-title="Microsoft Bing October 30 AI Training and Grounding Announcement Screenshot" data-image-description="&lt;p&gt;Screenshot of the primary source announcement; not an original diagram&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?fit=1024%2C652&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?resize=1100%2C700&#038;ssl=1" alt="Screenshot of Microsoft Bing’s October 30 official announcement detailing new AI training and grounding preferences" class="wp-image-27931" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?w=1100&amp;ssl=1 1100w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?resize=125%2C80&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?resize=300%2C191&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?resize=768%2C489&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/microsoft-bing-ai-preferences-official-announcement-screenshot.png.jpg?resize=1024%2C652&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>Microsoft’s official guidance separates training preferences from grounding controls and sets a 2027 transition schedule.</em></p>



<p class="wp-block-paragraph"><a href="https://openai.com/index/helping-websites-express-ai-training-preferences/">OpenAI expects implementation in the coming months</a>, while Google targets 2027. Anthropic says work has begun, without a firm live date. None of these statements establishes that every crawler already honors the new signal.</p>



<h2 class="wp-block-heading">What Publishers Gain—and What They Do Not</h2>



<p class="wp-block-paragraph">The initiative follows earlier efforts such as <a href="https://bitcoinversus.tech/2026/09/21/cloudflare-search-ai-training-crawler-controls/">Cloudflare’s separate search and training controls</a>. BitcoinVersus.Tech has also covered <a href="https://bitcoinversus.tech/2026/10/12/microsoft-ai-largest-theft-of-labor-quote-verified/">the dispute over AI scraping</a>, <a href="https://bitcoinversus.tech/2026/10/29/what-is-rag-retrieval-augmented-generation-how-ai-searches-documents/">retrieval-augmented AI responses</a>, and <a href="https://bitcoinversus.tech/2026/10/12/8-ai-assistants-ranked-for-privacy-2026/">AI privacy comparisons</a>.</p>



<p class="wp-block-paragraph">A shared instruction should simplify expressing preferences, but it does not retroactively remove training data, guarantee enforcement, or establish payment rights. Adoption, audits and the final standards process will determine its practical value.</p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor’s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. Please scan the original QR code below to donate 5,000 sats if you would like to support our independent reporting. For best results, open this page on a laptop or larger screen.</em></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech donation QR screenshot for 5,000 satoshis" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">On mobile, display the QR code on another screen to scan it with a Bitcoin wallet; alternatively, use a wallet&#8217;s saved-image QR-scanning feature if available. Bitcoin donation address: <code>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</code>.</p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
