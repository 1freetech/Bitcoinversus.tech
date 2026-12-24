---
post_id: 16485
title: "How to Download Visual Studio Code via PowerShell: A Step-by-Step Guide"
published: "2026-04-25T06:10:37"
modified: "2026-09-27T19:05:56"
canonical_url: "https://bitcoinversus.tech/2026/04/25/how-to-download-visual-studio-code-via-powershell-a-step-by-step-guide/"
status: publish
categories: [44329,2509703,6,27318186]
featured_media: 3641
---


<p class="wp-block-paragraph"></p>



<p class="wp-block-paragraph" style="text-transform:none">Downloading applications through the PowerShell terminal on <a href="https://bitcoinversus.tech/2023/12/20/microsofts-ai-expert-jaron-lanier-advocates-for-data-dignity-amid-bitcoin-revolution/">Windows</a> offers a streamlined method for obtaining software directly from the web. This guide provides a clear, step-by-step approach to using the <code>Invoke-WebRequest</code> command to download applications, using Visual Studio Code as an example.</p>



<h4 class="wp-block-heading"><strong>Step 1: Open PowerShell</strong></h4>



<p class="wp-block-paragraph" style="text-transform:none">First, launch PowerShell. You can do this by searching for &#8220;PowerShell&#8221; in the Start menu and selecting &#8220;Windows PowerShell.&#8221;</p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="237" height="179" data-attachment-id="3662" data-permalink="https://bitcoinversus.tech/screenshot-2024-06-28-185017-4/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?fit=237%2C179&amp;ssl=1" data-orig-size="237,179" data-comments-opened="1" data-image-title="Screenshot 2024-06-28 185017" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?fit=237%2C179&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?resize=237%2C179&#038;ssl=1" alt="" class="wp-image-3662" style="width:360px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?w=237&amp;ssl=1 237w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185017-1-edited-1.png?resize=200%2C150&amp;ssl=1 200w" sizes="auto, (max-width: 237px) 100vw, 237px" /></figure>



<h4 class="wp-block-heading"><strong>Step 2: Define the Source URL</strong></h4>



<p class="wp-block-paragraph" style="text-transform:none">Identify the URL of the application you want to download. Replace this URL with the appropriate link for the software you are downloading.</p>



<figure class="wp-block-image size-full is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="760" height="67" data-attachment-id="3658" data-permalink="https://bitcoinversus.tech/2024/06/28/how-to-download-applications-via-powershell-a-step-by-step-guide/screenshot-2024-06-28-185647-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?fit=760%2C67&amp;ssl=1" data-orig-size="760,67" data-comments-opened="1" data-image-title="Screenshot 2024-06-28 185647" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?fit=760%2C67&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?resize=760%2C67&#038;ssl=1" alt="" class="wp-image-3658" style="width:658px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?w=760&amp;ssl=1 760w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?resize=125%2C11&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185647-1.png?resize=300%2C26&amp;ssl=1 300w" sizes="auto, (max-width: 760px) 100vw, 760px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none"></p>



<p class="wp-block-paragraph" style="text-transform:none"><strong>Step 3: Define the Destination Path</strong><br>Next, specify where you want to save the downloaded file on your computer. For example:</p>



<figure class="wp-block-image size-full is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="680" height="62" data-attachment-id="3657" data-permalink="https://bitcoinversus.tech/2024/06/28/how-to-download-applications-via-powershell-a-step-by-step-guide/screenshot-2024-06-28-185701-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?fit=680%2C62&amp;ssl=1" data-orig-size="680,62" data-comments-opened="1" data-image-title="Screenshot 2024-06-28 185701" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?fit=680%2C62&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?resize=680%2C62&#038;ssl=1" alt="" class="wp-image-3657" style="width:724px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?w=680&amp;ssl=1 680w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?resize=125%2C11&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185701-1.png?resize=300%2C27&amp;ssl=1 300w" sizes="auto, (max-width: 680px) 100vw, 680px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none"><br>Make sure to replace &#8220;YourUsername&#8221; with your actual Windows username.</p>



<p class="wp-block-paragraph" style="text-transform:none"><strong>Step 4: Use Invoke-WebRequest to Download the File</strong><br>Execute the command in PowerShell:</p>



<figure class="wp-block-image size-full is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="527" height="60" data-attachment-id="3656" data-permalink="https://bitcoinversus.tech/2024/06/28/how-to-download-applications-via-powershell-a-step-by-step-guide/invokeweb-request/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?fit=527%2C60&amp;ssl=1" data-orig-size="527,60" data-comments-opened="1" data-image-title="invokeweb request" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?fit=527%2C60&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?resize=527%2C60&#038;ssl=1" alt="" class="wp-image-3656" style="width:659px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?w=527&amp;ssl=1 527w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?resize=125%2C14&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/invokeweb-request.png?resize=300%2C34&amp;ssl=1 300w" sizes="auto, (max-width: 527px) 100vw, 527px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none">This is how it will look in the PowerShell terminal:</p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="917" height="104" data-attachment-id="3659" data-permalink="https://bitcoinversus.tech/2024/06/28/how-to-download-applications-via-powershell-a-step-by-step-guide/screenshot-2024-06-28-185538/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?fit=917%2C104&amp;ssl=1" data-orig-size="917,104" data-comments-opened="1" data-image-title="Screenshot 2024-06-28 185538" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?fit=917%2C104&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?resize=917%2C104&#038;ssl=1" alt="" class="wp-image-3659" style="width:943px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?w=917&amp;ssl=1 917w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?resize=125%2C14&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?resize=300%2C34&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/screenshot-2024-06-28-185538.png?resize=768%2C87&amp;ssl=1 768w" sizes="auto, (max-width: 917px) 100vw, 917px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none"><strong>Step 5: After pressing Enter, a web request terminal will appear:</strong></p>



<figure class="wp-block-image size-large is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="576" height="71" data-attachment-id="3660" data-permalink="https://bitcoinversus.tech/2024/06/28/how-to-download-applications-via-powershell-a-step-by-step-guide/web-request-confirmation/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?fit=576%2C71&amp;ssl=1" data-orig-size="576,71" data-comments-opened="1" data-image-title="web request confirmation" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?fit=576%2C71&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?resize=576%2C71&#038;ssl=1" alt="" class="wp-image-3660" style="width:568px;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?w=576&amp;ssl=1 576w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?resize=125%2C15&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2024/06/web-request-confirmation.png?resize=300%2C37&amp;ssl=1 300w" sizes="auto, (max-width: 576px) 100vw, 576px" /></figure>



<p class="wp-block-paragraph" style="text-transform:none"><strong>Congratulations!</strong> You&#8217;ve just downloaded your first application through the PowerShell Terminal. </p>



<p class="wp-block-paragraph"></p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/nVmPKtpS91Q?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
