---
title: "OpenAMRobot 2.0 Combines Two Robot Arms With an Open-Source Mobile Platform"
date: 2026-11-25
published: "2026-11-25T20:12:29"
modified: "2026-12-17T07:36:15"
wordpress_post_id: 35463
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/openamrobot-2-open-source-dual-arm-mobile-robot-ros2-2026/"
featured_media_id: 35487
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A wheeled robot can carry a parcel across a warehouse, but retrieving objects from shelves requires a different combination of motion planning, perception and manipulation. Botshare&#8217;s <a href="https://github.com/openAMRobot">OpenAMRobot 2.0</a> project combines two robotic arms with a mobile base and a height-adjustable upper body. A November 2 developer update confirmed that the combined model had been integrated into its robotics software and run in simulation. Physical acceptance testing remains a separate milestone.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=rQ5obdNkIZE">OpenAMRobot’s virtual grocery-order simulation</a> illustrates the proposed picking workflow.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/rQ5obdNkIZE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Developer simulation: OpenAMRobot picking orders in a virtual grocery environment. The video is linked from the <a href="https://test.hackaday.io/project/206113-openamrobot-20-teach-a-robot-dont-program-it/log/252181-openamrobot-20-dual-arm-mobile-manipulator-rc1-on-20-november">project&#8217;s October 20 announcement</a>. It is not footage of a functioning warehouse installation.</p>



<p class="wp-block-paragraph">Featured image: <a href="https://test.hackaday.io/project/206113-openamrobot-20-teach-a-robot-dont-program-it">Botshare&#8217;s October 20 project simulation</a>, depicting a proposed grocery-order workflow, not a completed physical installation.</p>



<h2 class="wp-block-heading">Why the robot needs more than two arms</h2>



<p class="wp-block-paragraph">The proposed design uses two OpenArm 2.0 manipulators, each with seven degrees of freedom. A redundant joint arrangement allows an arm to approach an object from different configurations while maintaining an intended gripper pose. Both arms sit above a lift that extends their shoulder height from approximately one meter to 1.35 meters, according to the <a href="https://github.com/orgs/openAMRobot/discussions/27">development announcement</a>.</p>



<p class="wp-block-paragraph">Coordinating the base, lift and arms expands the space in which the robot can work. It also creates a planning problem: a movement that is safe for one arm may collide with the other arm, a shelf or the robot itself. MoveIt 2 helps calculate collision-aware trajectories, while Nav2 handles mobile navigation. The project&#8217;s <a href="https://github.com/openAMRobot/openamr-upperbody-sw">combined robot model</a> allows developers to experiment with those systems before constructing hardware. A <a href="https://docs.openamrobot.ai/assets/roadmap/robot.html">November 9 engineering snapshot</a> reports a Gazebo physics fault: odometry could report movement while the simulated base and lift remained stationary. Results relying solely on odometry require new validation.</p>



<h2 class="wp-block-heading">A computer for perception, a controller for motion</h2>



<p class="wp-block-paragraph">The published architecture assigns high-level processing to an NVIDIA Jetson Orin NX and base control to an STM32H723 microcontroller. Cameras and lidar provide environmental information, while motor controllers execute movement commands. Its specified 25.6-volt, 105-amp-hour lithium iron phosphate battery represents roughly 2.69 kWh of nominal stored energy. Actual operating time depends on average electrical consumption, usable battery capacity and duty cycle; no measured endurance figure was verified.</p>



<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
<div class="embed-reddit"><blockquote class="reddit-embed-bq" style="height:316px" ><a href="https://www.reddit.com/r/ROS/comments/1xmapeh/openamrobot_20_we_merged_the_combined_model_of_an/">OpenAMRobot 2.0: we merged the combined model of an open-source mobile base &#43; lift &#43; two OpenArm 2.0 arms (ROS 2, MoveIt, Gazebo)</a><br> by<a href="https://www.reddit.com/user/Active_Alps7581/">u/Active_Alps7581</a> in<a href="https://www.reddit.com/r/ROS/">ROS</a></blockquote><script async src="https://embed.reddit.com/widgets.js" charset="UTF-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">Developer community update: the combined model of the base, lift and dual arms. <a href="https://www.reddit.com/r/ROS/comments/1xmapeh/openamrobot_20_we_merged_the_combined_model_of_an/">Read the original Reddit discussion.</a></p>



<h2 class="wp-block-heading">Teaching a task rather than programming every movement</h2>



<p class="wp-block-paragraph">Botshare describes a learning workflow in which people demonstrate work and provide corrections. Imitation learning can use recorded observations and actions to train a policy that generates commands for new observations. Demonstrations still need appropriate coverage of variations in object position, lighting and grasping conditions. The project&#8217;s <a href="https://docs.openamrobot.ai/status/">status page</a> describes the embodied AI pipeline as experimental: dataset quality checks exist, while episode capture and policy execution remain skeleton implementations. A simulated demonstration does not establish reliable handling of unfamiliar objects or safe operation around people.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=i6PCJFTgUF8">Botshare’s earlier mobile-platform demonstration</a> provides context for the underlying robot platform.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/i6PCJFTgUF8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Botshare&#8217;s earlier mobile-platform demonstration, published before the dual-arm release.</p>



<h2 class="wp-block-heading">Open development and the remaining engineering gates</h2>



<p class="wp-block-paragraph">The developers identify MIT licensing for software, CERN-OHL-P-2.0 for hardware and CC BY 4.0 for documentation. Their <a href="https://github.com/openAMRobot/openamrobot-release/blob/main/README.md">release repository</a> describes versioned archives with pinned component commits and checksums, a useful foundation for reproducible engineering. It lists November 20 as a planned release-candidate date and December 18 as the planned final release. A published candidate tag and completed physical acceptance were not independently confirmed.</p>



<p class="wp-block-paragraph">OpenAMRobot complements our reporting on <a href="https://bitcoinversus.tech/2026/11/25/mips-actus-risc-v-robot-joint-motor-control-2026/">robot joint motor control</a>, <a href="https://bitcoinversus.tech/2026/11/25/universal-robots-inbolt-gen7-native-3d-vision-cb7-controller-2026/">integrated 3D vision</a>, <a href="https://bitcoinversus.tech/2026/11/25/ucla-phonebot-400-smartphone-walking-robot-2026/">smartphone-based humanoids</a> and <a href="https://bitcoinversus.tech/2026/11/25/ambarella-liquid-ai-lfm3-edge-processor-cvflow-november-2026/">edge AI processing</a>. The opportunity lies in making robotic hardware and software easier to reproduce and modify. The next evidence to watch is physical integration, repeatable manipulation performance and documented safety validation.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
