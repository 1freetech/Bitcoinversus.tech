# OSFTC.020: MCU GPIO Diagnostics — Logic Thresholds, Pull Resistors and Open-Drain Outputs

WordPress draft #39638 — BLOCKED under Master Engineer v12.0 pending correction or explicit editor exception. Both ledgers confirm OSFTC.020 next after published OSFEC.019 #39595; four WordPress status searches and three GitHub index searches returned no OSFTC.020. GPIO diagnostics topic distinct from prior ADC, DAC, I2C and PWM lessons. Canonical v12.0, authoring standards, relevant prevention entries from 182-heading LieTracker ledger and 280 WordPress registered blocks reviewed. Primary sources: ST AN4899 Rev 4 May 2026 PDF, printed pp. 13 and 18 visually inspected; Zephyr GPIO API source. All 100 SmartChart formats reviewed, 40 base, 40 extension and 20 additional methods; no measured waveform or timing dataset available, no fabricated chart inserted. Illustrative 0.99/2.31 V thresholds, 4.7 kΩ and 100 pF are model assumptions, not universal specs; 3.3/4700 A≈0.70 mA; 2.197RC≈1.03 µs. Code compiled and executed under GCC 14.2.0 and Clang 17.0.0, C17 -Wall -Wextra -Wpedantic -Werror -fsanitize=undefined -O1, three PASS groups each (threshold boundaries, polarity, reject indeterminate readings); exit 0. Local code 1242 bytes Git blob 90ff7568b226845c6283fbe41f08255b85d78ae6 matches exact WordPress-extracted code archived at editorial/drafts/2026-12-01-39638-osftc-020-gpio.c, commit 7f3806bcc4aea49c0e76024883b3d5ba4375c404. Five objectives and exercises; 819 words including code/captions. Four internal destinations individually confirmed published 36303,35246,21909,33109. Two source-indexed videos QbEWN9fBXs8 and 7VMEaBCYuR4, rendered iframe markup verified; direct watch pages returned cache misses, uploader identity, language and actual playback unverified. Original generated oil painting 39644; resized derivative 39646 1200×630 attached and metadata confirmed. Image host curl returned DNS exit 6; original watermark not applied, exact pixels and visual layout not independently established. SEO title and footer ref 33935 rendering with QR 24043 confirmed; QR scanning, actual physical MCU lab, desktop/mobile inspection, complete social discovery and exhaustive individual LieTracker review outstanding. No publication, final published archive, or cursor advancement performed; next remains OSFTC.020 then OSFOEC.020.

## Exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Open-Source Firmware Technician • Foundational to intermediate • Estimated study time: 50 minutes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A general-purpose input/output pin (GPIO) connects firmware decisions to physical voltages. A register can report the requested output while the board carries a different voltage. Building on <a href="https://bitcoinversus.tech/2026/11/28/osftc-019-mcu-dac-diagnostics-output-voltage-settling-time-waveform/">MCU DAC diagnostics</a>, the present lesson examines digital rather than analog-output behavior.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Review basic DC voltage, resistance and the <a href="https://bitcoinversus.tech/2026/11/25/osftc-018-mcu-adc-diagnostics-voltage-reference-sampling-sensor-accuracy/">ADC diagnostics lesson</a>. Learners will identify GPIO modes, interpret input thresholds, distinguish physical and logical states, calculate pull-up current and rise time, and isolate configuration errors from electrical faults.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Input, output and alternate-function modes</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A digital input senses voltage through an input buffer. A push-pull output actively drives either level; an open-drain output sinks current when asserted and releases the line otherwise. A pull-up resistor provides a defined released state. A pull-down resistor biases an undriven input toward ground. Floating inputs may change state unpredictably. Analog and alternate-function settings can disable or redirect ordinary GPIO control. The manufacturer’s <a href="https://www.st.com/resource/en/application_note/an4899-guidelines-for-gpio-hardware-settings-and-lowpower-consumption-on-stm32-mcus-stmicroelectronics.pdf">ST AN4899 Rev 4</a>, sections 4.3 and 5.1, explains the output structures and electrical limits.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=QbEWN9fBXs8","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=QbEWN9fBXs8
</div><figcaption>STM32 GPIO Input Configuration: Pull-Up Resistors &amp; IDR Register — supplementary input configuration demonstration. <a href="https://www.youtube.com/watch?v=QbEWN9fBXs8">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Physical levels and active-low logic</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>For an illustrative 3.3 V input with VIL(max) = 0.3 × VDD and VIH(min) = 0.7 × VDD, voltages at or below 0.99 V qualify as low and voltages at or above 2.31 V qualify as high, within the assumed operating range. Between those limits, the guaranteed digital interpretation is undefined. Use the actual device datasheet; the example thresholds are not universal specifications. An active-low button is logically asserted when the physical signal is low. <a href="https://docs.zephyrproject.org/latest/doxygen/html/drivers_2gpio_8h_source.html">Zephyr’s GPIO API</a> separates raw pin reads from logical polarity.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Pull-up current and edge timing</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A 4.7 kΩ pull-up to 3.3 V supplies approximately 0.70 mA into an ideal low output. Actual current is (VDD − VOL)/R. With an assumed 100 pF total capacitance, the ideal first-order 10–90% rise time is approximately 2.197RC = 1.03 µs. A weaker pull-up reduces sink current but slows rising edges. Confirm acceptable sink current, leakage, thresholds and timing against all connected devices. Review the <a href="https://bitcoinversus.tech/2026/10/08/osftc-006-i2c-bus-troubleshooting-sda-scl-pull-ups-ack-nack-logic-analyzer/">I²C troubleshooting lesson</a> for a shared open-drain application.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=7VMEaBCYuR4","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=7VMEaBCYuR4
</div><figcaption>GPIO Open-Drain Configuration Explained | Theory, Working &amp; Examples — supplemental comparison of open-drain and push-pull modes. <a href="https://www.youtube.com/watch?v=7VMEaBCYuR4">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Safe bench diagnosis</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Use an isolated low-voltage development board, a verified ground reference and a high-impedance probe. Check board schematics, pin multiplexing, clock enable, direction, output type and pull configuration. Compare output-latch settings with input-register readings and the measured pin voltage. A released line stuck low may indicate another device asserting it, a missing pull-up combined with leakage, or a short; the voltage alone does not prove which. Verify connector continuity only with power removed. Never short opposing driven outputs, apply unverified external voltages, probe mains-connected circuitry or exceed datasheet limits. Follow the <a href="https://bitcoinversus.tech/2026/11/17/osftc-017-mcu-timer-pwm-diagnostics-prescalers-duty-cycle-oscilloscope-checks/">timer and PWM diagnostics lesson</a> for oscilloscope timing checks.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Executable C17 diagnostic laboratory</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The host program classifies illustrative millivolt readings and rejects indeterminate levels before applying logical polarity. Values outside 0–3300 mV are outside the model, not necessarily the device’s absolute maximum rating. No GPIO registers or hardware are accessed. Save as gpio.c:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;

typedef enum { LOW, HIGH, UNDEFINED, INVALID } Level;

static Level classify(int mv) {
    if (mv &lt; 0 || mv &gt; 3300) return INVALID;
    if (mv &lt;= 990) return LOW;
    if (mv &gt;= 2310) return HIGH;
    return UNDEFINED;
}

static bool active(Level level, bool active_low, bool *out) {
    if (level != LOW &amp;&amp; level != HIGH) return false;
    *out = (level == HIGH) != active_low;
    return true;
}

#define CHECK(x) do { if (!(x)) { puts("FAIL: " #x); return 1; } } while (0)
int main(void) {
    bool state = false;
    CHECK(classify(0) == LOW &amp;&amp; classify(990) == LOW);
    CHECK(classify(991) == UNDEFINED &amp;&amp; classify(2309) == UNDEFINED);
    CHECK(classify(2310) == HIGH &amp;&amp; classify(3300) == HIGH);
    puts("PASS: threshold boundaries");
    CHECK(active(LOW, true, &amp;state) &amp;&amp; state);
    CHECK(active(HIGH, true, &amp;state) &amp;&amp; !state);
    CHECK(active(HIGH, false, &amp;state) &amp;&amp; state);
    CHECK(active(LOW, false, &amp;state) &amp;&amp; !state);
    puts("PASS: active-low and active-high");
    CHECK(!active(UNDEFINED, true, &amp;state));
    CHECK(classify(-1) == INVALID &amp;&amp; classify(3301) == INVALID);
    CHECK(!active(INVALID, false, &amp;state));
    puts("PASS: reject indeterminate readings");
    return 0;
}
</code></pre>
<!-- /wp:html -->

<!-- wp:paragraph -->
<p>Compile and run using:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -fsanitize=undefined -O1 gpio.c -o gpio
./gpio</code></pre>
<!-- /wp:html -->

<!-- wp:paragraph -->
<p>Expected output:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">PASS: threshold boundaries
PASS: active-low and active-high
PASS: reject indeterminate readings</code></pre>
<!-- /wp:html -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Exercises and answer key</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A. Which output type needs a pull-up to release high? B. Classify 1.5 V under the example thresholds. C. Is an active-low input asserted at 0 V? D. Calculate ideal pull-up current for 3.3 V and 4.7 kΩ. E. Which three observations help distinguish firmware settings from a board fault?</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Answers: A. Open drain. B. Undefined. C. Yes. D. Approximately 0.70 mA. E. Compare configuration and output latch, input register, and measured pin voltage. Hardware verification requires a real board and suitable instruments; the host tests validate only the diagnostic arithmetic and logic.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->

