# OSFOEC.020: Bend-Insensitive Single-Mode Fiber Engineering — G.657 Classes, Macrobend Limits and Link Design

WordPress #39790 — BLOCKED (draft); cover #39798, chart #39794. Both reverse lesson-rotation.json ledgers independently confirm OSFOEC.020 after OSFTC.020. No matching ID in combined WordPress publish/draft/pending/future search before creation or targeted indexed repository search across all three archives. Existing OSFOTC.016 addresses field diagnosis; new lesson teaches ITU specification selection, identical geometry comparison, splice compatibility and margin calculations. Reviewed canonical v12.1, current conversation condensed lesson standard, root authoring standards, LieTracker README and relevant entries from master ledger, and 280 allowed WordPress blocks. Reviewed all 100 SmartChart format names, metadata and advanced method requirements; grouped bars preferred to line/scatter, since values are class-specific specification ceilings at a single shared geometry. Chart rendered by QuickChart using grouped-bar format, not execution of SmartChart Python engine. Source values from ITU-T G.657 (08/2024) clause 8 tables 1–2, printed pages 8–9 screenshot inspected: 10 mm one turn, A1 0.75/1.50 dB, A2 0.10/0.20 dB, B3 0.03/0.10 dB at 1550/1625 nm respectively. Calculations independently evaluated in JS: margins 1.5, 2.8, 2.94 dB; power fraction 0.84139514; exercise 1.7 dB; difference 1.3 dB. Four internal destinations independently read as published. Six assessments, explicit safety, no programming exercise needed. Two indexed video IDs UkkrB-up2KA and 3RRL9peZBQA; rendered two iframe tags, watch pages failed direct access, actual audio/playback and first uploader identity not independently verified. Chart attached and present in rendered API; requested green/orange/black styling, source caption; actual pixels, label collision and original branding on chart not verified. Photorealistic AI cover original #39793, resized #39798 recorded 1200×630; cover and watermark download failed DNS. Original watermark not applied. WordPress normalized saved block markup; archived below is actual saved source, not original unsaved input. SEO title, footer ref 33935, rendered footer sentence and QR 24043 verified; QR scan, preview desktop/mobile, live hardware testing, full social discovery and exhaustive historical incident review not complete. No explicit exception for new lesson; no publication or rotation advance. Next remains OSFOEC.020. 

## Exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Open-Source Fiber Optics Engineer • Intermediate • Estimated study time: 45 minutes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Dense patch panels, compact splice trays and high-count cable routes place optical fibers under geometric and mechanical constraints. Choosing a bend-tolerant fiber requires more than selecting the lowest advertised bend radius. Building on <a href="https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/">technician-level bend diagnosis</a>, the present lesson addresses specification selection, controlled comparisons and optical link design.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Review decibels, single-mode propagation and <a href="https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/">optical link-budget engineering</a>. By the end, learners can explain bend-induced attenuation, distinguish G.657.A1, A2 and B3, compare standardized test limits at identical geometry, calculate remaining power margin, and specify a safe validation plan.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Optical confinement and bend loss</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A guided optical mode extends beyond the core into the surrounding cladding. Curvature can increase radiation from the guided mode, reducing transmitted optical power. Macrobending refers to larger-scale curvature, such as a loop around a mandrel. Microbending involves small, distributed distortions caused by localized mechanical stress. A depressed-index trench surrounding the core can improve confinement and reduce bend sensitivity. The <a href="https://foa.org/tech/ref/fiber/BIfiber.html">Fiber Optic Association’s engineering reference</a> illustrates trench-assisted designs and explains mode-field compatibility.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=UkkrB-up2KA","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=UkkrB-up2KA
</div><figcaption>What Is Bend Insensitive Fiber? — educational introduction to optical confinement and bend-resistant fiber construction. <a href="https://www.youtube.com/watch?v=UkkrB-up2KA">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Interpreting ITU-T G.657</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The <a href="https://www.itu.int/rec/T-REC-G.657-202408-I/en">August 2024 edition of ITU-T G.657</a> specifies A1 and A2 within category A, compatible with G.652.D transmission and interconnection requirements. Category B3 targets more restrictive installation geometry but does not necessarily satisfy every G.652.D characteristic. The 2024 revision merges the former B2 category into A2. Nominal minimum design radii are 10 mm for A1, 7.5 mm for A2 and 5 mm for B3; these fiber design values do not override a finished cable’s installation or static bend-radius requirements.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Controlled macrobend comparisons</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>For a single turn around a 10 mm radius mandrel, the standard specifies maximum additional uncabled-fiber loss at 1550 and 1625 nm, respectively: A1, 0.75 and 1.50 dB; A2, 0.10 and 0.20 dB; B3, 0.03 and 0.10 dB. At a 7.5 mm radius, A2 permits 0.50 and 1.00 dB, while B3 permits 0.08 and 0.25 dB for one turn. These are compliance ceilings, not typical measurements. Source: <a href="https://www.itu.int/rec/dologin_pub.asp?id=T-REC-G.657-202408-I%21%21PDF-E&amp;lang=e">G.657 (2024), clause 8, tables 1–2, printed pages 8–9</a>. Compare identical radii, wavelengths and turn counts; never interpolate an unverified universal loss curve.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":39794,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/osfoec-020-g657-macrobend-limits-smartchart.png" alt="Grouped bars comparing maximum additional macrobend loss in dB for three G.657 fiber classes at 1550 and 1625 nm, at one turn and 10 mm radius." class="wp-image-39794" /><figcaption class="wp-element-caption">SmartChart format: grouped bars. Source: ITU-T G.657 (08/2024), tables 1–2. Specification ceilings, not measured losses. BitcoinVersus.Tech.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Mode field and splice compatibility</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Mode-field diameter describes the spatial extent of the optical field, not the physical core diameter. Fiber mismatch can introduce splice loss and change backscatter levels. A one-direction optical time-domain reflectometer (OTDR) trace can therefore report an apparent gain or exaggerate a loss. Use <a href="https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/">bidirectional OTDR analysis</a> to improve splice-event estimates; use an optical loss test set for end-to-end insertion loss.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Worked optical power budget</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Suppose a 1550 nm design has 3.0 dB of available loss margin after connectors, splices, fiber attenuation and other fixed allowances. Allocate two independent 10 mm-radius, one-turn equivalents. Under the uncabled-fiber specification limits, the illustrative bend allowances are 1.50 dB for A1, 0.20 dB for A2 and 0.06 dB for B3. Remaining margins are 1.50, 2.80 and 2.94 dB. The permitted loss is not a prediction of real installed-cable performance. Follow cable-specific installation limits and verify the assembled path. The power fraction corresponding to a 0.75 dB loss is 10 raised to −0.75/10, or approximately 84.1%.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Verification and safe deployment</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Measure the intended route against the manufacturer’s minimum bend radius under both installation load and static conditions. Use correctly sized guides, trays and strain relief; avoid tight cable ties, crushing and uncontrolled tension. On an authorized isolated test path, inspect and clean connector end faces using approved equipment, establish a reference, measure insertion loss, then collect comparable OTDR traces at the appropriate wavelengths. Greater event loss at a longer wavelength can suggest bending, but does not uniquely establish the cause. Confirm location, routing and physical condition before repair. Do not deliberately overbend installed service fiber or disconnect live circuits without authorization. Never look into an optical connector; verify de-energization with appropriate instruments and collect bare fiber fragments in a dedicated sharps container. Consult the <a href="https://bitcoinversus.tech/2026/10/12/osfotc-009-fiber-optic-link-testing-certification/">fiber link testing and certification lesson</a> for additional test planning.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=3RRL9peZBQA","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=3RRL9peZBQA
</div><figcaption>Specialized Products Company demonstrates EXFO Optical Explorer macrobend identification using 1310 nm and 1550 nm measurements. <a href="https://www.youtube.com/watch?v=3RRL9peZBQA">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Exercises and answer key</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A. Why can a bend increase attenuation? B. Which G.657 categories retain G.652.D compatibility? C. Compare A1 and A2 at 1625 nm for one 10 mm-radius turn. D. If an A2 design begins with 2.0 dB of margin and allocates three identical 10 mm-radius turns at 1550 nm, what margin remains? E. Is a 5 mm radius specification permission to route any finished B3 cable around a 5 mm guide? F. How should a suspected bend be verified?</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Answers: A. Curvature weakens optical confinement and increases radiation loss. B. A1 and A2. C. A1 allows 1.50 dB and A2 allows 0.20 dB, a 1.30 dB difference in the ceilings. D. 2.0 − (3 × 0.10) = 1.70 dB. E. No; obey the finished cable’s mechanical and optical limits. F. Compare relevant wavelength traces, inspect the identified routing under authorization and verify end-to-end insertion loss. The examples are engineering calculations, not laboratory measurements.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
