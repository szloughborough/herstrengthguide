# Phase 1 — independent Assessment B

Date: 2026-12-04. Scope: implementation-level audit only. No production file was modified. Assessment A was not read. Parent owns browser inspection; this report contains no screenshot observations and no claim of successful viewport, keyboard, touch, screen-reader or performance testing.

## Method and tool status

Loaded installed Impeccable 4.12.0 `reference/audit.md` and `reference/critique.md`. Attempted `impeccable.cmd detect website/build.py` once. It exited 1: engine 0.1.32 is not installed and cannot create `C:\Users\Administrator\.impeccable\bin\0.1.32`. No detector score or overlay exists. Do not describe this as a clean detector pass. This technical source audit is incomplete as rendered evidence until the parent obtains screenshots.

## Findings

| ID / severity | Page / component | Code evidence | Description and UX impact | Business impact | Proposed Phase 2 action |
| --- | --- | --- | --- | --- | --- |
| B01 / High conditional | Every mobile page / primary navigation | `ux.py:41`: at max-width 760px `#primary-nav{display:none}`; `dist/ux.js:1` toggles `.open` | Navigation depends on JavaScript to become visible. If the script fails or is disabled, the Menu button cannot reveal the primary routes. This is a verified implementation dependency, not an observed browser outage. | Readers can lose the route to training, guides and reviews during first visits. | Progressive enhancement: visible navigation without JS; apply collapsed state only after initialization, or adopt native details-based disclosure. Test failure mode and Escape/focus at all sizes. |
| B02 / Medium | All templates / stylesheet ownership | `build.py` apply chain; `vi2.py:43`, `ux.py:41`, `catalog.py` appended CSS, `refinement.css:2–74`, `sitewide_seo.py` appended rules | The final style comes from repeated overrides across modules. Legacy ink/orange names still coexist with semantic tokens. It is difficult to identify the authoritative spacing/type rule or safely revise a breakpoint. This does not mean legacy green is visibly active. | A redesign can accidentally break product cards or articles while fixing another template; maintenance cost rises. | Establish one token layer and explicit component/style ownership; migrate by representative template rather than append another global override. Preserve generated HTML metadata and facts. |
| B03 / Medium, needs rendered test | Product library and long-form product grids / mobile product images | `refinement.css:69`: product card pictures use 200px height at mobile; `catalog.py`: single-column product grid below 760px | Every mobile product reserves a large image block before the title/details. Whether this makes scans excessively long depends on actual screenshots; no measured scroll or conversion loss is claimed. | Comparing nine protein variants may require repeated scrolling instead of viewing source/flavor differences together. | Test a compact mobile list row with a smaller image and persistent source/flavor/size fields, plus a deliberate grid toggle on wider screens. Compare task completion, not aesthetics alone. |
| B04 / Medium | Library / filter-result state | `dist/ux.js:2–7`; `refinement.py:24–39` | Filtering and result count use two separate listeners on the same buttons; the count depends on the earlier listener updating hidden state first. Current registration order makes this work, but it is a fragile coupling. | Future filter/sort additions can leave the displayed count inconsistent with products, reducing confidence. | One filter controller updates cards, pressed state and live count together; include a meaningful zero-results state if additional filters are introduced. |
| B05 / Medium, needs accessibility test | Comparison tables / narrow layouts | `content_visuals.css:2`: hides table header row and generates per-cell labels through `td:before` below 760px | Mobile tables become stacked cards, and labels depend on CSS-generated content. Accessibility-tree behavior and table relationships must be tested rather than inferred. Wide non-visual tables also depend on overflow wrappers. | Readers may misassociate size/protein/version fields, particularly the 375g vs 750g comparison. | Keep semantic headers, verify with accessibility tree and screen reader, and select a per-table pattern: horizontally scrollable comparison with visible hint or genuine definition-list cards with explicit labels. Do not hide important comparison data. |
| B06 / Medium | Ingredient checker and cost calculator / validation feedback | `gap-tools.js:20–36` | Both tools expose live text results, positive-number checks and bounded matching. However empty/error/success styling is not structurally distinct and long results can change page height. These are code-backed state-design gaps, not observed failed calculations. | Errors or a no-match result may be harder to interpret during a purchase decision; “no match” must not look like certification. | Design state-specific inline feedback with clear text hierarchy and repeat the non-certification boundary beside results; retain masking and no-save behavior. Test invalid, empty and long pasted inputs. |
| B07 / Medium / verification gate | Global / responsive accessibility and performance | `refinement.css:56–74` has 760, 1050 and 360px behavior; explicit focus rules at line 10; reduced-motion rules in `ux.py:41` | The code contains breakpoints, 48px control minimums and visible focus support. None proves a 1440/768/390 render, 200% zoom, keyboard order, touch behavior, LCP/INP/CLS or AA compliance. | Shipping a redesign without this evidence can regress access and confidence despite static SEO checks passing. | Require screenshots and interactive task checks at the three requested widths before implementation acceptance. Field metrics and lab metrics must be reported separately. |

## Existing strengths to retain

- `refinement.css:10` provides visible outlines for links, buttons, inputs, textareas, selects, summary and tabindex targets.
- Existing menu state uses `aria-expanded` / `aria-controls`, Escape closes it and returns focus (`dist/ux.js:1`).
- Product filters use pressed state and a live count; comparison filters retain real table rows.
- Reading line length is deliberately bounded (`refinement.css:22`, max-width 760px). This is a source fact, not an assessment of actual text measure at all viewports.
- Product images use contain behavior and intentional wrappers; source photo/product assets are compact WebP. Do not replace exact product imagery with generic lifestyle decoration.
- The ingredient checker states limited dictionary/no-match limitations and has masked text input; training log is a static blank CSV, not a collection form.
- Affiliate/reference-only branching, variant facts, structured-data constraints and analytics must remain invariant through redesign.

## Audit dimensions — provisional source assessment

| Dimension | Assessment | Confidence |
| --- | --- | --- |
| Accessibility | Partial implementation coverage (provisional 2/4), not a WCAG conformance finding | Source-only; keyboard/tree/contrast states unverified |
| Performance | Not scored | No current browser trace, Lighthouse or field data |
| Theming | Partial tokens (2/4) | Multiple semantic and legacy token layers confirmed; no dark-mode requirement is imposed on this project |
| Responsive | Not scored | Breakpoints exist; requested viewport screenshots pending |
| Implementation integrity | Partial (2/4) | Layered styles and duplicated state listeners confirmed; detector unavailable |

## Required next evidence

Parent should capture each template at 1440, 768 and 390px, including an offer product and a no-offer product, long guide/table, library, comparison and reading-path tool. Interaction checks should include menu opening/closing, focus, filter count, invalid calculator values, long ingredient input and download. Missing browser evidence must remain an explicit release gate rather than be replaced by source assumptions.

Questions skipped: parent owns the user-facing synthesis and confirmation of design direction. No implementation is authorized in this phase.
