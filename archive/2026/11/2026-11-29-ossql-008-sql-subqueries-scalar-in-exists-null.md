---
title: "OSSQL.008: SQL Subqueries — Scalar Queries, IN, EXISTS and NULL"
date: 2026-11-29
published: "2026-11-29T15:21:48"
modified: "2026-12-09T11:15:32"
wordpress_post_id: 37330
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/ossql-008-sql-subqueries-scalar-in-exists-null/"
featured_media_id: 33464
categories: [44329,5812,2509703,6]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A subquery is a SELECT expression nested inside a larger SQL (Structured Query Language) statement. Data-center inventory systems can use nested queries to find racks containing hot sensors, compare readings against a fleet average, and identify equipment with missing telemetry, meaning measurements reported remotely by equipment. After <a href="https://bitcoinversus.tech/2026/11/19/ossql-007-aggregate-functions-group-by-having-count-sum-avg/">OSSQL.007: Aggregate Functions</a>, learners combine aggregation with filtering and relationships.</p>



<h2 class="wp-block-heading">Prerequisites and objectives</h2>



<p class="wp-block-paragraph">Complete <a href="https://bitcoinversus.tech/2026/11/08/ossql-006-inner-left-joins-missing-matches/">OSSQL.006: Joins</a> and the aggregate lesson. Install the SQLite command-line shell from <a href="https://www.sqlite.org/download.html">SQLite downloads</a>, or use a local SQLite GUI. No production database or network access is needed. By completion, learners can distinguish scalar, membership and correlated subqueries; use IN and EXISTS; explain NULL behavior and repair NOT IN; and execute and validate nested queries using a reproducible dataset.</p>



<h2 class="wp-block-heading">1. Prepare the local laboratory</h2>



<p class="wp-block-paragraph">Open a terminal and run sqlite3 :memory: to create a temporary database. Enter the following statements, including semicolons. Rack C deliberately has no sensor; sensor 4 has no assigned rack. Temperatures are synthetic Celsius readings. All changes disappear when the session closes.</p>



<p class="wp-block-paragraph"><code>CREATE TABLE racks(id INTEGER PRIMARY KEY, name TEXT);</code><br><code>CREATE TABLE sensors(id INTEGER PRIMARY KEY, rack_id INTEGER, temp REAL);</code><br><code>INSERT INTO racks VALUES (1,'A'),(2,'B'),(3,'C');</code><br><code>INSERT INTO sensors VALUES (1,1,24),(2,1,30),(3,2,36),(4,NULL,40);</code></p>



<p class="wp-block-paragraph">Use .headers on and .mode column in the SQLite shell for readable results. These dot commands belong to the shell rather than SQL. Enter SELECT * FROM sensors; to check that four records exist.</p>



<h2 class="wp-block-heading">2. Scalar subqueries</h2>



<p class="wp-block-paragraph">A scalar subquery supplies a single value to an expression. An aggregate without GROUP BY produces a single result row, making AVG suitable for comparison. First calculate the average independently, then use it in the outer WHERE filter. For more filtering basics, revisit <a href="https://bitcoinversus.tech/2026/10/10/ossql-003-where-filtering-rows-conditions-and-or-not/">OSSQL.003: WHERE</a>.</p>



<p class="wp-block-paragraph"><code>SELECT AVG(temp) FROM sensors;</code><br><code>SELECT id, temp FROM sensors</code><br><code>WHERE temp &gt; (SELECT AVG(temp) FROM sensors)</code><br><code>ORDER BY id;</code></p>



<p class="wp-block-paragraph">Expected results: average 32.5; sensor 3 at 36.0 and sensor 4 at 40.0. The nested average includes all four readings, including the unassigned sensor. SQLite uses the first result row for a scalar subquery and NULL for no rows; other engines may reject multiple rows. Design scalar queries to guarantee one row rather than depending on engine-specific behavior.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/m1KcNV-Zhmc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Alex The Analyst: Advanced SQL Tutorial | Subqueries. The demonstration uses SQL Server; follow the SQLite lab for exact syntax. <a href="https://www.youtube.com/watch?v=m1KcNV-Zhmc">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">3. Membership with IN</h2>



<p class="wp-block-paragraph">IN compares a value against the values returned by a one-column query. Multiple matching inner records do not multiply outer rows, unlike some joins. The following query identifies racks with at least one sensor at or above 30°C.</p>



<p class="wp-block-paragraph"><code>SELECT name FROM racks</code><br><code>WHERE id IN (SELECT rack_id FROM sensors WHERE temp &gt;= 30)</code><br><code>ORDER BY id;</code></p>



<p class="wp-block-paragraph">Expected rows: A and B. The inner query returns 1, 2 and NULL; the unassigned sensor does not establish a match with any rack ID.</p>



