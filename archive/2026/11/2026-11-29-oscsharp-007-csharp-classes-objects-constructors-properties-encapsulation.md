---
post_id: 37690
title: "OSC#.007: C# Classes and Objects — Constructors, Properties and Encapsulation"
date: "2026-11-29T18:49:01"
modified: "2026-12-12T08:23:06"
permalink: "https://bitcoinversus.tech/2026/11/29/oscsharp-007-csharp-classes-objects-constructors-properties-encapsulation/"
categories: [44329,5812,2509703,6]
featured_media: 49331
status: publish
public_body_sha256: "03618fb0c507d97faf9bab3d01a0af008df2e021b50128b7f00827e0c0f48153"
---

<p class="wp-block-paragraph">A C# class defines a reusable type that groups data and operations. An object is an instance of that type, with its own state. For infrastructure software, a class can represent a fictional ASIC inventory record without controlling real mining equipment. OSC#.007 extends <a href="https://bitcoinversus.tech/2026/11/19/oscsharp-006-csharp-methods-parameters-return-values-overloading/">OSC#.006: Methods and Parameters</a> from reusable operations to reusable types.</p>

<p class="wp-block-paragraph"><em>Cover photograph: Programming code — Martin Vorel, CC BY-SA 4.0. <a href="https://creativecommons.org/licenses/by-sa/4.0/">License</a>. Contextual photograph, not the lesson experiment.</em></p>



<h2 class="wp-block-heading">Prerequisites and objectives</h2>

<p class="wp-block-paragraph">Install a supported .NET SDK in a local practice environment. Review <a href="https://bitcoinversus.tech/2026/10/09/oscsharp-001-dotnet-sdk-compiler-install-verify-create-build-run-csharp-toolchain/">OSC#.001: The .NET Toolchain</a> and <a href="https://bitcoinversus.tech/2026/10/14/oscsharp-002-csharp-variables-built-in-types-var-const/">OSC#.002: Built-In Types</a>.</p>

<ul class="wp-block-list"><li>Distinguish a class, object and reference variable.</li><li>Construct independent instances using a constructor and new.</li><li>Explain encapsulation through public getters, private setters and validation.</li><li>Predict how reference assignment affects shared object state.</li><li>Run a local console exercise and reason about invalid input.</li></ul>

<h2 class="wp-block-heading">Classes, objects and reference semantics</h2>

<p class="wp-block-paragraph">According to <a href="https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/tutorials/classes">Microsoft Learn&#8217;s classes and objects tutorial</a>, classes organize related data and behavior. A class declaration supplies the type definition; creating an instance with <code>new</code> invokes a constructor. Each instance normally maintains its own instance fields. A variable of a class type contains a reference rather than the object&#8217;s entire contents. Assigning one reference to another variable does not clone the object. Both references can designate the same instance.</p>

<p class="wp-block-paragraph">The architecture of the exercise separates an application entry point from a model type. Program creates objects and requests operations. MinerRecord stores an identity and fictional wattage and checks permitted state changes. A static member belongs to the type rather than an individual instance; an instance method operates on the object used to invoke it.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/0QUgvfuKvWU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Video: Microsoft Developer, C# Fundamentals for Beginners. The Understanding Classes segment begins at 4:04:51. <a href="https://www.youtube.com/watch?v=0QUgvfuKvWU&amp;t=14691s">Watch the classes segment</a>. The source identity was checked; in-page playback has not been independently tested.</em></p>

<h2 class="wp-block-heading">Constructors and encapsulation</h2>

<p class="wp-block-paragraph">A constructor has the class name and no return type. It initializes an instance and may reject invalid arguments before construction completes. An auto-implemented property supplies accessor syntax and compiler-generated backing storage. In the sample, Name has a public getter and is assigned inside the constructor. Watts exposes a public getter and a private setter. UpdateWatts rejects negative input before changing state. Encapsulation reduces accidental misuse; it is not authentication or an authorization boundary. A nonnegative teaching value alone cannot establish an acceptable electrical operating range.</p>

<p class="wp-block-paragraph">Microsoft&#8217;s <a href="https://learn.microsoft.com/en-us/training/paths/implement-classes-properties-and-methods/">training on classes, properties and methods</a> provides further accessor examples. For review of conditional validation, revisit <a href="https://bitcoinversus.tech/2026/11/08/oscsharp-005-csharp-control-flow-conditions-switch-loops/">OSC#.005: Conditions and Loops</a>.</p>

<h2 class="wp-block-heading">Local console lab</h2>

<p class="wp-block-paragraph">Create a fresh console project in a directory dedicated to practice. The following commands create and run local files only:</p>

<pre style="max-width:100%;white-space:pre-wrap;background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;color:inherit"><code>dotnet --version
dotnet new console -n MinerClassLab
cd MinerClassLab
# Replace Program.cs with the complete program below.
dotnet run</code></pre>

