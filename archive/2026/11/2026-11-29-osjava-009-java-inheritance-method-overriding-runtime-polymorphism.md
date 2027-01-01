---
title: "OSJava.009: Java Inheritance, Method Overriding and Runtime Polymorphism"
date: 2026-11-29
published: "2026-11-29T11:08:56"
modified: "2026-12-12T08:23:36"
wordpress_post_id: 37018
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/osjava-009-java-inheritance-method-overriding-runtime-polymorphism/"
featured_media_id: 49331
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Inheritance allows a subclass, or child class, to specialize a superclass, or parent class. Polymorphism lets an application invoke a shared operation while the runtime selects the implementation belonging to the actual object. The preceding <a href="https://bitcoinversus.tech/2026/11/29/osjava-008-java-classes-objects-constructors-instance-state-encapsulation/">OSJava.008 classes and objects lesson</a> introduced constructors and encapsulation; the present lesson develops those ideas into a small inventory model.</p>


<p class="wp-block-paragraph"><em>Cover photograph: Programming code — Martin Vorel, CC BY-SA 4.0. <a href="https://creativecommons.org/licenses/by-sa/4.0/">License</a>. Contextual photograph, not the lesson experiment.</em></p>




<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>



<p class="wp-block-paragraph">Prerequisites: Java Development Kit (JDK) 21 or a compatible later JDK, familiarity with class definitions, constructors, arrays and <a href="https://bitcoinversus.tech/2026/11/18/osjava-007-java-methods-parameters-return-values-overloading-pass-by-value/">Java methods</a>. Use a local disposable working directory.</p>



<p class="wp-block-paragraph">After completing the lesson, learners should be able to (1) define a subclass and call a superclass constructor, (2) override an instance method safely (provide a compatible replacement for an operation called on an object), (3) predict runtime dispatch through a superclass reference, (4) distinguish overriding from overloading and static hiding, and (5) recognize when composition is preferable to inheritance.</p>



<h2 class="wp-block-heading">1. Superclasses, subclasses and constructor chains</h2>



<p class="wp-block-paragraph">A superclass defines a reusable type and its behavior. A subclass declares an is-a relationship using extends. Java classes have at most one direct superclass, although classes may implement multiple interfaces. A Switch is modeled as a Device, so a Device reference may refer to a Switch object. The Device class stores a private identifier; subclasses cannot directly access that private field. The inherited public id() method exposes the identifier without exposing mutable storage.</p>



<p class="wp-block-paragraph">Constructors are not inherited. In the sample, super(id) calls the Device constructor, which initializes the identifier. Under Java 21, an explicit superclass constructor call appears first in the subclass constructor. If no explicit call is present, Java attempts an implicit no-argument superclass constructor call; compilation fails if that constructor is inaccessible or unavailable.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/gc216ndOrb4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Inheritance and Polymorphism (Java Tutorial): subclassing and method overriding.</figcaption></figure>



<h2 class="wp-block-heading">2. Overriding and access rules</h2>



<p class="wp-block-paragraph">An override supplies a subclass implementation of an inherited instance method with a compatible signature and return type. Java permits a covariant reference return type, but an overriding method cannot narrow access or broaden checked exceptions beyond the permitted inherited contract. The @Override annotation asks the compiler to check that an override actually exists. A misspelling or accidental parameter change can otherwise create a different method. Final methods cannot be overridden, and private methods are not inherited.</p>



<h2 class="wp-block-heading">3. Dynamic dispatch and a local lab</h2>



<p class="wp-block-paragraph">Save the following example as DispatchLab.java in a new local directory. The array holds Device references, but its elements refer to two different concrete object types.</p>



<p class="wp-block-paragraph"><code>class Device {<br>&nbsp;&nbsp;&nbsp;&nbsp;private final String id;<br>&nbsp;&nbsp;&nbsp;&nbsp;Device(String id) { this.id = id; }<br>&nbsp;&nbsp;&nbsp;&nbsp;public String status() { return id + ": unknown"; }<br>&nbsp;&nbsp;&nbsp;&nbsp;public String id() { return id; }<br>}<br>class Switch extends Device {<br>&nbsp;&nbsp;&nbsp;&nbsp;Switch(String id) { super(id); }<br>&nbsp;&nbsp;&nbsp;&nbsp;@Override public String status() { return id() + ": link up"; }<br>}<br>class Server extends Device {<br>&nbsp;&nbsp;&nbsp;&nbsp;Server(String id) { super(id); }<br>&nbsp;&nbsp;&nbsp;&nbsp;@Override public String status() { return id() + ": ready"; }<br>}<br>public class DispatchLab {<br>&nbsp;&nbsp;&nbsp;&nbsp;public static void main(String[] args) {<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Device[] inventory = {new Switch("sw-01"), new Server("srv-01")};<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for (Device d : inventory) System.out.println(d.status());<br>&nbsp;&nbsp;&nbsp;&nbsp;}<br>}</code></p>



