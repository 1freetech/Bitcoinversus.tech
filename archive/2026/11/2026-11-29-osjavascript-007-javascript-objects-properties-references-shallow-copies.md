---
title: "OSJavaScript.007: JavaScript Objects — Properties, References and Shallow Copies"
date: 2026-11-29
published: "2026-11-29T14:44:36"
modified: "2026-12-12T08:23:21"
wordpress_post_id: 37241
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/osjavascript-007-javascript-objects-properties-references-shallow-copies/"
featured_media_id: 49331
categories: [44329,5812,2509703,6]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">An object groups named properties into one value. A property pairs a key, such as a name, with a stored value. In a network inventory, an object can represent a switch identifier, port count, rack location and nested counters. Unlike an array, whose ordinary elements use numeric indexes, an object is suited to named fields. Begin with <a href="https://bitcoinversus.tech/2026/11/18/osjavascript-006-javascript-arrays-indexing-length-mutation-copying/">OSJavaScript.006: arrays</a> and compare the two data models.</p>

<p class="wp-block-paragraph"><em>Cover photograph: Programming code — Martin Vorel, CC BY-SA 4.0. <a href="https://creativecommons.org/licenses/by-sa/4.0/">License</a>. Contextual photograph, not the lesson experiment.</em></p>



<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>

<p class="wp-block-paragraph">Use a local Node.js 22 or newer installation and a disposable directory. Review <a href="https://bitcoinversus.tech/2026/10/15/osjavascript-003-variables-constants-let-const-var-reassignment-scope-temporal-dead-zone/">variables and constants</a> and <a href="https://bitcoinversus.tech/2026/11/01/osjavascript-004-operators-expressions-type-coercion-strict-equality-nullish-optional-chaining/">operators and equality</a>. By completion, learners should construct objects; read and modify properties; distinguish absence from undefined and inherited properties; explain reference identity and shallow copies; isolate nested state; and test safe inventory transformations.</p>

<h2 class="wp-block-heading">1. Object literals and property access</h2>

<p class="wp-block-paragraph">An object literal writes an object directly in the source code, with braces and comma-separated key-value pairs. Ordinary object property keys are strings or symbols; numeric keys are converted to strings. Values may be primitives (basic values such as numbers or strings), objects, arrays or functions. A property can be read with dot notation when its name is a valid identifier, or bracket notation for computed keys and names containing punctuation.</p>

<p class="wp-block-paragraph"><code style="background:transparent!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important;color:inherit!important;font-family:ui-monospace,SFMono-Regular,Consolas,monospace!important;white-space:pre-wrap!important">const device = { id: "sw-01", ports: 48, "rack-id": "R12" };<br>const field = "ports";<br>console.log(device.id); // sw-01<br>console.log(device[field]); // 48<br>console.log(device["rack-id"]); // R12</code></p>

<p class="wp-block-paragraph">Dot notation uses the literal property name, so device.field is not equivalent to device[field]. Property access on null or undefined throws a TypeError; optional chaining can return undefined instead when the receiver is nullish. Review <a href="https://bitcoinversus.tech/2026/10/10/osjavascript-002-values-primitive-types-string-number-boolean-null-undefined-bigint-symbol-typeof/">primitive values</a> for the difference between null and undefined.</p>

<h2 class="wp-block-heading">2. Mutation, absence and ownership</h2>

<p class="wp-block-paragraph">Assigning to an existing writable property changes its value. Assigning to a new key on an ordinary extensible object adds a property. The delete operator removes a configurable own property. A const binding cannot be reassigned, but properties of its object can still change. Object.hasOwn(obj, key) distinguishes an absent own property from an existing property whose value is undefined. The in operator also recognizes inherited properties.</p>

<p class="wp-block-paragraph"><code style="background:transparent!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important;color:inherit!important;font-family:ui-monospace,SFMono-Regular,Consolas,monospace!important;white-space:pre-wrap!important">device.ports = 32;<br>device.online = true;<br>delete device.online;<br>device.serial = undefined;<br>console.log(Object.hasOwn(device, "serial")); // true<br>console.log(Object.hasOwn(device, "toString")); // false<br>console.log("toString" in device); // true</code></p>

