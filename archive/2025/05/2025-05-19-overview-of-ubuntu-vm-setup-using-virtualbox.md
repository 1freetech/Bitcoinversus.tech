---
post_id: 11670
title: "Ubuntu Virtual Machine Setup (VirtualBox Edition)"
published: "2025-05-19T08:50:00"
modified: "2025-03-30T20:41:30"
canonical_url: "https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/"
status: publish
categories: [34922710,2509703,27318186]
featured_media: 11699
---


<p class="wp-block-paragraph">Setting up an Ubuntu <a href="https://bitcoinversus.tech/2025/02/20/cloud-computing-and-the-role-of-hypervisors-in-virtualization/">Virtual Machine</a> (VM) using Oracle VirtualBox begins with downloading the latest ISO file from Ubuntu’s official site.</p>



<p class="wp-block-paragraph">For Ubuntu 24.04, users typically select the desktop version compatible with their hardware architecture, commonly &#8220;amd64.&#8221; </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Hva8lsV2nTk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">After downloading, users open Oracle VirtualBox, create a new VM, name it, select the Linux operating system type, and choose &#8220;Ubuntu (64-bit)&#8221; as the specific version.</p>



<p class="wp-block-paragraph"><strong>Commands Used During Installation</strong></p>



<p class="wp-block-paragraph">Once the graphical installation is complete, users often execute <code>sudo apt update</code> and <code>sudo apt upgrade</code> to keep the VM current. Troubleshooting commands such as <code>dmesg</code> to review kernel logs and inspection of the system logs at <code>/var/log/syslog</code> are frequently used to address any installation or boot errors.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="906" height="650" data-attachment-id="11677" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/screenshot-from-2025-03-29-22-29-42/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?fit=906%2C650&amp;ssl=1" data-orig-size="906,650" data-comments-opened="1" data-image-title="Screenshot from 2025-03-29 22-29-42" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?fit=906%2C650&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?resize=906%2C650&#038;ssl=1" alt="" class="wp-image-11677" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?w=906&amp;ssl=1 906w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?resize=125%2C90&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?resize=300%2C215&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-29-42.png?resize=768%2C551&amp;ssl=1 768w" sizes="auto, (max-width: 906px) 100vw, 906px" /></figure>



<p class="wp-block-paragraph"><strong>Detailed VM Configuration Steps</strong></p>



<p class="has-small-font-size wp-block-paragraph">After initiating the VM creation, opt to bypass &#8220;Unattended Install&#8221; to manually customize the installation.</p>



<p class="has-small-font-size wp-block-paragraph">Key configurations involve assigning sufficient RAM, allocating adequate storage space, and critically, setting the graphics controller to &#8220;VMSVGA&#8221; within VirtualBox’s display settings. </p>



<p class="has-small-font-size wp-block-paragraph">This particular setting improves compatibility with Ubuntu’s graphics infrastructure, effectively addressing common graphical boot issues.</p>



<p class="wp-block-paragraph"><strong>Fixing Common Graphical Boot Issues</strong></p>



<p class="wp-block-paragraph">Initially, despite correctly configuring the graphics controller and other VM settings, your VM continued showing the <code>vmwgfx unsupported hypervisor</code> error. </p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="565" data-attachment-id="11689" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/screenshot-from-2025-03-29-22-37-35/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?fit=1322%2C730&amp;ssl=1" data-orig-size="1322,730" data-comments-opened="1" data-image-title="Screenshot from 2025-03-29 22-37-35" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?fit=1024%2C565&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=1024%2C565&#038;ssl=1" alt="" class="wp-image-11689" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?w=1322&amp;ssl=1 1322w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=125%2C69&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=300%2C166&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=768%2C424&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=1024%2C565&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=1200%2C663&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-22-37-35.png?resize=1320%2C729&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">By specifically entering <strong>Safe Graphics Mode</strong> at boot, Ubuntu bypassed the problematic graphics driver temporarily. This allowed the VM to boot successfully and permanently correct the configuration via guest additions or permanent GRUB modifications.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1020" height="764" data-attachment-id="11691" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/bootscreen/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?fit=1020%2C764&amp;ssl=1" data-orig-size="1020,764" data-comments-opened="1" data-image-title="bootscreen" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?fit=1020%2C764&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=1020%2C764&#038;ssl=1" alt="" class="wp-image-11691" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?w=1020&amp;ssl=1 1020w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=300%2C225&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=768%2C575&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=800%2C600&amp;ssl=1 800w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=600%2C450&amp;ssl=1 600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=400%2C300&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/bootscreen.png?resize=200%2C150&amp;ssl=1 200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">Once these configurations are set correctly (especially Graphics Controller: <strong>VMSVGA</strong> and disabling <strong>3D acceleration</strong>), the VM will boot consistently without needing Safe Graphics Mode in future boots.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="190" data-attachment-id="11676" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/screenshot-from-2025-03-29-13-34-43/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?fit=1406%2C261&amp;ssl=1" data-orig-size="1406,261" data-comments-opened="1" data-image-title="Screenshot from 2025-03-29 13-34-43" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?fit=1024%2C190&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=1024%2C190&#038;ssl=1" alt="" class="wp-image-11676" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?w=1406&amp;ssl=1 1406w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=125%2C23&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=300%2C56&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=768%2C143&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=1024%2C190&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=1200%2C223&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-34-43.png?resize=1320%2C245&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph">Common errors, including messages like &#8220;vmwgfx seems to be running on an unsupported hypervisor,&#8221; are easily resolved by changing the graphics controller to &#8220;VMSVGA.&#8221;</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="336" height="138" data-attachment-id="11679" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/image-193/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?fit=336%2C138&amp;ssl=1" data-orig-size="336,138" data-comments-opened="1" data-image-title="image" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?fit=336%2C138&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?resize=336%2C138&#038;ssl=1" alt="" class="wp-image-11679" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?w=336&amp;ssl=1 336w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?resize=125%2C51&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/image-25.png?resize=300%2C123&amp;ssl=1 300w" sizes="auto, (max-width: 336px) 100vw, 336px" /></figure>



