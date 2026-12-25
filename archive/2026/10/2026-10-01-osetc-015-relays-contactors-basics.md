---
post_id: 19888
title: "OSETC.015: Relays and Contactors Basics"
date: "2026-10-01T13:40:45"
modified: "2026-10-01T13:41:10"
permalink: "https://bitcoinversus.tech/2026/10/01/osetc-015-relays-contactors-basics/"
categories: [44329, 5812, 2509703, 6]
featured_media: 19892
status: "publish"
---

<p class="wp-block-paragraph"><strong>Relays</strong> and <strong>contactors</strong> are electrically controlled switches. A small control signal energizes a coil, and the resulting magnetic field changes the position of one or more contacts. This lets a control circuit switch another electrical circuit without requiring a person to operate the contacts by hand.</p>
<p class="wp-block-paragraph">For a technician, the essential idea is simple: <strong>coil controls contacts</strong>. Relays are commonly used with smaller control loads, while contactors are built to switch larger loads such as motors, heaters, pumps, and cooling equipment.</p>
<h2 class="wp-block-heading">The Coil</h2>
<p class="wp-block-paragraph">The coil is the control side of an electromechanical relay or contactor. When the correct rated voltage is applied to the coil, it creates a magnetic field that moves the internal mechanism.</p>
<h2 class="wp-block-heading">The Contacts</h2>
<p class="wp-block-paragraph">The contacts are the switching side. <strong>Normally open (NO)</strong> contacts are open when the device is not energized and close when it operates. <strong>Normally closed (NC)</strong> contacts begin closed and open when the device operates.</p>
<h2 class="wp-block-heading">Relay vs. Contactor</h2>
<ul class="wp-block-list"><li><strong>Relay:</strong> commonly switches lower-power control or signal circuits.</li><li><strong>Contactor:</strong> designed for repeated switching of larger electrical loads.</li></ul>
<p class="wp-block-paragraph">The exact voltage and current limits depend on the device. Always read the manufacturer&#8217;s ratings rather than deciding from appearance alone.</p>
<h2 class="wp-block-heading">Video: How a Contactor Works</h2>
<p class="wp-block-paragraph">This RealPars walkthrough shows the contactor coil, main contacts, auxiliary contacts, common terminal markings, and the basic difference between a relay and a contactor.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/08ozhRb7HEU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">Common Contactor Terminals</h2>
<p class="wp-block-paragraph">Many three-pole contactors use labels such as <code>L1</code>, <code>L2</code>, and <code>L3</code> on the incoming side and <code>T1</code>, <code>T2</code>, and <code>T3</code> on the load side. Coil terminals are often marked <code>A1</code> and <code>A2</code>. These are common conventions, not permission to assume a connection: always use the specific device diagram.</p>
<h2 class="wp-block-heading">Simple Example</h2>
<p class="wp-block-paragraph">Imagine a thermostat calling for cooling. The thermostat does not need to carry the full current of a large compressor motor. Instead, its control circuit can help command a contactor. When the contactor coil is energized, the main contacts change state and allow the properly designed power circuit to operate the load.</p>
<h2 class="wp-block-heading">Data Center Example</h2>
<p class="wp-block-paragraph">Relays and contactors can appear in cooling, pump, fan, generator, transfer, and other facility-control systems. A technician troubleshooting an authorized de-energized circuit may compare the control signal, coil rating, contact state, and equipment diagram to understand why a commanded load is not operating.</p>
<h2 class="wp-block-heading">Bitcoin Mining Example</h2>
<p class="wp-block-paragraph">A mining facility may use contactors as part of engineered power or cooling controls. For example, a control system can command a fan or pump circuit without sending the load current through the small control device itself.</p>
<h2 class="wp-block-heading">Safety Boundary</h2>
<p class="wp-block-paragraph">Relays and contactors may be connected to hazardous voltages and high-current loads. Do not open energized equipment, bypass interlocks, force contacts, or take live measurements unless the task is specifically authorized and you are qualified for it. Follow equipment documentation, lockout/tagout procedures, PPE requirements, and site electrical-safety rules.</p>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Explain the relationship between a coil and contacts.</li><li>Define normally open and normally closed.</li><li>Name one common use for a relay.</li><li>Name one common use for a contactor.</li><li>Identify <code>A1</code>/<code>A2</code> and <code>L1-L3</code>/<code>T1-T3</code> on a training diagram.</li><li>Explain why device ratings and diagrams must be checked before wiring or testing.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph">Relays and contactors use an electromagnetic coil to operate electrical contacts. Relays commonly handle smaller control loads; contactors are commonly built for larger loads. A technician should recognize the coil, contacts, common terminal markings, device ratings, and safe troubleshooting boundaries.</p>