<p class="wp-block-paragraph">The final two results assume an ordinary object literal inheriting from Object.prototype. Object.keys returns enumerable own string keys, excluding symbols and inherited keys. Object.entries returns corresponding key-value pairs. Use a for&#8230;of loop over the entries for predictable inspection; review <a href="https://bitcoinversus.tech/2026/11/08/osjavascript-005-javascript-control-flow-conditions-loops-break-continue/">OSJavaScript.005 control flow</a>.</p>

<p class="wp-block-paragraph">Optional instructional media: <a href="https://www.youtube.com/watch?v=t_B7hl1W65E">JavaScript Objects: Comparison, Copying, Merging, Destructuring, and Rest Parameters</a> covers object equality and shallow versus deep copying. The linked video is supplemental; playback could not be independently verified, so no embedded player is included.</p>

<h2 class="wp-block-heading">3. Object identity and memory architecture</h2>

<p class="wp-block-paragraph">A variable holding an object refers to an object identity rather than containing an independent copy of all its fields. Assignment copies the reference value. Two references to one object observe its mutations. Strict equality between objects checks identity, not matching field contents. JavaScript engines can optimize memory layout; the reference model is a language-level explanation, not a guarantee about physical addresses.</p>

<p class="wp-block-paragraph"><code style="background:transparent!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important;color:inherit!important;font-family:ui-monospace,SFMono-Regular,Consolas,monospace!important;white-space:pre-wrap!important">const original = { ports: 48, metrics: { errors: 0 } };<br>const alias = original;<br>alias.ports = 24;<br>console.log(original.ports); // 24<br>const shallow = { ...original };<br>shallow.ports = 16;<br>shallow.metrics.errors = 3;<br>console.log(original.metrics.errors); // 3</code></p>

<p class="wp-block-paragraph">Object spread copies enumerable own properties into a new object. Nested reference values remain shared. A nested spread can deliberately copy a known nested object; structuredClone can clone many supported data types including cyclic data, but not arbitrary functions. It does not preserve every property descriptor or custom prototype. Choose a copy mechanism according to the structure and contract rather than assuming every object is fully independent.</p>

<h2 class="wp-block-heading">4. Local laboratory: inventory transformations</h2>

<p class="wp-block-paragraph">Save the following standalone CommonJS file as inventory.cjs. The assertions check construction, dynamic keys, ownership, mutation, identity, shallow copying and explicit nested isolation. The readings are synthetic and do not connect to equipment.</p>

<p class="wp-block-paragraph"><code style="background:transparent!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important;color:inherit!important;font-family:ui-monospace,SFMono-Regular,Consolas,monospace!important;white-space:pre-wrap!important">const assert = require("node:assert/strict");<br>const device = {<br>&nbsp;&nbsp;id: "sw-01",<br>&nbsp;&nbsp;ports: 48,<br>&nbsp;&nbsp;"rack-id": "R12",<br>&nbsp;&nbsp;metrics: { errors: 0 }<br>};<br>const field = "ports";<br>assert.equal(device.id, "sw-01");<br>assert.equal(device[field], 48);<br>assert.equal(device["rack-id"], "R12");<br>assert.equal(device.serial, undefined);<br>assert.equal(Object.hasOwn(device, "serial"), false);<br>device.serial = undefined;<br>assert.equal(Object.hasOwn(device, "serial"), true);<br>device.ports = 32;<br>device.online = true;<br>delete device.online;<br>assert.equal(Object.hasOwn(device, "online"), false);<br>const alias = device;<br>alias.ports = 24;<br>assert.equal(device.ports, 24);<br>assert.equal(alias === device, true);<br>const copy = { ...device };<br>assert.equal(copy === device, false);<br>copy.ports = 16;<br>assert.equal(device.ports, 24);<br>copy.metrics.errors = 3;<br>assert.equal(device.metrics.errors, 3);<br>const separate = { ...device, metrics: { ...device.metrics } };<br>separate.metrics.errors = 9;<br>assert.equal(device.metrics.errors, 3);<br>assert.equal(Object.keys(device).includes("ports"), true);<br>assert.equal(Object.hasOwn(device, "toString"), false);<br>assert.equal("toString" in device, true);<br>console.log("16 checks passed");</code></p>

