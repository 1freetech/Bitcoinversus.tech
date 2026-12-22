# BitcoinVersus.tech

[![Build](https://github.com/1freetech/Bitcoinversus.tech/actions/workflows/build.yml/badge.svg)](https://github.com/1freetech/Bitcoinversus.tech/actions/workflows/build.yml)
[![Astro](https://img.shields.io/badge/Astro-7.3-BC52EE?logo=astro&logoColor=white)](https://astro.build/)
[![License](https://img.shields.io/badge/license-open--source-65ff4b)](#license)

BitcoinVersus.tech is an independent technical publication covering Bitcoin mining, power efficiency, artificial intelligence, energy, infrastructure, and practical engineering documentation.

The website is being rebuilt as a fast, maintainable, open-source publication using Astro. Published WordPress articles are imported into a committed local snapshot so production builds remain reliable.

## Project status

The Astro production build and automated route checks are passing. The current launch snapshot contains migrated BitcoinVersus.tech articles, category archives, pagination, dated article routes, RSS, sitemap, About, and 404 pages.

Netlify deployment and the final production-domain transition are separate launch steps. The existing WordPress site remains the live publication until that transition is deliberately completed.

## Technology

- **Astro 7** for static site generation
- **Node.js 22** for builds and content tooling
- **GitHub Actions** for continuous integration
- **Netlify** configuration for hosting
- **WordPress REST API** for article migration
- **Committed JSON snapshot** for offline-safe production builds

## Local development

### Requirements

- Node.js 22
- npm
- Git

### Setup

```bash
git clone https://github.com/1freetech/Bitcoinversus.tech.git
cd Bitcoinversus.tech
npm install
npm run dev
```

Astro will print the local development address in the terminal, normally `http://localhost:4321`.

## Commands

| Command | Purpose |
|---|---|
| `npm run dev` | Start the local Astro development server |
| `npm run build` | Generate the production site in `dist/` |
| `npm run qa` | Validate generated routes, required files, and internal links |
| `npm run build:verify` | Build the site and run the full release QA |
| `npm run refresh:content` | Refresh the WordPress content snapshot |
| `npm run preview` | Preview the generated production build locally |

## Content snapshot

The migration script retrieves published articles and categories from the BitcoinVersus.tech WordPress API.

```bash
npm run refresh:content
```

The default refresh imports the latest 100 articles. To request additional WordPress pages during a deliberate archive refresh:

```bash
WP_MAX_PAGES=2 npm run refresh:content
```

The resulting `src/data/wp-snapshot.json` file is committed to the repository. Normal builds read from that snapshot and do not depend on a live WordPress request.

## Quality checks

Every push and pull request targeting `main` runs the GitHub Actions build workflow. The release check verifies:

- Astro builds successfully
- Required homepage, About, 404, RSS, and sitemap files exist
- Category and dated article routes are generated
- Internal links resolve inside the production output
- Generated links and assets do not contain `undefined` or `null` values

Run the same checks locally before committing:

```bash
npm run build:verify
```

## Repository structure

```text
.github/workflows/   Continuous-integration workflow
public/              Static assets
scripts/             WordPress import and release-QA tools
src/components/      Reusable interface components
src/data/            Committed WordPress content snapshot
src/layouts/         Shared page layouts
src/pages/           Astro routes
netlify.toml         Netlify build and security settings
```

## Deployment

Netlify uses the repository configuration below:

| Setting | Value |
|---|---|
| Build command | `npm run build` |
| Publish directory | `dist` |
| Node version | `22` |
| Production branch | `main` |

A production-domain change should occur only after a successful Netlify preview and route, mobile, accessibility, and content review.

## Contributing

1. Create a focused branch.
2. Make one clearly scoped change.
3. Run `npm run build:verify`.
4. Commit with a specific description.
5. Open a pull request against `main`.

Do not commit credentials, private keys, access tokens, generated `dist/` output, or local Netlify state.

## Editorial scope

Primary coverage includes:

- Trending technology news
- Bitcoin mining and proof-of-work infrastructure
- Power Efficiency Theory and PEI analysis
- Artificial intelligence
- Energy and data-center systems
- Technical documentation and training
- Engineering culture

## License

The software repository is intended to be open source. Article text, original research, trademarks, and editorial media may carry separate rights. Add the repository's final license file before treating all content as freely reusable.


## Editorial governance — December 1, 2026

[Master Recursive Learning & Content Engineer v12.0](https://github.com/1freetech/Bitcoinversus.tech/blob/main/editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V12.0.md). Editorial work follows the canonical master specification and current Content Authoring Standards. This governs content operations, not the Astro deployment pipeline.

## Master Rotation System v12.0 — December 1, 2026

Apply [Master Rotation System v12.0](https://github.com/1freetech/Bitcoinversus.tech/blob/main/editorial/MASTER_ROTATION_SYSTEM_V12.0.md) for current rotation operations alongside Engineer v12.0. The primary sequence is #0 Bitaxe & At-Home Mining, #1 Bitcoin Mining, #2 Bitcoin, through #28 Autonomous Driving, then wrap to #0. Preserve all independent series' canonical sequences, live cursors and historical records; the policy update is not a reset. No company exclusions. Public headlines describe the actual story, not editorial category or rotation number; retain required curriculum identifiers. Review the complete SmartChart catalog before selection. Publish only after required checks or explicit disclosed editor exception, and advance only the applicable ledger with verified evidence. Preserve task-specific permissions and schedules.

## Quantum rotation amendment — December 6, 2026 (v14.1)

[Quantum Computing & Technology amendment](editorial/QUANTUM_ROTATION_AMENDMENT_V14.1.md): add #29 to the primary and reverse technology sequences, retaining existing category numbers, cursors, history and independent schedules. The primary sequence now wraps #29 → #0 in forward traversal. This amendment supersedes earlier wrap-at-28 instructions.


## Historical editorial governance — December 13, 2026 (v15.9 FULL)

Apply [Master Recursive Learning & Content Engineer v15.9 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V15.9_FULL.md) as the previous consolidated operating specification. It supersedes conflicting historical governance and rotation descriptions above; retain all compatible policies, independent live cursors, archives and schedules. Section 51 governs LinkedIn professional content distribution; Section 50 preserves the previous editor corrections and cumulative regression prevention. This documentation update does not change live site settings or deployment configuration.

## Historical editorial governance — December 14, 2026 (v16.1 FULL)

Apply [Master Recursive Learning & Content Engineer v16.1 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.1_FULL.md) as the previous consolidated operating specification. Section 53 adds official WordPress.com developer guidance, measurable performance, controlled deployments, diagnostics and rollback; Section 52 controls the latest cumulative editorial corrections, Shakespeare lesson discontinuation, ranked multimedia, exact-revision verification and batch recovery; Section 51 preserves LinkedIn professional distribution. Retain all compatible earlier rules, historical versions, independent live cursors and schedules. Documentation update only; live publication, curriculum registry, automation and deployment settings are not changed by this commit.

## Historical editorial governance — December 16, 2026 (v16.2 FULL)

Apply [Master Recursive Learning & Content Engineer v16.2 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.2_FULL.md) as the current consolidated operating specification. Section 54 strengthens complete informative italicized captions, SmartChart analytical diversity and separately verified catalog expansion, approved cover styles and exact-revision release gates, ranked native embeds and actual game highlights, sports salary analysis, PDF research and LieTracker accountability. Preserve Sections 1–53, Appendix A, historical versions, independent live rotation cursors, archives and schedules. This documentation update does not modify live WordPress content, chart catalog/engine, curriculum registry, automation or deployment settings.

## Historical editorial governance — December 16, 2026 (v16.3 FULL)

Apply [Master Recursive Learning & Content Engineer v16.3 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.3_FULL.md) as the previous consolidated operating specification. Section 55 strengthens lesson eligibility, student-centered instruction, caption enforcement, authentic multimedia and exact-revision lesson QA. Section 54 retains the complete caption and editorial media rules; Section 53 retains platform safeguards. Preserve all compatible policies, historical versions, independent live cursors and schedules. Documentation only; no live posts, registry, automation or deployment settings are modified by this update.

## Historical editorial governance — December 16, 2026 (v16.4 FULL)

Apply [Master Recursive Learning & Content Engineer v16.4 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.4_FULL.md) as the previous consolidated operating specification. Section 56 strengthens exact chart contracts, 120-example catalog release proof, universal ranked coverage, caption and sweep verification, and concurrent version control. Sections 1–55 and Appendix A remain binding except where expressly superseded. Preserve historical versions, independent rotation cursors, archives and schedules. Documentation only; live posts, SmartChart code/catalog, curriculum, automation and deployment settings are unchanged by this revision.

## Historical editorial governance — December 16, 2026 (v16.5 FULL)

Apply [Master Recursive Learning & Content Engineer v16.5 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.5_FULL.md) and the [SmartChart 120 universal rotation amendment](editorial/SMARTCHART_120_ROTATION_AMENDMENT_V16.5.md). Section 57 activates the merged, tested 120-format catalog: screen all 120 entries in new descending display order #120–#1 for every applicable editorial rotation. Record stable chart IDs and new display numbers; preserve lesson chart prohibitions, exact chart contracts, all independent cursors, pending drafts, historical archives and schedules. Sections 1–56 and Appendix A remain binding except where expressly superseded. Documentation and selection policy only; no live article, software, curriculum registry or automation settings changed.


## Historical editorial governance — December 17, 2026 (v16.6 FULL)

Apply [Master Recursive Learning & Content Engineer v16.6 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.6_FULL.md). Section 58 requires every lesson answer to define its key terms within the answer itself, explain the reasoning, and pass individual-answer Super QA. Apply retroactively through verified repairs. Retain the 120-format SmartChart policy, all lesson prohibitions, curriculum cursors, and compatible historical standards.


## Historical editorial governance — December 17, 2026 (v16.7 FULL)

Apply [Master Recursive Learning & Content Engineer v16.7 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.7_FULL.md) as the current governing specification. Sections 58–59 retain in-answer technical definitions and contextual video hyperlinks. Section 60 governs 3–6 sentence italicized SmartCaptions, professional Financial SmartCharts in canonical site style, zero horizontal bar charts December 17–20 Pacific (and later when explicitly requested), ChatGPT-only workflow buttons, PEI equation posters and four-year measurement, scoped QA exceptions and verified archival. All 120 catalog formats must still be reviewed for applicable tasks. Preserve the complete historical prompt, independent live cursors, archives and schedules. Documentation-only update; no live articles, catalog software, deployment, curriculum registry or automation settings changed.

## Historical editorial governance — December 18, 2026 (v16.8 FULL)

[Master Recursive Learning & Content Engineer v16.8 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.8_FULL.md) was the governing specification for that version. Section 61 strengthens the exactly-one, never-overlapping watermark hard gate and hosted-pixel verification; actual authorized publication and platform-specific social distribution evidence; global Navigation UI V3 visual regression prevention; the dedicated BotNews audience; and preservation of the rolling four-year PEI progression line and latest window-ATH treatment. Retain all compatible Sections 1–60, Appendix A, 43-track curriculum requirements, the 120-format SmartChart catalog, temporary December 17–20 Pacific zero-horizontal-bar override, scopes, independent live cursors, archives and schedules. This is a documentation-only update, not a live publication, social share, taxonomy change, repair, deployment, registry, permissions or automation change.

## Current editorial governance — December 22, 2026 (v16.9 FULL)

Apply [Master Recursive Learning & Content Engineer v16.9 FULL](editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V16.9_FULL.md) as the current governing specification. Section 62 suspends routine manual/automated video playback and in-player listening verification from Super QA until the editor reinstates it. Correct native or supported HTML/iframe embeds, authentic source identity and relevance, accessible reader-facing presentation, mobile/desktop sizing, contextual hyperlinks, italicized SmartCaptions and narrative placement remain mandatory. Unperformed playback alone is not a release hold, an outstanding QA exception or a passed test. Known concrete embed defects and all other compatible GODLAWS, Sections 1–61, Appendix A, curriculum, SmartChart catalog, rotations, archives and schedules remain binding. Documentation-only update; no live publication, site repair, deployment, cursor motion or automation change.