<p class="wp-block-paragraph">There may also be an instance in which you need to download the dnf package. If you need to download the dnf package you will see a terminal error with &#8216;dnf&#8217; in the response, as shown in the screen shot below:</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="868" height="629" data-attachment-id="11675" data-permalink="https://bitcoinversus.tech/2025/05/19/overview-of-ubuntu-vm-setup-using-virtualbox/screenshot-from-2025-03-29-13-26-52/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?fit=868%2C629&amp;ssl=1" data-orig-size="868,629" data-comments-opened="1" data-image-title="Screenshot from 2025-03-29 13-26-52" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?fit=868%2C629&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?resize=868%2C629&#038;ssl=1" alt="" class="wp-image-11675" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?w=868&amp;ssl=1 868w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?resize=125%2C91&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?resize=300%2C217&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2025/03/screenshot-from-2025-03-29-13-26-52.png?resize=768%2C557&amp;ssl=1 768w" sizes="auto, (max-width: 868px) 100vw, 868px" /></figure>



<p class="wp-block-paragraph">This step ensures optimal compatibility between VirtualBox&#8217;s graphics capabilities and the Ubuntu VM, providing a smoother, error-free graphical user experience upon boot.</p>



<p class="wp-block-paragraph">To complete the Ubuntu installation process, here are the key terminal commands you need to type:</p>



<ol class="wp-block-list">
<li class="has-small-font-size"><strong>Update the package list:</strong><br>bash<br>sudo apt update<br></li>



<li class="has-small-font-size"><strong>Install necessary software:</strong><br>bash<br>sudo apt install -y build-essential linux-headers-$(uname -r)<br></li>



<li class="has-small-font-size"><strong>Insert Guest Additions CD:</strong><br>
<ul class="wp-block-list">
<li>Go to the Devices menu in VirtualBox and select &#8220;Insert Guest Additions CD&#8221;.</li>



<li>If nothing happens, open the CD image by clicking on it in the dock, right-click on <code>autorun.sh</code>, and select &#8220;Run as a Program&#8221;.</li>
</ul>
</li>



<li class="has-small-font-size"><strong>Set the hostname:</strong><br>bash<br>sudo hostnamectl set-hostname dbhost1.localnet.com<br></li>
</ol>



<p class="wp-block-paragraph">These commands will help you set up and configure your Ubuntu virtual machine as shown in the video.</p>



<p class="wp-block-paragraph">Quick Recap:</p>



<p class="wp-block-paragraph">Adjusting the VirtualBox settings step-by-step helped solve the graphics issue. </p>



<p class="wp-block-paragraph">Selecting <strong>VMSVGA</strong> and turning off 3D acceleration fixed most of the boot errors. </p>



<p class="wp-block-paragraph">Booting Ubuntu once in Safe Graphics Mode showed us exactly where the problem was. </p>



<p class="wp-block-paragraph">Congratulations! Now your Ubuntu VM is ready for smooth, trouble-free operation!</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please </sup></em></strong><a href="https://www.gofundme.com/f/support-bitcoin-mining-data-centers-for-everyone"><strong><em><sup>donate here</sup></em></strong></a></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>

