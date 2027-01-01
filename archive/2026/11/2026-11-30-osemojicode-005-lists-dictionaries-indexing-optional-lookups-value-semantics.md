---
post_id: 37962
title: "OSEmojicode.005: Lists and Dictionaries — Indexing, Optional Lookups and Value Semantics"
date: "2026-11-30T13:56:02"
modified: "2026-12-12T08:22:38"
permalink: "https://bitcoinversus.tech/2026/11/30/osemojicode-005-lists-dictionaries-indexing-optional-lookups-value-semantics/"
categories: [44329,5812,2509703,6]
featured_media: 48475
status: publish
public_body_sha256: "97116883f067e867d3e884c5f08f835c5fc38a5292ee2088b863ac6b29edcb9b"
---


<p class="wp-block-paragraph">Open-Source Emojicode Programming • Beginner to intermediate • Estimated study time: 40 minutes</p>


<p class="wp-block-paragraph"><em>Cover photograph: Computer programmer — Free-Photos, CC0. <a href="https://creativecommons.org/publicdomain/zero/1.0/">License</a>. Contextual photograph, not the lesson experiment.</em></p>




<p class="wp-block-paragraph">A network technician may need to preserve an ordered list of ports while also retrieving the status of a particular device by name. Separate variables become difficult to maintain as an inventory grows. Collections organize related values under a single binding. Review <a href="https://bitcoinversus.tech/2026/11/19/osemojicode-004-loops-for-in-ranges-repeat-while/">OSEmojicode.004 on loops</a> before working with collections. A key is a label used to find a value. An optional result can contain the value or indicate that no matching entry exists.</p>



<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>



<p class="wp-block-paragraph">Use a UTF-8 editor, an installed Emojicode 1.0 beta 2 compiler, and a compatible C++ toolchain on a local training system. Know basic variables, strings and conditional branches. The <a href="https://www.emojicode.org/docs/guides/">installation guide</a> explains supported installation methods. Use fictional device records rather than production inventories.</p>



<p class="wp-block-paragraph">By the end of the lesson, learners will construct typed lists and dictionaries, retrieve and append list elements, distinguish valid indices from missing dictionary keys, handle optional results, demonstrate independent collection copies, and select a collection according to lookup requirements.</p>



<h2 class="wp-block-heading">Ordered lists and zero-based indexing</h2>



<p class="wp-block-paragraph">The standard library type 🍨 stores a sequence of elements. A collection literal starts with 🍿 and ends with 🍆. A list of string literals allows the compiler to infer a common element type. Each element has an integer position starting at zero. For three entries, valid indices are 0, 1 and 2. Position 3 is outside the list. The 🐽 method retrieves an element, and 🐻 appends an element to a mutable list. The <a href="https://www.emojicode.org/docs/packages/s/1f368.html">official list API</a> documents these operations.</p>



<p class="wp-block-paragraph">Save the following original example as ports.emojic. The mutable declaration allows the list to grow:</p>



<p class="wp-block-paragraph">🏁 🍇<br>
&nbsp;&nbsp;🍿 🔤eth0🔤 🔤eth1🔤 🍆 ➡️ 🖍🆕ports<br>
&nbsp;&nbsp;😀 🐽ports 0❗️❗️<br>
&nbsp;&nbsp;🐻 ports 🔤eth2🔤❗️<br>
&nbsp;&nbsp;😀 🐽ports 2❗️❗️<br>
🍉</p>



<p class="wp-block-paragraph">Compile and execute the program in a local terminal with the following commands:</p>



<p class="wp-block-paragraph">emojicodec ports.emojic<br>
./ports</p>



<p class="wp-block-paragraph">The expected output is:</p>



<p class="wp-block-paragraph">eth0<br>
eth2</p>



<p class="wp-block-paragraph">The first retrieval happens before the append. The append adds the third element without changing earlier positions. Calling 🐽 with an invalid list index causes a panic; it does not return an optional. The 📏❓ query reports the element count, allowing a program to check a proposed index against the valid range before attempting access.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/m9pvxuHb5y8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Khan Academy: Tracing lists, an English-language Python demonstration of positions and index errors. The data-structure concepts transfer; the syntax does not. <a href="https://www.youtube.com/watch?v=m9pvxuHb5y8">Watch at source.</a></figcaption></figure>



<h2 class="wp-block-heading">Dictionaries and missing keys</h2>



<p class="wp-block-paragraph">A dictionary, represented by 🍯, stores associations between string keys and values. Its hash-table implementation has average constant-time lookup, with a linear worst case. Unlike a list, the dictionary identifies a value by key rather than position. The <a href="https://www.emojicode.org/docs/packages/s/1f36f.html">dictionary API</a> specifies that 🐽 returns an optional result, because a requested key might not exist. Conditional assignment binds the result only when it contains a value. Review <a href="https://bitcoinversus.tech/2026/11/08/osemojicode-003-conditionals-if-else-comparisons-boolean-logic/">conditional execution</a> for the branch structure.</p>



<p class="wp-block-paragraph">Save the following fictional rack inventory as inventory.emojic:</p>



