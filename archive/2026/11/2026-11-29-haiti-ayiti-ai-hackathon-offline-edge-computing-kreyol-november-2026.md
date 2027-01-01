---
post_id: 37756
title: "Haiti’s 2026 AI Hackathon Targets Offline Computing and Haitian Creole Voice Technology"
date: "2026-11-29T19:10:10"
modified: "2026-12-29T14:27:22"
permalink: "https://bitcoinversus.tech/2026/11/29/haiti-ayiti-ai-hackathon-offline-edge-computing-kreyol-november-2026/"
categories: [12374,6]
featured_media: 63968
status: publish
public_body_sha256: "c29f6e31c3df14f05cb0f8fbd2e86cb285f14941d945720a16b2c25963860a82"
---


<p class="wp-block-paragraph">Haiti&#8217;s second Ayiti AI Hackathon was scheduled for November 27–29, 2026, in Pétion-Ville. The <a href="https://hackathon.ayiti.ai/en">organizers&#8217; event page</a> describes a 48-hour development challenge emphasizing artificial intelligence that can function with intermittent connectivity, unreliable electricity and local language requirements. <a href="https://infolivehaiti.com/ayiti-ai-hackathon-deuxieme-edition-2026/">Infolive Haïti</a> reported a target of 30 teams, or up to 90 participants. Final attendance and winners were not independently confirmed at publication. Unlike <a href="https://bitcoinversus.tech/2026/11/29/ghana-national-ai-computing-centre-300-million-technology-program-november-2026/">Ghana&#8217;s national computing center proposal</a>, the Haitian initiative focuses on applications that can operate with limited infrastructure.</p>



<p class="wp-block-paragraph">Original social media announcement: <a href="https://fr.linkedin.com/posts/esih-ecole-sup%C3%A9rieure-d-infotronique-d-haiti_esih-ayitiai-hackathon-activity-7515171728549912576-_Jq_">École Supérieure d&#8217;Infotronique d&#8217;Haïti (ESIH) on LinkedIn</a>. The institution describes the planned event and training schedule. The original post is linked because interactive embedding was not independently verified.</p>



<h2 class="wp-block-heading">Deploying models closer to users</h2>



<p class="wp-block-paragraph">The <a href="https://hackathon.ayiti.ai/en/training">preparatory curriculum</a> scheduled four workshops from October 31 through November 21, including local inference, retrieval-augmented generation, speech interfaces and failure recovery. Participants were expected to demonstrate prototypes under simulated network or electrical interruption. The <a href="https://hackathon.ayiti.ai/en/guidelines">competition rules</a> require functioning demonstrations and disclosure of model, dataset and software dependencies.</p>



<p class="wp-block-paragraph">Edge inference executes a model on or near the user&#8217;s device, rather than transmitting every request to a remote server. Quantization can reduce memory requirements by representing weights with fewer bits. For example, storing one billion parameters at four bits each would require approximately 500 MB for the weights alone, excluding metadata, activations and runtime overhead. Lower precision does not automatically improve every workload: supported instructions, available memory and accuracy requirements matter. The distinction between cloud-dependent agents and local inference complements <a href="https://bitcoinversus.tech/2026/11/29/guatemala-zia-ai-agent-business-automation-190000-quetzales-fit-2026/">Guatemala&#8217;s ZIA business automation project</a>.</p>



<h2 class="wp-block-heading">AgriBot provides a concrete precedent</h2>