<h2 class="wp-block-heading">4. Correlated queries and EXISTS</h2>



<p class="wp-block-paragraph">A correlated subquery references an outer-query column. Aliases r and s identify the outer rack and inner sensor respectively. EXISTS checks whether at least one qualifying inner row exists, regardless of the selected values. Logically, each outer rack is tested against its associated sensors; an optimizer may choose a different physical execution plan.</p>



<p class="wp-block-paragraph"><code>SELECT r.name FROM racks r</code><br><code>WHERE EXISTS (SELECT 1 FROM sensors s</code><br><code>WHERE s.rack_id = r.id AND s.temp &gt;= 30)</code><br><code>ORDER BY r.id;</code></p>



<p class="wp-block-paragraph">Expected rows: A and B. A correlated scalar query can also report the maximum reading for every rack, including racks without observations.</p>



<p class="wp-block-paragraph"><code>SELECT r.name, (SELECT MAX(s.temp) FROM sensors s</code><br><code>WHERE s.rack_id = r.id) AS max_temp</code><br><code>FROM racks r ORDER BY r.id;</code></p>



<p class="wp-block-paragraph">Expected rows: A | 30.0; B | 36.0; C | NULL. NULL means no qualifying non-NULL temperature, not zero degrees.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ZA-9dMz3fTM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Gsk The Analyst: SQL Subqueries Explained Simply. Additional nested-query instruction; SQL dialect details may differ. <a href="https://www.youtube.com/watch?v=ZA-9dMz3fTM">Watch at source</a>.</figcaption></figure>



<h2 class="wp-block-heading">5. Missing telemetry and NULL</h2>



<p class="wp-block-paragraph">SQL uses three-valued logic: true, false and unknown. WHERE retains true only. NOT IN can evaluate to unknown when the inner list contains NULL and no equality match exists. Compare the following three statements.</p>



<p class="wp-block-paragraph"><code>SELECT name FROM racks WHERE id NOT IN</code><br><code>(SELECT rack_id FROM sensors) ORDER BY id;</code><br><code>SELECT name FROM racks WHERE id NOT IN</code><br><code>(SELECT rack_id FROM sensors WHERE rack_id IS NOT NULL) ORDER BY id;</code><br><code>SELECT r.name FROM racks r WHERE NOT EXISTS</code><br><code>(SELECT 1 FROM sensors s WHERE s.rack_id = r.id) ORDER BY r.id;</code></p>



<p class="wp-block-paragraph">Expected results in order: no rows; C; C. Filtering NULL explicitly repairs the membership query for non-null rack IDs. NOT EXISTS expresses the absence of a matching row directly. Avoid treating missing sensor associations as evidence of a physical outage; validate inventory records and the telemetry collection pipeline.</p>



<h2 class="wp-block-heading">6. Practice, troubleshooting and answer key</h2>



<p class="wp-block-paragraph">A. Change the membership threshold to 35°C. Which rack matches? B. Explain why sensor 4 affects the global average but does not match a rack. C. Find the fault in NOT IN when unassigned sensors exist. D. Why does MAX for rack C return NULL? E. Remove the WHERE correlation in the EXISTS query and predict the result when any hot sensor exists.</p>



<p class="wp-block-paragraph">Answers: A. Rack B only: its assigned sensor reads 36°C. The 40°C sensor has no rack ID, so it does not add a rack to the result. B. The global average uses every recorded temperature, including 40°C. Membership compares rack IDs, and the fourth sensor has NULL for that field. C. For an ID absent from the known values, SQL cannot establish that it differs from the unknown value; WHERE keeps true, not unknown. Exclude NULL from the inner list or check for the absence of a matched row with NOT EXISTS. D. No sensor rows are associated with rack C; MAX has no value to return, and zero would wrongly imply a recorded temperature. E. Every rack passes: without the comparison to the outer rack ID, the subquery asks the same question for every row. Restore the comparison to check each rack separately.</p>



<p class="wp-block-paragraph">If a query returns too many records, run the inner SELECT alone and inspect its results, verify aliases and predicates, and use explicit ORDER BY when comparing outputs. The lab uses temporary data only. All nine query results, including the threshold exercise, were executed against SQLite 3.46.1.</p>



<h2 class="wp-block-heading">References and continuing study</h2>



<p class="wp-block-paragraph">Consult the <a href="https://www.sqlite.org/lang_expr.html">SQLite expression reference</a> for scalar subqueries, correlated expressions, IN and EXISTS. Review <a href="https://bitcoinversus.tech/2026/10/15/ossql-004-order-by-sorting-rows-asc-desc-multiple-columns-null-placement/">OSSQL.004: ORDER BY</a> for reproducible row ordering. Subqueries express dependencies between data selections; always verify the expected result shape and treatment of missing values before using them in operational reports.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on our platform is Verifiably True.</p>