<p class="wp-block-paragraph">Replace Program.cs with the following complete program:</p>

<pre style="max-width:100%;white-space:pre-wrap;background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;color:inherit"><code>using System;

public sealed class MinerRecord
{
    public string Name { get; }
    public int Watts { get; private set; }

    public MinerRecord(string name, int watts)
    {
        if (string.IsNullOrWhiteSpace(name))
            throw new ArgumentException("Name required", nameof(name));

        Name = name;
        UpdateWatts(watts);
    }

    public void UpdateWatts(int watts)
    {
        if (watts &lt; 0)
            throw new ArgumentOutOfRangeException(nameof(watts));

        Watts = watts;
    }
}

internal static class Program
{
    public static void Main()
    {
        var a = new MinerRecord("Lab-A", 3000);
        var b = new MinerRecord("Lab-B", 3200);
        MinerRecord alias = a;

        alias.UpdateWatts(2800);

        if (a.Watts != 2800 || b.Watts != 3200)
            throw new InvalidOperationException("State check failed");

        try
        {
            a.UpdateWatts(-1);
            throw new InvalidOperationException("Validation failed");
        }
        catch (ArgumentOutOfRangeException)
        {
            if (a.Watts != 2800)
                throw new InvalidOperationException("State changed");
        }

        Console.WriteLine($"{a.Name}: {a.Watts} W");
        Console.WriteLine($"{b.Name}: {b.Watts} W");
    }
}</code></pre>

<p class="wp-block-paragraph">The following output is expected if the SDK compiles the program and all checks succeed:</p>

<pre style="max-width:100%;white-space:pre-wrap;background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;color:inherit"><code>Lab-A: 2800 W
Lab-B: 3200 W</code></pre>

<p class="wp-block-paragraph">The assignment to alias does not create a second MinerRecord. Updating alias changes a, while b remains independent. A negative update raises an exception before the property changes. The sample has no network access, hardware interface or external package dependency. Compilation and execution were not independently performed in the publication preparation environment.</p>

<h2 class="wp-block-heading">Additional instructional video</h2>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Z5JS36NlJiU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>

<p class="wp-block-paragraph"><em>Video: .NET, C# for Beginners full course. <a href="https://www.youtube.com/watch?v=Z5JS36NlJiU&amp;t=5670s">Objects and classes chapter at 1:34:30</a>. Source identity and chapter verified; in-page playback remains untested. A separate official instructional resource is <a href="https://learn.microsoft.com/en-us/shows/csharp-fundamentals-for-absolute-beginners/understanding-classes">Microsoft Learn: Understanding Classes</a>.</em></p>

<h2 class="wp-block-heading">Exercises and knowledge check</h2>

<ul class="wp-block-list"><li>Create a third MinerRecord. Confirm that changing its Watts leaves a and b unchanged.</li><li>Predict the output if alias is reassigned to b before calling UpdateWatts(2800).</li><li>Attempt to assign a.Watts directly from Main. Explain the compiler rejection.</li><li>Construct an object with a blank name. Identify the expected exception and why it is useful.</li><li>Explain why negative-value rejection is insufficient for live ASIC power control.</li></ul>

<h2 class="wp-block-heading">Answer key</h2>

<ul class="wp-block-list"><li>Each new instance has separate state; only the third record changes.</li><li>A remains 3000 W; B becomes 2800 W. The original assertion would fail.</li><li>The setter is private and inaccessible from Program.</li><li>ArgumentException; the constructor prevents a blank identifier.</li><li>Actual limits require manufacturer specifications, verified telemetry, authorization, and operational safeguards.</li></ul>

<h2 class="wp-block-heading">Conclusion</h2>

<p class="wp-block-paragraph">Classes allow software to represent related state and behavior through a defined contract. Constructors establish initial state, properties expose selected data, and methods enforce controlled changes. Reference identity explains why two variables may address the same object. These concepts prepare the learner for inheritance, interfaces and more complex infrastructure models.</p>

<h2 class="wp-block-heading">References</h2>

<ul class="wp-block-list"><li><a href="https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/tutorials/classes">Microsoft Learn — Classes and objects tutorial</a></li><li><a href="https://learn.microsoft.com/en-us/training/modules/get-started-classes-objects/">Microsoft Learn — Get started with classes and objects</a></li><li><a href="https://learn.microsoft.com/en-us/training/paths/implement-classes-properties-and-methods/">Microsoft Learn — Implement classes, properties and methods</a></li></ul>

<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Optional BitcoinVersus.Tech donation QR" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Optional BitcoinVersus.Tech donation QR. Confirm recipient and amount before sending.</figcaption></figure>

<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on BitcoinVersus.Tech is Verifiably True. Educational examples do not replace certified controls or site safety procedures.</em></p>