<p class="wp-block-paragraph">Run node &#8211;version, then node inventory.cjs from the local directory. Executed on Node.js v22.16.0: all 16 assertions passed. Output: 16 checks passed. A failing assertion reports a mismatch and exits with an error; correct the assumption rather than suppressing the test.</p>

<h2 class="wp-block-heading">5. Safe design and security boundaries</h2>

<p class="wp-block-paragraph">Never directly merge arbitrary configuration keys into privileged objects. Validate an allowlist of permitted fields and expected value types. Object.hasOwn is useful for ownership checks but does not establish trust or validate values. Reject unexpected keys such as __proto__, constructor and prototype when accepting untrusted dynamic input; consider Map or an appropriate null-prototype dictionary for arbitrary keys. Object spread does not invoke inherited setters on its destination, but nested objects and later merge operations still need validation. For production inventory changes, use authorization, review, testing and rollback.</p>

<h2 class="wp-block-heading">6. Exercises</h2>

<p class="wp-block-paragraph">A. Create a router with an id and two interface objects in an array. Read the second interface speed using bracket notation. B. Add a property named serial with the value undefined and distinguish it from a missing property. C. Make a shallow copy of an object with a nested array and predict the effect of pushing into the copied array. D. Isolate the array using a second spread. E. Write a function that accepts only a string id and a nonnegative integer port count, returning a new object.</p>

<h2 class="wp-block-heading">Knowledge check and answer key</h2>

<p class="wp-block-paragraph">1. Does const freeze an object? No. Rebinding means assigning a different value to the variable. The declaration prevents rebinding, not updates to the object’s properties. 2. Does strict equality compare contents? No. For objects, strict equality checks identity: whether both operands refer to the same object, not whether the properties match. 3. Does spread recursively clone nested values? No. Object spread builds a new outer object; a nested object or array remains shared unless copied separately. 4. Does Object.hasOwn detect inherited properties? No. It checks properties stored directly on that object, not ones supplied by its prototype. 5. Does a successful ownership check mean the value is safe? No. Ownership establishes presence, not type or validity. A property can exist while containing an unexpected value.</p>

<p class="wp-block-paragraph">Exercise answers: A: router.interfaces[1].speed, assuming two entries and a speed field. Indexing starts at zero, so position 1 selects the second interface. B: Object.hasOwn(router, &#8220;serial&#8221;) is true while Object.hasOwn(router, &#8220;missing&#8221;) is false. A property can be present even if its stored value is undefined. C: the original nested array changes because both outer objects retain a reference to the same array. The mutation acts on that common array. D: use { &#8230;original, interfaces: [&#8230;original.interfaces] }; the copy now has its own array container, but each nested object inside that array remains shared. E: require typeof id === &#8220;string&#8221;, Number.isInteger(ports) and ports &gt;= 0 before returning { id, ports }; reject invalid data. The checks establish the expected identifier type and a nonnegative whole-number port count.</p>

<h2 class="wp-block-heading">Glossary and authoritative references</h2>

<p class="wp-block-paragraph">Property: named member of an object. Own property: directly associated with the object. Prototype: object supplying inherited properties. Reference identity: whether two values refer to the same object. Shallow copy: new outer container with existing nested references. See <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects">MDN: working with objects</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn">Object.hasOwn</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax">spread syntax</a> and <a href="https://developer.mozilla.org/en-US/docs/Glossary/Shallow_copy">shallow copying</a>.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