<p class="wp-block-paragraph">🏁 🍇<br>
&nbsp;&nbsp;🍿<br>
&nbsp;&nbsp;&nbsp;&nbsp;🔤rack-a🔤 ➡️ 🔤ready🔤<br>
&nbsp;&nbsp;&nbsp;&nbsp;🔤rack-b🔤 ➡️ 🔤maintenance🔤<br>
&nbsp;&nbsp;🍆 ➡️ inventory<br>
&nbsp;&nbsp;↪️ 🐽inventory 🔤rack-b🔤❗️ ➡️ state 🍇<br>
&nbsp;&nbsp;&nbsp;&nbsp;😀 state❗️<br>
&nbsp;&nbsp;🍉<br>
&nbsp;&nbsp;🙅 🍇<br>
&nbsp;&nbsp;&nbsp;&nbsp;😀 🔤Unknown rack🔤❗️<br>
&nbsp;&nbsp;🍉<br>
&nbsp;&nbsp;↪️ 🐽inventory 🔤rack-c🔤❗️ ➡️ state 🍇<br>
&nbsp;&nbsp;&nbsp;&nbsp;😀 state❗️<br>
&nbsp;&nbsp;🍉<br>
&nbsp;&nbsp;🙅 🍇<br>
&nbsp;&nbsp;&nbsp;&nbsp;😀 🔤Unknown rack🔤❗️<br>
&nbsp;&nbsp;🍉<br>
🍉</p>



<p class="wp-block-paragraph">Run the dictionary exercise with the following commands:</p>



<p class="wp-block-paragraph">emojicodec inventory.emojic<br>
./inventory</p>



<p class="wp-block-paragraph">The expected output is:</p>



<p class="wp-block-paragraph">maintenance<br>
Unknown rack</p>



<p class="wp-block-paragraph">The first lookup succeeds because rack-b exists. The second selects the fallback branch. A missing key is not equivalent to a known key whose value happens to be an empty string. Do not assume a dictionary returns its keys in insertion order; the standard library specifies arbitrary ordering for its key-list operation.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/nf26Yv5JTOc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Khan Academy: Dictionaries, an English-language Python illustration of key-value storage and updates. Refer to the Emojicode API for the language-specific operations. <a href="https://www.youtube.com/watch?v=nf26Yv5JTOc">Watch at source.</a></figcaption></figure>



<h2 class="wp-block-heading">Value semantics and choosing a collection</h2>



<p class="wp-block-paragraph">Both 🍨 and 🍯 are value types in beta 2. Assigning a collection to another variable produces independent observable values. Mutating the copy does not alter the original. Review <a href="https://bitcoinversus.tech/2026/11/05/osemojicode-002-variables-types-constants-mutation-scope/">OSEmojicode.002 on mutation and scope</a> before tracing the following example:</p>



<p class="wp-block-paragraph">🏁 🍇<br>
&nbsp;&nbsp;🍿 🔤eth0🔤 🔤eth1🔤 🍆 ➡️ original<br>
&nbsp;&nbsp;original ➡️ 🖍🆕copy<br>
&nbsp;&nbsp;🔤eth9🔤 ➡️ 🐽copy 0❗️<br>
&nbsp;&nbsp;😀 🐽original 0❗️❗️<br>
&nbsp;&nbsp;😀 🐽copy 0❗️❗️<br>
🍉</p>



<p class="wp-block-paragraph">The expected output is:</p>



<p class="wp-block-paragraph">eth0<br>
eth9</p>



<p class="wp-block-paragraph">Use a list for ordered tasks, sequential readings or a collection that requires positional access. Use a dictionary for device identifiers, named settings or status retrieval by key. The list API describes constant-time indexed access, while inserting or removing an element in the middle may shift subsequent entries. Dictionary lookup is efficient on average, but the structure does not guarantee a meaningful iteration order. A hash table and an ordered sequence solve different engineering problems.</p>



<h2 class="wp-block-heading">Practical exercises</h2>



<p class="wp-block-paragraph">1. Add eth3 to the ports example and print its position. 2. Replace rack-c with rack-a in the second lookup and predict the output. 3. Add a rack-d entry with status offline and retrieve it. 4. Modify the copy example to change index 1 instead of index 0. 5. Identify a suitable collection for storing an ordered maintenance checklist and another for looking up a device by hostname.</p>



<h2 class="wp-block-heading">Assessment and answer explanations</h2>



<p class="wp-block-paragraph">1. eth3 is at index 3. Appending puts it after the entries at indices 0, 1 and 2; retrieving index 3 prints the new fourth item. 2. The output becomes maintenance, then ready. The first lookup finds rack-b as before; the second now finds rack-a, so neither lookup uses the missing-key fallback. 3. Looking up the added rack-d key returns offline. The optional has a value because rack-d is present; the match depends on the key, not where that entry was inserted. 4. The original still holds eth1 at index 1, while the copy holds the replacement. With value semantics the two variables behave as independent collections after assignment. 5. Use a list for a checklist because the position of each task matters. Use a dictionary for device status because the hostname identifies the entry even when the display order changes.</p>



<h2 class="wp-block-heading">Troubleshooting and verification</h2>



<p class="wp-block-paragraph">If compilation fails, verify the installed beta version, UTF-8 encoding, emoji token spelling, call terminators and whether the binding is mutable. If the program panics during indexed access, check the list length and index. If a dictionary lookup has no value, test the key spelling and preserve the fallback branch. Compare actual terminal output against the predicted output before using related logic in a larger program. The examples use synthetic data; no production equipment or network access is required.</p>



<p class="wp-block-paragraph">The <a href="https://www.emojicode.org/docs/reference/literals.html">collection literal reference</a> and <a href="https://www.emojicode.org/docs/guides/compile-and-run">compiler guide</a> provide further language-specific examples. Revisit <a href="https://bitcoinversus.tech/2026/10/08/osemojicode-001-what-is-emojicode-how-emoji-become-programming-syntax/">the introductory Emojicode lesson</a> if entry-point syntax needs review.</p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on the platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional contribution QR" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
