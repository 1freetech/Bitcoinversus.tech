---
post_id: 14542
title: "How to Use SSH for Remote Access to Ubuntu from Windows"
published: "2025-09-23T06:43:23"
modified: "2026-09-28T22:40:20"
canonical_url: "https://bitcoinversus.tech/2025/09/23/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows-2/"
status: publish
categories: [5812,34922710,2509703,27318186]
featured_media: 14439
---


<p class="wp-block-paragraph">Secure Shell, commonly known as SSH, is a cryptographic network protocol used to establish secure and encrypted communication between two systems over an unsecured network. </p>



<p class="wp-block-paragraph">It allows users to remotely access and control another computer, typically through a command-line interface. </p>



<p class="wp-block-paragraph">SSH ensures that all data, including login credentials and command outputs, are encrypted to prevent interception by unauthorized parties. </p>



<p class="wp-block-paragraph">It is widely used for secure system administration, file transfers, and remote execution of commands in both personal and enterprise environments</p>



<p class="wp-block-paragraph">In this setup, the <a href="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/">Ubuntu</a> laptop functions as the <a href="https://bitcoinversus.tech/2025/03/08/understanding-network-ports-and-their-importance-in-the-it-industry/">SSH</a> server, while the <a href="https://bitcoinversus.tech/2024/11/20/command-3-ping-windows-os/">Windows computer</a> acts as the SSH client. </p>



<p class="wp-block-paragraph">The <a href="https://bitcoinversus.tech/2025/01/23/how-to-set-up-a-flask-api-server-for-application-control/">server</a> is the machine that runs the OpenSSH service and listens for incoming connection requests, allowing remote users to securely log in and manage the system. </p>



<p class="wp-block-paragraph">The client, in this case the Windows machine, initiates the connection using the SSH protocol and authenticates with the server&#8217;s IP address and user credentials. </p>



<p class="wp-block-paragraph">This client-server structure is fundamental to <a href="https://bitcoinversus.tech/2025/03/08/understanding-network-ports-and-their-importance-in-the-it-industry/">secure shell communication</a>, enabling remote access and control between devices on the same network. </p>



<p class="wp-block-paragraph">Understanding this relationship is key to configuring and using SSH effectively for system administration or remote development.</p>



<p class="wp-block-paragraph">To remotely access an Ubuntu system from a Windows laptop using SSH, several configuration steps must be completed on the Ubuntu side first. </p>



<p class="wp-block-paragraph">Begin by installing the OpenSSH server package on the Ubuntu laptop using the command <code>sudo apt install openssh-server</code>: </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="585" height="179" data-attachment-id="14423" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/screenshot-from-2025-07-28-11-12-34/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?fit=585%2C179&amp;ssl=1" data-orig-size="585,179" data-comments-opened="1" data-image-title="Screenshot from 2025-07-28 11-12-34" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?fit=585%2C179&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?resize=585%2C179&#038;ssl=1" alt="" class="wp-image-14423" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?w=585&amp;ssl=1 585w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?resize=125%2C38&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/screenshot-from-2025-07-28-11-12-34.png?resize=300%2C92&amp;ssl=1 300w" sizes="auto, (max-width: 585px) 100vw, 585px" /></figure>



<p class="wp-block-paragraph">This package allows the system to accept incoming SSH connections. </p>



<p class="wp-block-paragraph">Once installed, the SSH service must be enabled to start automatically on system boot using &#8220;<code>sudo systemctl enable ssh</code>,&#8221; </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="655" height="120" data-attachment-id="14428" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/image-211/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?fit=655%2C120&amp;ssl=1" data-orig-size="655,120" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?fit=655%2C120&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?resize=655%2C120&#038;ssl=1" alt="" class="wp-image-14428" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?w=655&amp;ssl=1 655w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?resize=125%2C23&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-1.png?resize=300%2C55&amp;ssl=1 300w" sizes="auto, (max-width: 655px) 100vw, 655px" /></figure>



