---
title: "Windows Command #43 – sc failure (Windows OS)"
date: 2026-10-10
published: "2026-10-10T20:42:22"
modified: "2026-10-10T20:42:22"
wordpress_post_id: 23411
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/10/10/windows-command-43-sc-failure-windows-os/"
featured_media_id: 23410
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong><code>sc failure</code> configures the recovery actions Windows can take when a service fails.</strong> This lesson follows <a href="https://bitcoinversus.tech/2026/10/09/windows-command-42-sc-delete-windows-os/">Windows Command #42 – sc delete</a> and continues the Service Control Manager command sequence.</p>
<h2 class="wp-block-heading">What the command does</h2>
<p class="wp-block-paragraph">Windows services can stop unexpectedly because of application faults, dependencies, or system conditions. With <code>sc.exe failure</code>, an administrator can specify actions such as restarting a service, running a command, or rebooting the computer after particular failures. It changes recovery settings; it does not repair the underlying fault.</p>
<h2 class="wp-block-heading">Read the existing recovery policy first</h2>
<p class="wp-block-paragraph">Open an elevated Command Prompt and run <code>sc.exe qfailure "Spooler"</code> to inspect the Print Spooler service recovery settings. Reading settings does not change them. For service configuration, review <a href="https://bitcoinversus.tech/2026/10/08/windows-command-38-sc-qc-windows-os/">Windows Command #38 – sc qc</a>.</p>
<h2 class="wp-block-heading">Syntax</h2>
<p class="wp-block-paragraph">The basic pattern is <code>sc.exe failure SERVICE_NAME reset= SECONDS actions= ACTIONS</code>. Note that <strong>the space after each equals sign is required</strong> by the <code>sc.exe</code> option syntax. In PowerShell, use <code>sc.exe</code>, not <code>sc</code>, to avoid ambiguity with aliases in some environments.</p>
<h2 class="wp-block-heading">Practical example</h2>
<p class="wp-block-paragraph">For a <strong>disposable test service you administer</strong>, an example recovery configuration is <code>sc.exe failure DemoService reset= 86400 actions= restart/60000/restart/60000/none/0</code>. It specifies a one-day failure-count reset interval, a restart after 60 seconds for each of the first two failures, and no action on the third. <strong>Do not run this against a production service without an approved change plan.</strong></p>
<p class="wp-block-paragraph">Confirm the settings with <code>sc.exe qfailure DemoService</code>. The service account, recovery configuration, and restart rights must permit the action. The reset interval controls the failure count; it is not the delay before a restart.</p>
<h2 class="wp-block-heading">Important safety details</h2>
<ul class="wp-block-list"><li>Do not configure repeated automatic restarts as a substitute for root-cause analysis.</li><li>Service failure actions normally concern service failures rather than every intentional administrative stop.</li><li>Recovery behavior can depend on whether failure actions on non-crash failures are enabled; inspect <code>sc.exe qfailureflag SERVICE_NAME</code> and consult the Windows documentation before changing that policy.</li><li>A restart action can interrupt users or dependent workloads. Review service dependencies and change windows first.</li><li>Record the original settings before modification so you can restore them.</li></ul>
<h2 class="wp-block-heading">Exercises</h2>
<ol class="wp-block-list"><li>Open Command Prompt as an administrator and identify a noncritical test service you are authorized to inspect.</li><li>Run <code>sc.exe qfailure SERVICE_NAME</code> and record the existing recovery actions.</li><li>Explain what <code>reset= 86400</code> means.</li><li>Write, but do not execute, a command to restart a test service once after 30 seconds and then take no action.</li><li>Describe how you would verify the new settings and safely roll them back.</li></ol>
<h2 class="wp-block-heading">Knowledge check and answer guide</h2>
<p class="wp-block-paragraph"><strong>1. What does <code>sc failure</code> configure?</strong> Service failure recovery actions. <strong>2. Which command reads the configuration?</strong> <code>sc.exe qfailure SERVICE_NAME</code>. <strong>3. What does <code>restart/30000</code> mean?</strong> Restart the service after a 30,000-millisecond (30-second) delay. <strong>4. Why avoid testing on a critical service?</strong> Recovery changes can trigger disruptive restarts and hide underlying faults. <strong>5. Why use <code>sc.exe</code> in PowerShell?</strong> It explicitly invokes the Windows Service Control executable.</p>
<h2 class="wp-block-heading">Further reading</h2>
<p class="wp-block-paragraph">Consult the official <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-failure">Microsoft sc failure reference</a> and <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-qfailure">Microsoft sc qfailure reference</a>. For the broader context of service states, startup types, and dependencies, see <a href="https://bitcoinversus.tech/2026/10/10/ositc-005-windows-services-fundamentals-service-control-manager-startup-types-dependencies-services-msc-and-verification/">Windows Services Fundamentals</a>.</p>