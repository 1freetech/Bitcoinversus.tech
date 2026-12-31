---
title: "Open-Source Software Turns a MacBook Trackpad Into a Speaker"
date: 2026-11-25
published: "2026-11-25T21:17:50"
modified: "2026-11-25T21:17:50"
wordpress_post_id: 35525
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/nospeaker-macbook-force-touch-haptic-trackpad-speech-open-source-2026/"
featured_media_id: 35524
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Mute a MacBook&#8217;s speakers and its glass trackpad can still produce a recognizable voice. On November 22, 2026, developer Cody Collier demonstrated NO SPEAKER, an MIT-licensed Swift program that repurposes Apple&#8217;s Force Touch haptic actuator for sound synthesis. The experiment turns an interface designed for tactile feedback into a tiny acoustic transducer, revealing a surprising overlap between mechanical engineering and digital signal processing.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">i made my macbook trackpad talk using only the vibrations from its haptic motor <br><br>my speakers are muted, every sound you hear is coming from the trackpad itself<br><br>open source, try it here: <a href="https://t.co/MPEKltkFxO">https://t.co/MPEKltkFxO</a> <a href="https://t.co/5rTtqdErDP">pic.twitter.com/5rTtqdErDP</a></p>&mdash; cody (@codycollier) <a href="https://x.com/codycollier/status/2124505859883716918?ref_src=twsrc%5Etfw">November 22, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Collier&#8217;s original November 22 demonstration, reported by MacRumors and Macworld. The developer says the normal speakers are muted. <a href="https://twitter.com/codycollier/status/2124505859883716918">View original.</a></figcaption></figure>



<h2 class="wp-block-heading">A click is already a mechanical waveform</h2>



<p class="wp-block-paragraph">Apple&#8217;s <a href="https://support.apple.com/en-us/102309">Force Touch documentation</a> explains that supported trackpads detect pressure and produce haptic feedback. Unlike a conventional hinged button, the assembly can simulate the sensation of clicking through controlled mechanical forces. In a <a href="https://www.ifixit.com/News/7084/force-touch-track-pad">2015 teardown</a>, iFixit identified electromagnetic actuators interacting with a metal rail beneath the trackpad. Later designs may differ in construction, but the underlying principle remains mechanical actuation.</p>



<p class="wp-block-paragraph">An actuator converts electrical energy into motion. When a solid surface oscillates, its movement displaces surrounding air and creates pressure variations. Those variations become audible if their frequencies and amplitudes fall within a listener&#8217;s hearing range. A purpose-built loudspeaker optimizes that process; a trackpad instead prioritizes tactile response.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/x3B3bHt8ya8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">iFixit&#8217;s original March 2015 examination of Force Touch hardware, providing historical engineering context. <a href="https://www.youtube.com/watch?v=x3B3bHt8ya8">View original.</a></figcaption></figure>



<h2 class="wp-block-heading">How software turns vibration into speech</h2>



<p class="wp-block-paragraph">According to the <a href="https://github.com/os6/nospeaker">project&#8217;s source repository</a>, the program starts with synthesized speech produced by macOS. It analyzes the recording in 10-millisecond intervals, estimating pitch, amplitude and two dominant vocal resonances called formants. Formants are spectral peaks shaped by the vocal tract and help distinguish vowel sounds. By selecting a small subset of the original spectrum, the software can create a recognizable approximation without reconstructing the entire waveform.</p>



<p class="wp-block-paragraph">NO SPEAKER sends vibration instructions through the private MultitouchSupport framework. Its author reports frequencies reaching approximately 4 kHz, with particularly clear output near 1 kHz. A 1 kHz oscillation completes one cycle every millisecond; at 4 kHz, the period is one-quarter of a millisecond. Mechanical resonances affect which frequencies the surface can reproduce effectively.</p>



<h2 class="wp-block-heading">Why two tones can outperform three</h2>



<p class="wp-block-paragraph">The developer found that using two dominant resonances rather than three produced clearer speech in a reported listening comparison. A limited actuator must distribute its available drive among multiple components. Reducing the number of simultaneous tones can preserve the most perceptually useful information. The result resembles a robotic voice rather than ordinary high-fidelity audio.</p>



<p class="wp-block-paragraph">Related hardware and software coverage includes <a href="https://bitcoinversus.tech/2026/11/06/apple-14-inch-m6-macbook-pro-november-6-2026-1999/">Apple&#8217;s MacBook Pro update</a>, <a href="https://bitcoinversus.tech/2026/10/29/steve-jobs-rejected-touchscreen-macs-apple-releases-one/">the evolution of Mac input interfaces</a>, <a href="https://bitcoinversus.tech/2026/11/25/7-laptops-upgrade-processor-modular-mnt-framework-teres-linux-2026/">modular laptop hardware</a> and <a href="https://bitcoinversus.tech/2026/11/22/20c-open-source-modular-6502-computer-bus-arduino-learning-2026/">open computer architectures</a>.</p>



<h2 class="wp-block-heading">An experiment, not a replacement speaker</h2>



<p class="wp-block-paragraph">The developer reports successful testing on an Apple Silicon Mac and an Intel Mac. Older macOS versions and external Magic Trackpads have not been comprehensively tested. The private framework can change without notice, and although the project says it limits actuator strength, long-term wear under repeated acoustic use remains unmeasured. <a href="https://www.macrumors.com/2026/11/23/macbook-trackpad-turns-into-a-speaker/">MacRumors</a> also notes that the application cannot serve as a general audio output device. Review the source before executing third-party software.</p>



<p class="wp-block-paragraph">The engineering insight extends beyond laptops. A component&#8217;s physical capabilities can exceed its advertised function, provided software can control its behavior. Researchers exploring haptic communication, embedded diagnostics and accessible interfaces may find value in the principle, even when a conventional speaker remains the better practical choice.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