## December 2, 2026 — revalidation and revised draft

Both live lesson-rotation.json files (OpenCert and TechCert) confirm OSFTC.020, followed by OSFOEC.020. Existing draft reused; no duplicate created. All 100 chart format names and selection metadata re-reviewed; no empirical waveform dataset; no chart forced. Four internal post IDs individually read back as published. Both current video IDs QbEWN9fBXs8 and TSDS3op91TE independently matched indexed YouTube titles; actual playback and language not established. Added exercise F and answer for RC rise time and pull-up trade-off, with exact WordPress readback. Recompiled the exact archived C source, blob 90ff7568b226845c6283fbe41f08255b85d78ae6, with GCC 14.2 and Clang 17; three test groups passed each with UBSan and strict warnings. Recomputed 0.7021277 mA, 1.0326956 us and 2.197 us for 10 kΩ. Cover #39646 metadata 1200×630; both cover and original watermark #34354 downloads failed DNS. Original watermark, actual pixels, playback, physical hardware lab, rendered mobile/desktop, QR scan, exhaustive incident and social review remain outstanding. Status BLOCKED; no exception for these outstanding defects was explicitly supplied in this run, no publication or ledger advancement. Prior draft source retained above for provenance.

### Current exact saved Gutenberg source

<!-- wp:paragraph -->
<p>Open-Source Firmware Technician • Foundational to intermediate • Estimated study time: 50 minutes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A general-purpose input/output pin (GPIO) connects firmware decisions to physical voltages. A register can report the requested output while the board carries a different voltage. Building on <a href="https://bitcoinversus.tech/2026/11/28/osftc-019-mcu-dac-diagnostics-output-voltage-settling-time-waveform/">MCU DAC diagnostics</a>, the present lesson examines digital rather than analog-output behavior.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Prerequisites and learning objectives</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Review basic DC voltage, resistance and the <a href="https://bitcoinversus.tech/2026/11/25/osftc-018-mcu-adc-diagnostics-voltage-reference-sampling-sensor-accuracy/">ADC diagnostics lesson</a>. Learners will identify GPIO modes, interpret input thresholds, distinguish physical and logical states, calculate pull-up current and rise time, and isolate configuration errors from electrical faults.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Input, output and alternate-function modes</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A digital input senses voltage through an input buffer. A push-pull output actively drives either level; an open-drain output sinks current when asserted and releases the line otherwise. A pull-up resistor provides a defined released state. A pull-down resistor biases an undriven input toward ground. Floating inputs may change state unpredictably. Analog and alternate-function settings can disable or redirect ordinary GPIO control. The manufacturer’s <a href="https://www.st.com/resource/en/application_note/an4899-guidelines-for-gpio-hardware-settings-and-lowpower-consumption-on-stm32-mcus-stmicroelectronics.pdf">ST AN4899 Rev 4</a>, sections 4.3 and 5.1, explains the output structures and electrical limits.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=QbEWN9fBXs8","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=QbEWN9fBXs8
</div><figcaption>STM32 GPIO Input Configuration: Pull-Up Resistors &amp; IDR Register — supplementary input configuration demonstration. <a href="https://www.youtube.com/watch?v=QbEWN9fBXs8">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Physical levels and active-low logic</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>For an illustrative 3.3 V input with VIL(max) = 0.3 × VDD and VIH(min) = 0.7 × VDD, voltages at or below 0.99 V qualify as low and voltages at or above 2.31 V qualify as high, within the assumed operating range. Between those limits, the guaranteed digital interpretation is undefined. Use the actual device datasheet; the example thresholds are not universal specifications. An active-low button is logically asserted when the physical signal is low. <a href="https://docs.zephyrproject.org/latest/doxygen/html/drivers_2gpio_8h_source.html">Zephyr’s GPIO API</a> separates raw pin reads from logical polarity.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Pull-up current and edge timing</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A 4.7 kΩ pull-up to 3.3 V supplies approximately 0.70 mA into an ideal low output. Actual current is (VDD − VOL)/R. With an assumed 100 pF total capacitance, the ideal first-order 10–90% rise time is approximately 2.197RC = 1.03 µs. A weaker pull-up reduces sink current but slows rising edges. Confirm acceptable sink current, leakage, thresholds and timing against all connected devices. Review the <a href="https://bitcoinversus.tech/2026/10/08/osftc-006-i2c-bus-troubleshooting-sda-scl-pull-ups-ack-nack-logic-analyzer/">I²C troubleshooting lesson</a> for a shared open-drain application.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=TSDS3op91TE","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=TSDS3op91TE
</div><figcaption>STM32 Tutorial #23: Understanding GPIO Features explains GPIO pin anatomy, alternate functions and open-drain behavior (13:37). <a href="https://www.youtube.com/watch?v=TSDS3op91TE">Original video.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Safe bench diagnosis</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Use an isolated low-voltage development board, a verified ground reference and a high-impedance probe. Check board schematics, pin multiplexing, clock enable, direction, output type and pull configuration. Compare output-latch settings with input-register readings and the measured pin voltage. A released line stuck low may indicate another device asserting it, a missing pull-up combined with leakage, or a short; the voltage alone does not prove which. Verify connector continuity only with power removed. Never short opposing driven outputs, apply unverified external voltages, probe mains-connected circuitry or exceed datasheet limits. Follow the <a href="https://bitcoinversus.tech/2026/11/17/osftc-017-mcu-timer-pwm-diagnostics-prescalers-duty-cycle-oscilloscope-checks/">timer and PWM diagnostics lesson</a> for oscilloscope timing checks.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Executable C17 diagnostic laboratory</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The host program classifies illustrative millivolt readings and rejects indeterminate levels before applying logical polarity. Values outside 0–3300 mV are outside the model, not necessarily the device’s absolute maximum rating. No GPIO registers or hardware are accessed. Save as gpio.c:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;

