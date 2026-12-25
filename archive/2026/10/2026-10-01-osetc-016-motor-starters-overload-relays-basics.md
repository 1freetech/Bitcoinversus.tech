---
post_id: 19902
title: "OSETC.016: Motor Starters and Overload Relays Basics"
date: "2026-10-01T14:07:29"
modified: "2026-10-01T14:08:06"
permalink: "https://bitcoinversus.tech/2026/10/01/osetc-016-motor-starters-overload-relays-basics/"
categories: [44329, 5812, 2509703, 6]
featured_media: 19904
status: "publish"
---

<p class="wp-block-paragraph">A <strong>motor starter</strong> is a control assembly used to start and stop an electric motor while providing important motor protection. A common magnetic starter combines a <strong>contactor</strong> with an <strong>overload relay</strong>. The contactor switches power to the motor; the overload relay helps protect the motor from damaging sustained overcurrent.</p>
<p class="wp-block-paragraph">This lesson builds directly on OSETC.015. The simple technician model is: <strong>contactor switches the motor; overload relay watches the motor current.</strong></p>
<h2 class="wp-block-heading">The Contactor</h2>
<p class="wp-block-paragraph">The contactor is the switching portion of a magnetic motor starter. Energizing its coil causes its main contacts to change state, allowing the properly designed power circuit to supply the motor.</p>
<h2 class="wp-block-heading">The Overload Relay</h2>
<p class="wp-block-paragraph">The overload relay monitors motor current. If excessive current continues long enough to risk overheating the motor, the overload device can trip and interrupt the control circuit so the contactor drops out and the motor stops.</p>
<h2 class="wp-block-heading">Overload Is Not the Same as a Short Circuit</h2>
<p class="wp-block-paragraph">An overload relay is intended for sustained motor overload conditions. Short-circuit and ground-fault protection are separate functions normally provided by correctly selected fuses or circuit-protection devices. A technician should never treat these devices as interchangeable.</p>
<h2 class="wp-block-heading">Video: Motor Starter Basics</h2>
<p class="wp-block-paragraph">This RSP Supply lesson walks through the two basic building blocks of a motor starter: the contactor and overload protection.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/eHjppUsbk_g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">A Simple Start/Stop Example</h2>
<p class="wp-block-paragraph">Pressing a START control can energize the contactor coil. The contactor closes its main contacts and the motor runs. Pressing STOP opens the control path, the coil de-energizes, the contactor opens, and the motor stops.</p>
<h2 class="wp-block-heading">What Happens During an Overload?</h2>
<p class="wp-block-paragraph">If the motor draws excessive current for long enough, the overload relay can trip. Its control contact changes state, the contactor coil loses its control path, and the motor is disconnected from the supply through the starter&#8217;s switching action. The cause of the overload should be identified before the system is reset and returned to service.</p>
<h2 class="wp-block-heading">Common Reasons a Motor Can Overload</h2>
<ul class="wp-block-list"><li>A pump, fan, or mechanical load is jammed or working too hard.</li><li>The motor or driven equipment has a mechanical problem.</li><li>The electrical supply or phase condition is abnormal.</li><li>The starter or overload settings do not match the approved equipment design.</li></ul>
<h2 class="wp-block-heading">Data Center Example</h2>
<p class="wp-block-paragraph">Cooling systems use motors for fans and pumps. A motor starter can allow the building-control system to command one of these motors while overload protection helps protect the motor from sustained excessive current.</p>
<h2 class="wp-block-heading">Bitcoin Mining Example</h2>
<p class="wp-block-paragraph">Large mining sites may use motor starters on pumps, fans, and other cooling equipment. If a cooling motor overloads and trips, the technician should treat the trip as a symptom to investigate rather than repeatedly resetting it without finding the cause.</p>
<h2 class="wp-block-heading">Safety Boundary</h2>
<p class="wp-block-paragraph">Motor starters can contain hazardous voltage even when the motor is stopped. Do not open energized equipment, bypass an overload, defeat an interlock, or reset a repeatedly tripping starter without following the equipment documentation and site troubleshooting procedure. Use lockout/tagout, required PPE, and qualified-person boundaries.</p>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Name the two main components of a common magnetic motor starter.</li><li>State the contactor&#8217;s job.</li><li>State the overload relay&#8217;s job.</li><li>Explain why overload protection and short-circuit protection are different.</li><li>Describe what should happen when an overload relay trips.</li><li>Name two motor loads that may be found in a data center or mining facility.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph">A common motor starter combines a contactor for switching with an overload relay for motor overload protection. For a technician, the key is recognizing each component, understanding its separate job, and treating an overload trip as a condition that requires safe investigation.</p>