<p class="wp-block-paragraph">The organizers&#8217; <a href="https://www.ayiti.ai/en/projects">2025 project gallery</a> identifies AgriBot, developed by Team Crusaders, as the previous competition winner. Its agricultural image-classification model targets maize leaf disease recognition. The team&#8217;s <a href="https://huggingface.co/crusadersAI/agribot-maize-diagnosis">public model card</a> describes a MobileNetV2 feature extractor and logistic regression classifier, accepting 224 × 224 RGB images. Developers report 94% accuracy and an approximately 15 MB model footprint. The reported accuracy is not independently reproduced here and should not be interpreted as demonstrated field accuracy across Haitian farms.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1500" height="946" data-attachment-id="37753" data-permalink="https://bitcoinversus.tech/agribot-maize-common-rust-example/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?fit=1500%2C946&amp;ssl=1" data-orig-size="1500,946" data-comments-opened="1" data-image-title="Common corn rust symptoms — Daren Mueller" data-image-description="&lt;p&gt;Daren Mueller, Iowa State University, November 21 2012, CC BY 3.0 US, not AgriBot training data.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?fit=1024%2C646&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=1500%2C946&#038;ssl=1" alt="Common corn rust pustules on a maize leaf" class="wp-image-37753" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?w=1500&amp;ssl=1 1500w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=125%2C79&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=300%2C189&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=768%2C484&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=1024%2C646&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=1200%2C757&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/agribot-maize-common-rust-example.jpg?resize=1320%2C832&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Common corn rust, one of AgriBot&#8217;s target disease categories. <a href="https://commons.wikimedia.org/wiki/File:Puccinia_sorghi_Schwein._5465568.jpg">Daren Mueller / Iowa State University, November 21, 2012</a>, <a href="https://creativecommons.org/licenses/by/3.0/us/">CC BY 3.0 US</a>. Illustrative photograph from the United States, not an AgriBot training sample.</em></figcaption></figure>



<p class="wp-block-paragraph">Classification performance can deteriorate when lighting, camera quality or crop varieties differ from the training data. Field evaluation should include independent photographs, class-specific error rates and expert review. A confidence score should not be treated as a guaranteed probability of correct diagnosis. Related concerns about data quality and validation appear in <a href="https://bitcoinversus.tech/2026/11/29/guinea-bissau-dhis2-zenysis-ai-malaria-early-warning-october-2026/">Guinea-Bissau&#8217;s health analytics initiative</a>.</p>



<h2 class="wp-block-heading">Language accessibility and national research funding</h2>



<p class="wp-block-paragraph"><a href="https://www.station509.com/ayiti-ai-hackathon-2026-kreyol-elevenlabs/">Station509</a> reported that ElevenLabs supports a prize for Haitian Creole voice applications. Speech recognition converts audio into text, while speech synthesis generates audible output. Both require evaluation on representative speakers, dialects and noisy environments. The separate <a href="https://www.iadb.org/en/project/HA-T1339">IDB ProAI technical cooperation project</a> was approved in June 2025 with $300,000 in funding and remained in implementation in November 2026. The amount is not a hackathon prize or an announced GPU budget.</p>



<p class="wp-block-paragraph">Haiti&#8217;s central bank separately included AI and financial technology in its 2026 research funding call:</p>



<p class="wp-block-paragraph"><strong><a href="https://bitcoinversus.tech/wp-content/uploads/2026/11/haiti-brh-ai-research-funding-2026.pdf" target="_blank" rel="noopener noreferrer">Read the full PDF ↗</a></strong> — opens separately for full-page scrolling and zoom on mobile.</p>



<div data-wp-interactive="core/file" class="wp-block-file"><object data-wp-bind--hidden="!state.hasPdfPreview" hidden class="wp-block-file__embed" data="https://bitcoinversus.tech/wp-content/uploads/2026/11/haiti-brh-ai-research-funding-2026.pdf" type="application/pdf" style="width:100%;height:500px" aria-label="Embed of Bank of the Republic of Haiti: 2026 research funding call (PDF)."></object><a href="https://bitcoinversus.tech/wp-content/uploads/2026/11/haiti-brh-ai-research-funding-2026.pdf">Bank of the Republic of Haiti: 2026 research funding call (PDF)</a><a href="https://bitcoinversus.tech/wp-content/uploads/2026/11/haiti-brh-ai-research-funding-2026.pdf" class="wp-block-file__button wp-element-button" download>Download</a></div>



<p class="wp-block-paragraph">Unlike <a href="https://bitcoinversus.tech/2026/11/29/georgia-silk-cloud-nvidia-hgx-b300-ai-infrastructure-2027-october-2026/">Georgia&#8217;s announced B300 accelerator infrastructure</a>, Haiti&#8217;s development effort emphasizes software efficiency and accessibility. Evidence of progress would include tested applications, offline performance measurements and sustained deployment beyond the competition. No cryptocurrency mining facility is associated with the documented initiative.</p>



<p class="wp-block-paragraph">Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:Hills_of_Petion-Ville,_Haiti.jpg">Andrew Wiseman, Pétion-Ville, February 27, 2011</a>, cropped and resized, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>. Geographic context, not event footage. Credited still imagery, original social media and model documentation links, and a downloadable PDF replace untested interactive embeds.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support our independent research, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