<p class="wp-block-paragraph">followed by <code>sudo systemctl start ssh</code> to launch the service immediately. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="555" height="177" data-attachment-id="14427" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/image-210/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?fit=555%2C177&amp;ssl=1" data-orig-size="555,177" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?fit=555%2C177&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?resize=555%2C177&#038;ssl=1" alt="" class="wp-image-14427" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?w=555&amp;ssl=1 555w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?resize=125%2C40&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image.png?resize=300%2C96&amp;ssl=1 300w" sizes="auto, (max-width: 555px) 100vw, 555px" /></figure>



<p class="wp-block-paragraph">To verify that SSH is actively running, use the command <code>systemctl status ssh</code>, which should return an “active (running)” status:</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="655" height="120" data-attachment-id="14431" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/image-213/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?fit=655%2C120&amp;ssl=1" data-orig-size="655,120" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?fit=655%2C120&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?resize=655%2C120&#038;ssl=1" alt="" class="wp-image-14431" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?w=655&amp;ssl=1 655w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?resize=125%2C23&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-3.png?resize=300%2C55&amp;ssl=1 300w" sizes="auto, (max-width: 655px) 100vw, 655px" /></figure>



<p class="wp-block-paragraph">After ensuring the SSH service is operational, determine the IP address of the Ubuntu machine by running the command <code>ip a</code>. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="655" height="192" data-attachment-id="14432" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/image-214/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?fit=655%2C192&amp;ssl=1" data-orig-size="655,192" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?fit=655%2C192&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?resize=655%2C192&#038;ssl=1" alt="" class="wp-image-14432" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?w=655&amp;ssl=1 655w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?resize=125%2C37&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/image-4.png?resize=300%2C88&amp;ssl=1 300w" sizes="auto, (max-width: 655px) 100vw, 655px" /></figure>



<p class="wp-block-paragraph">Look for the address listed under the active network interface, typically something like <code>wlp2s0</code> for Wi-Fi. </p>



<p class="wp-block-paragraph">In this case, the valid IP was <code>192.168.12.</code>xx. This is the address used for connecting remotely. </p>



<p class="wp-block-paragraph">From the Windows laptop, open PowerShell and run the command <code>ssh username@192.168.12.</code>xx, where <code><em><strong>username</strong></em></code> is the Ubuntu username. </p>



<p class="wp-block-paragraph">The first time you connect, you’ll be prompted to accept the device’s SSH key fingerprint and enter the Ubuntu user’s password. </p>



<p class="wp-block-paragraph">Once authenticated, the terminal grants access to the Ubuntu shell, confirming that the SSH connection is successful.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="753" height="741" data-attachment-id="14418" data-permalink="https://bitcoinversus.tech/2025/08/17/how-to-use-ssh-for-remote-access-to-ubuntu-from-windows/ssh-remote-connection/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?fit=753%2C741&amp;ssl=1" data-orig-size="753,741" data-comments-opened="1" data-image-title="ssh remote connection" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?fit=753%2C741&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?resize=753%2C741&#038;ssl=1" alt="" class="wp-image-14418" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?w=753&amp;ssl=1 753w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?resize=125%2C123&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/08/ssh-remote-connection.png?resize=300%2C295&amp;ssl=1 300w" sizes="auto, (max-width: 753px) 100vw, 753px" /></figure>



<p class="wp-block-paragraph">This setup allows full remote control over the Ubuntu system from the Windows machine, useful for managing tasks, executing scripts, or even building a lightweight local server simulation.</p>



<p class="wp-block-paragraph">Congratulations, you now know how to communicate with servers in a secure manner via the <a href="https://bitcoinversus.tech/2025/03/08/understanding-network-ports-and-their-importance-in-the-it-industry/">secure shell</a> protocol. </p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/lMMOUSRPfJc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
