# Her Strength Guide — Design System
Status: current system documented from implementation; target system NOT approved. Browser visual inspection unavailable. This is not a claim that current rendering has been visually verified.
## Visual World
Current: warm editorial/supportive strength identity, original H monogram, mature-woman training stock photograph, product packshots and factual decision diagrams. Confirmed brand values: confidence, clarity, scientific restraint. Proposed: direction A editorial reading system, with bounded decision tools from B; awaiting user choice.
## Colors
Primary purple (#5B2D82) for action/identity; secondary purple (#8B5CB7) for supporting states; coral (#F97B8B) accent; warm white (#FAF7F2) base; dark gray (#2D2A32) text. Current source uses legacy and semantic token layers. Target: consolidate roles without changing the pinned palette. Coral is not a small white-text action background without verified contrast.
## Typography
Current: Montserrat headings, Inter body; body 18px desktop/17px small screens; article max width 760px; several heading overrides. Target: retain families; define one reading scale and one decision-table scale, verify at 200% zoom and three widths before approval.
## Layout
Current: max-width shell, hero split, card grids, article column, overflow tables and mobile table cards. Breakpoints at 760px and 1050px, narrow exception at 360px. Target: A reading-first, B comparison-first, C scenario-first alternatives described in DESIGN-REFERENCES. No new layout is normative yet.
## Spacing
Current: multiple inherited padding/margin declarations across build.py, vi2.py, ux.py, catalog.py, content_visuals.css, refinement.css and sitewide_seo.py. Target: one spacing scale with component ownership; values decided after rendered baselines, not by blind global replacement.
## Components
Current: nav/menu, guide cards, product cards, affiliate/reference-only hero, specifications, variant comparison, native details FAQ, calculators, radio finder, ingredient checker, source/footer blocks. **The Exact Version Rule:** imagery, heading, facts and purchase destination must identify one variant. **The Truth Before Action Rule:** evidence/unknown state and commission notice must be understandable before the purchase action.
## Images
Keep exact packshots; do not use a related product image for the text-only Whey+ hero. Lifestyle images provide context, never test evidence. Reuse documented sources, preserve useful alt and intrinsic dimensions. Target diagrams explain decisions, not decorative wellness scenes.
## Interaction
Retain native links/forms, pressed/expanded states, Escape menu behavior, result announcements, masked ingredient input and static log download. Target: one action hierarchy per section; keyboard and no-JS paths require validation. Motion remains restrained and respects reduced-motion preferences. No sticky purchase bar until obstruction/focus/disclosure tests pass.
