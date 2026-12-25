---
post_id: 19757
title: "OSPython.010: pip and Package Installation"
date: "2026-10-01T08:12:41"
modified: "2026-10-01T08:13:07"
permalink: "https://bitcoinversus.tech/2026/10/01/ospython-010-pip-package-installation/"
categories: [44329,5812,2509703,6]
featured_media: 19760
status: "publish"
---

<p class="wp-block-paragraph">Python includes many useful tools, but sometimes your program needs something that is not included with Python itself. <strong>pip</strong> is the standard package installer used to add Python packages to your environment.</p>
<p class="wp-block-paragraph">This lesson follows <a href="https://bitcoinversus.tech/2026/10/01/ospython-009-virtual-environments/">OSPython.009: Virtual Environments</a>. A virtual environment gives a project its own space; pip lets you install the packages that project needs inside that space.</p>
<h2 class="wp-block-heading">The Basic Command</h2>
<p class="wp-block-paragraph">Suppose a Python project needs the popular <code>requests</code> package. In a terminal, you can install it with:</p>
<pre class="wp-block-code"><code>python -m pip install requests</code></pre>
<p class="wp-block-paragraph"><code>python -m pip</code> tells the selected Python interpreter to run pip. <code>install</code> tells pip what action to perform, and <code>requests</code> is the package name.</p>
<h2 class="wp-block-heading">Use the Package</h2>
<p class="wp-block-paragraph">After installation, a program can import the package:</p>
<pre class="wp-block-code"><code>import requests

print(requests.__version__)</code></pre>
<p class="wp-block-paragraph">The important beginner idea is the sequence: <strong>install first, import second</strong>.</p>
<h2 class="wp-block-heading">Video: Installing Python Packages With pip</h2>
<p class="wp-block-paragraph">This tutorial demonstrates downloading and installing Python packages with pip. Watch it after trying the basic command above.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/jnpC_Ib_lbc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">See What Is Installed</h2>
<pre class="wp-block-code"><code>python -m pip list</code></pre>
<p class="wp-block-paragraph">This displays packages installed in the current Python environment. If you activated a virtual environment first, the list reflects that environment.</p>
<h2 class="wp-block-heading">Remove a Package</h2>
<pre class="wp-block-code"><code>python -m pip uninstall requests</code></pre>
<p class="wp-block-paragraph">pip will ask for confirmation before removing the package.</p>
<h2 class="wp-block-heading">Gaming Example</h2>
<p class="wp-block-paragraph">Imagine you are building a simple game utility that needs a package another developer created. Instead of copying that developer&#8217;s files into your project manually, pip can install the package into your Python environment.</p>
<h2 class="wp-block-heading">Bitcoin Example</h2>
<p class="wp-block-paragraph">A small Bitcoin-related Python project might use an external package to make a web request to a public data service. pip handles installing that package; your Python code then imports it when needed.</p>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Activate a practice virtual environment from the previous lesson.</li><li>Run <code>python -m pip list</code>.</li><li>Install <code>requests</code> with <code>python -m pip install requests</code>.</li><li>Run <code>python -m pip list</code> again and find <code>requests</code>.</li><li>Create a short Python file that imports <code>requests</code> and prints its version.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph">pip installs and manages Python packages. A virtual environment keeps a project&#8217;s packages separate, while pip adds the specific packages that project needs.</p>