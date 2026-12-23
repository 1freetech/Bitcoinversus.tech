---
post_id: 11519
title: "Command #19 &#8211; compgen (Linux OS)"
published: "2025-05-14T08:33:00"
modified: "2025-03-30T00:13:34"
canonical_url: "https://bitcoinversus.tech/2025/05/14/command-19-compgen-linux-os/"
status: publish
categories: [34922710,27318186]
featured_media: 11524
---


<p class="wp-block-paragraph" style="text-transform:none">The <code>compgen</code> command in Linux is a built-in feature of the Bash shell used to display a list of available commands, functions, aliases, and reserved words. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Y_cag2JadMM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph" style="text-transform:none">It&#8217;s part of the programmable completion system and is mainly used to introspect what the shell knows. </p>



<p class="wp-block-paragraph" style="text-transform:none">For example, running <code>compgen -c</code> outputs all executable commands that the shell can auto-complete, while <code>compgen -b</code> shows all built-in shell commands. This makes it a powerful tool for users exploring available capabilities or writing shell scripts that rely on specific command environments.</p>



<p class="wp-block-paragraph" style="text-transform:none">In addition to command discovery, <code>compgen</code> supports filtered output based on prefixes. Running <code>compgen -c ls</code> will return commands starting with “ls,” such as <code>ls</code>, <code>lsof</code>, and <code>lsblk</code>. </p>



<p class="wp-block-paragraph" style="text-transform:none">This is helpful for quickly identifying related commands or verifying whether a command exists before using it in a script. </p>



<p class="wp-block-paragraph" style="text-transform:none">Since <code>compgen</code> works directly with the shell’s command hash table, it reflects real-time availability based on the current user’s <code>$PATH</code> and environment. </p>



<p class="wp-block-paragraph" style="text-transform:none">For example, The command pipeline <code><em><strong>compgen -c | wc -l</strong></em></code> is a powerful one-liner in Linux that combines two tools to count the number of available commands in the current shell session. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" data-attachment-id="11524" data-permalink="https://bitcoinversus.tech/2025/05/14/command-19-compgen-linux-os/screenshot-from-2025-03-27-10-59-41/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-10-59-41-e1743092892697.png?fit=424%2C185&amp;ssl=1" data-orig-size="424,185" data-comments-opened="1" data-image-title="Command #19 &amp;#8211; compgen (Linux OS)" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-10-59-41-e1743092892697.png?fit=424%2C185&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-27-10-59-41.png?ssl=1" alt="" class="wp-image-11524" /></figure>



<p class="wp-block-paragraph" style="text-transform:none">The first part, <code>compgen -c</code>, lists <strong>every command</strong> the Bash shell recognizes—this includes binaries, aliases, functions, and built-ins that are accessible within your environment. It&#8217;s a complete reflection of your command landscape based on your <code>$PATH</code> and shell configuration.</p>



<p class="wp-block-paragraph" style="text-transform:none">The second part of the pipeline, <code>| wc -l</code>, counts the number of lines output by <code>compgen -c</code>, effectively returning the total number of commands. </p>



<p class="wp-block-paragraph" style="text-transform:none">In the screenshot, the output is <code>4711</code>, which means the terminal environment has 4,711 recognized commands available for execution. </p>



<p class="wp-block-paragraph" style="text-transform:none">This includes everything from system utilities and installed packages to user-defined functions, making it an excellent benchmark of system complexity and capability.</p>



<p class="has-small-font-size wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="has-small-font-size wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="has-small-font-size wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