typedef enum { LOW, HIGH, UNDEFINED, INVALID } Level;

static Level classify(int mv) {
    if (mv &lt; 0 || mv &gt; 3300) return INVALID;
    if (mv &lt;= 990) return LOW;
    if (mv &gt;= 2310) return HIGH;
    return UNDEFINED;
}

static bool active(Level level, bool active_low, bool *out) {
    if (level != LOW &amp;&amp; level != HIGH) return false;
    *out = (level == HIGH) != active_low;
    return true;
}

#define CHECK(x) do { if (!(x)) { puts("FAIL: " #x); return 1; } } while (0)
int main(void) {
    bool state = false;
    CHECK(classify(0) == LOW &amp;&amp; classify(990) == LOW);
    CHECK(classify(991) == UNDEFINED &amp;&amp; classify(2309) == UNDEFINED);
    CHECK(classify(2310) == HIGH &amp;&amp; classify(3300) == HIGH);
    puts("PASS: threshold boundaries");
    CHECK(active(LOW, true, &amp;state) &amp;&amp; state);
    CHECK(active(HIGH, true, &amp;state) &amp;&amp; !state);
    CHECK(active(HIGH, false, &amp;state) &amp;&amp; state);
    CHECK(active(LOW, false, &amp;state) &amp;&amp; !state);
    puts("PASS: active-low and active-high");
    CHECK(!active(UNDEFINED, true, &amp;state));
    CHECK(classify(-1) == INVALID &amp;&amp; classify(3301) == INVALID);
    CHECK(!active(INVALID, false, &amp;state));
    puts("PASS: reject indeterminate readings");
    return 0;
}
</code></pre>
<!-- /wp:html -->

<!-- wp:paragraph -->
<p>Compile and run using:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">gcc -std=c17 -Wall -Wextra -Wpedantic -Werror -fsanitize=undefined -O1 gpio.c -o gpio
./gpio</code></pre>
<!-- /wp:html -->

<!-- wp:paragraph -->
<p>Expected output:</p>
<!-- /wp:paragraph -->

<!-- wp:html -->
<pre style="background:transparent;border:0;box-shadow:none;padding:0;white-space:pre-wrap;font-family:monospace"><code style="background:transparent;border:0;padding:0">PASS: threshold boundaries
PASS: active-low and active-high
PASS: reject indeterminate readings</code></pre>
<!-- /wp:html -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Exercises and answer key</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A. Which output type needs a pull-up to release high? B. Classify 1.5 V under the example thresholds. C. Is an active-low input asserted at 0 V? D. Calculate ideal pull-up current for 3.3 V and 4.7 kΩ. E. Which three observations help distinguish firmware settings from a board fault? F. Calculate the ideal 10–90% rise time for a 10 kΩ pull-up and 100 pF load. Explain the timing trade-off compared with 4.7 kΩ.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Answers: A. Open drain. B. Undefined. C. Yes. D. Approximately 0.70 mA. E. Compare configuration and output latch, input register, and measured pin voltage. F. Using 2.197RC, the 10 kΩ pull-up gives approximately 2.20 µs, compared with 1.03 µs for 4.7 kΩ; the larger resistance reduces ideal sink current from approximately 0.70 mA to 0.33 mA but slows the rising edge. Hardware verification requires a real board and suitable instruments; the host tests validate only the diagnostic arithmetic and logic.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