<p class="wp-block-paragraph">Compile: <code>javac DispatchLab.java</code>. Run: <code>java DispatchLab</code>. Expected output: <code>sw-01: link up</code> followed by <code>srv-01: ready</code>. The example was compiled and executed with javac 21.0.12.1, producing both lines.</p>



<p class="wp-block-paragraph">The compiler checks whether Device declares a callable status() operation. During execution, the JVM selects the overriding implementation according to the actual object. Consequently, the same source-level call produces different output for a Switch and a Server. A Device reference cannot directly call a method declared only on Switch without a suitable cast or pattern match. An invalid cast may fail at runtime with ClassCastException.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/jhDUxynEQRI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Coding with John: Java Polymorphism Fully Explained In 7 Minutes.</figcaption></figure>



<h2 class="wp-block-heading">4. Overloading, hiding and composition</h2>



<p class="wp-block-paragraph">Overloading means defining methods with different parameter lists. Selection uses compile-time argument types and applicable signatures. Overriding concerns instance behavior selected at runtime. A static method is associated with its declaring class; a same-signature static method in a subclass hides rather than overrides the inherited static method. Fields are also not dynamically dispatched. Prefer qualifying static calls with the declaring class name.</p>



<p class="wp-block-paragraph">Inheritance should model a stable is-a relationship and preserve the superclass contract. Composition instead represents a has-a relationship: a Server may contain a NetworkAdapter reference. A server is not a network adapter. Composition can reduce coupling by allowing an adapter implementation to be replaced without changing the server’s inheritance hierarchy.</p>



<h2 class="wp-block-heading">5. Safe workflow and exercises</h2>



<p class="wp-block-paragraph">Use a local JDK only. No production device connections, administrative privileges, real credentials or network changes are needed. The sample status strings are simulated data rather than live device telemetry. In production, an inventory implementation would need authorization, input validation, change control and tests before accessing real devices.</p>



<p class="wp-block-paragraph">Exercise A: Add a Router subclass whose constructor calls super(id) and whose status() returns the identifier followed by &#8220;: routing&#8221;. Add a Router to the array and predict the three lines. Exercise B: remove the parameter from super(id) and recompile; explain the error. Restore the original line. Exercise C: add status(int detail) to Switch, leaving status() unchanged; explain why the original Device loop does not call the overload. Exercise D: sketch a Server with a NetworkAdapter field and identify the relationship.</p>



<h2 class="wp-block-heading">Knowledge check and answer key</h2>



<p class="wp-block-paragraph">1. Does a subclass inherit superclass constructors? No. Constructors initialize objects and are not inherited; the subclass constructor invokes a superclass constructor explicitly or through an implicit no-argument call when one is available. 2. What decides which overridden instance method executes? The runtime class of the receiver object, meaning the object on which the method is invoked. A variable of the parent type can still refer to a child object. 3. Can a public overriding method become private? No. A replacement cannot restrict callers that could use the public method through the superclass. 4. Does a static method use ordinary instance-method dynamic dispatch? No. A static method belongs to a class; which hidden declaration is called follows the compile-time type or the class named at the call site. 5. Which relationship best represents a server containing a network adapter? Composition. A server has an adapter; it is not itself a kind of adapter.</p>



<p class="wp-block-paragraph">Exercise answers: A: sw-01: link up; srv-01: ready; then the router identifier followed by &#8220;: routing&#8221;. Each item responds using its own override when the method is called through the shared Device type. B: Device has no no-argument constructor, so the implicit parent-constructor call fails. The subclass must call an available constructor and supply its required argument. C: status(int) is an overload, a separate signature with an integer parameter. It does not override the zero-argument status() that the loop invokes. D: Server has a NetworkAdapter; store the adapter as a field rather than extending its class. That keeps networking hardware as a component that the server can use independently.</p>



<h2 class="wp-block-heading">Glossary and references</h2>



<p class="wp-block-paragraph">Superclass: parent class. Subclass: specialized class. Override: compatible replacement of inherited instance behavior. Dynamic dispatch: runtime method selection using the receiver’s actual class. Composition: building an object from collaborating components. Covariant return: a permitted narrower reference return type.</p>



<p class="wp-block-paragraph">Authoritative references: <a href="https://dev.java/learn/inheritance/">Dev.java inheritance</a>; <a href="https://docs.oracle.com/javase/tutorial/java/IandI/override.html">Oracle overriding and hiding</a>; <a href="https://docs.oracle.com/javase/tutorial/java/IandI/polymorphism.html">Oracle polymorphism</a>. Review <a href="https://bitcoinversus.tech/2026/11/07/osjava-006-java-arrays-indexing-bounds-copying/">OSJava.006 arrays</a> for the inventory array.</p>
