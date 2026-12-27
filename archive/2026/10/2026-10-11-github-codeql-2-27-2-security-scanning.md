---
title: "GitHub CodeQL 2.27.2 Improves Security Scanning"
date: 2026-10-11
published: "2026-10-11T23:09:42"
modified: "2026-10-11T23:09:42"
wordpress_post_id: 23852
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/11/github-codeql-2-27-2-security-scanning/"
featured_media_id: 23850
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">GitHub released <strong>CodeQL 2.27.2</strong> on October 7 and detailed its changes October 9. The update improves security analysis for C++, Rust, Go and JavaScript, including a new parser for C++ <code>std::regex</code> expressions.</p>

<p class="wp-block-paragraph">According to <a href="https://github.blog/changelog/2026-10-09-codeql-2-27-2-improves-c-go-rust-and-javascript-analysis/">GitHub’s announcement</a>, the default analysis suite now includes <strong>498 security queries</strong> covering 170 Common Weakness Enumerations (CWEs). The extended suite adds 131 queries covering 32 more CWEs.</p>

<p class="wp-block-paragraph">For Rust, CodeQL improves tracing through asynchronous <code>await</code> blocks and adds models for TLS libraries. Go analysis recognizes the newer <code>github.com/coder/websocket</code> import path. JavaScript analysis better understands Hapi request routing.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper"><a href="https://www.youtube.com/watch?v=pZ2Nu8LqJvE" rel="nofollow">https://www.youtube.com/watch?v=pZ2Nu8LqJvE</a></div></figure>

<p class="wp-block-paragraph"><em>GitHub explains its Code Security tools, including CodeQL scanning.</em></p>

<p class="wp-block-paragraph">One limitation matters for Mac developers: GitHub says traced CodeQL builds are not supported with Xcode 27 because Apple no longer ships the multi-architecture binaries those modes require. The <a href="https://codeql.github.com/docs/codeql-overview/codeql-changelog/codeql-cli-2.27.2/">full release notes</a> also document breaking changes to Go control-flow graphs for custom query authors.</p>

<p class="wp-block-paragraph">This follows BitcoinVersus.Tech’s coverage of <a href="https://bitcoinversus.tech/2026/10/06/coding-github-reviewbench-ai-code-review-benchmark/">GitHub’s ReviewBench</a>, <a href="https://bitcoinversus.tech/2026/10/03/rust-1-99-c-variadic-functions-cargo-ci-llvm-23/">Rust 1.99</a> and <a href="https://bitcoinversus.tech/2026/10/10/ai-coding-agents-more-code-human-review-bottleneck-software-output/">AI code-review bottlenecks</a>. Better static analysis can flag more potential vulnerabilities, but it does not prove software is secure.</p>

<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper"><a href="https://www.reddit.com/r/github/comments/1tp5ysi/codeql_code_quality_where_did_advanced_setup_go/" rel="nofollow">https://www.reddit.com/r/github/comments/1tp5ysi/codeql_code_quality_where_did_advanced_setup_go/</a></div></figure>

<p class="wp-block-paragraph"><em>Developer discussion about CodeQL setup and GitHub security-scanning controls; this discussion predates the 2.27.2 release.</em></p>

<p class="wp-block-paragraph"><strong>Editor’s Note:</strong> The query counts and capabilities are GitHub’s published figures, not independent detection-rate benchmarks.</p>

<p class="wp-block-paragraph"><strong><em>Follow <a href="https://www.linkedin.com/company/bitcoin-versus">BitcoinVersus.Tech</a>. Support independent reporting: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb.</em></strong></p>

<p class="wp-block-paragraph">BitcoinVersus.Tech provides information, not financial advice.</p>