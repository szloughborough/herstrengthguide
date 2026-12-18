# Assessment A — business UX and design hypotheses

Date: 2026-12-04. Independent Assessment A; Assessment B output was not read. No production files changed. Scope is the current static build and its generator, not the stale localhost tab. Parent agent owns browser evidence collection.

## Evidence boundary

No browser screenshots were available to this assessor. Consequently this document does **not** grade actual composition, visual sophistication, mobile fit, contrast compliance or perceived AI-template quality. Source-backed facts below are separated from hypotheses requiring the 1440/768/390 captures. No aggregate heuristic score is justified without that evidence. This is an incomplete visual assessment until parent-supplied captures are reviewed.

## Business model and critical path

This is an American English editorial affiliate guide for women 40–60 beginning strength training, not a SaaS landing page and not a brand-owned store. Primary reader task: understand a need, distinguish source/sweetener/variant, inspect a suitable exact product, then optionally check its current Amazon offer. Commercial success should be measured as qualified guide → product → exact affiliate clicks, with readability and disclosure retained. No sales or health outcome can be inferred from clicks.

The site has 11 product profiles: eight have purchase destinations and three deliberately have none. A redesign must visually distinguish those states without making the reference-only products look defective or inventing purchase links. Strength-training orientation, label comparison and calculators are legitimate noncommercial outcomes.

## Template representatives for parent capture matrix

| Template/state | Representative | Specific evidence to inspect |
| --- | --- | --- |
| Persuasion/home | `/` | Hero hierarchy, primary/secondary buttons, four pathways versus article cards |
| Editorial index | `/guides/` | Mixed training photograph and nutrition diagrams; scan order and card density |
| Topic hub | `/protein/` | Guide entries plus nine product cards and creatine bridge |
| Product library/operate | `/products/` | Protein/creatine filter, result count, nine-versus-two option distribution |
| Product with offer | `/products/natural-factors-whey-unflavored/` | Long name, disclosure before CTA, unresolved spec values and eight-row table |
| Product without image/offer | `/products/legion-whey-isolate-unflavored/` | Text-only hero and relationship to picture-heavy related cards |
| Version-heavy product | `/products/sunwarrior-warrior-blend-unflavored/` | 375g/750g matrix, reference-only state, size-qualified links |
| Long editorial article | `/guides/choosing-protein/` | Decision map, TOC, eight sections, cost form, product-card tail |
| Ingredient tool | `/guides/without-sweeteners/` | Input limits, no-match explanation, labels and masked text area |
| Comparison | `/comparisons/protein-types/` | Five-type filter, two tables, source and sweetener distinctions |
| Label review | `/reviews/warrior-blend-unflavored/` | 750g identity and separation from 375g product |
| Training/download | `/training/` | Preparation diagram, long reading flow, CSV download |
| Reader-path tool | `/start-here/` | Three radio groups, result focus, reset, no-selection validation |
| Trust/support | `/our-approach/`, `/contact/` | Method clarity and honest unavailable-contact state |

Each representative needs full-page captures at 1440, 768 and 390. Some are variants within one template, intentionally included because omission is a serious conversion risk.

## Specific findings and hypotheses

| ID / severity | Page / component | Evidence | Diagnosis and user impact | Business effect | Recommended redesign |
| --- | --- | --- | --- | --- | --- |
| A01 / P1 | Product library / filter | `catalog.py`: filter values only all/protein/creatine; cards show brand, flavor and kind | The code cannot narrow by milk/egg/plant or sweetener preference; users must remember fields across profiles. Exact rendered load needs captures. | More browsing before finding a fit; potentially less qualified product traffic | Add source and sweetener facets backed only by verified values, include explicit unknown, retain count/reset and linkable profiles. Test whether two active facets suffice before adding more. |
| A02 / P1 | Protein hub / repeated catalogue | `catalog.py` appends all matching product cards to `/protein/` and core guides | Nine products are presented without a task-specific shortlist. Card appearance cannot be judged from code. | Broad discovery can overwhelm a new visitor; commercial paths compete with understanding | Give hub a clear choose-by-constraint entry; keep full catalogue accessible, progressively reveal only source-matched entries, never imply an evidence-free Best Overall. |
| A03 / P1 | All product pages / information priority | `product_refresh.py`: eight specification rows include multiple explicitly unresolved exact-flavor values | Unknowns are truthfully retained but the table does not distinguish decision-blocking uncertainty from contextual unknowns. | Readers may not know whether a product can be investigated or should wait; clicks may be unqualified | Use a compact confirmed/version/check-before-buy summary. Keep complete facts and limitations below, with source proximity. Avoid presenting unknown fields as favorable scores. |
| A04 / P1 | Whey+ / absent offer and image | `catalog.py`: `.product-hero.text-only`; `products.json` has no matched image; zero affiliate CTA | The state is valid, not a missing module. A uniform redesign could accidentally hide its important restriction or fill it with a related product photograph. | Misidentification creates trust and destination risk | Design an intentional reference-only hero with product name, package ID, concise uncertainty and guide CTA. No pseudo-image and no disabled purchase button suggesting an available offer. |
| A05 / P1 | Product detail / CTA persistence | `product_refresh.py`: one purchase CTA in hero, lower offer section converted to verification text | Later purchase intent has no nearby purchase control after facts. Actual scroll distance must be captured; moving CTA is not yet approved. | Readers who finish checking may have to return to the top | Test a final contextual CTA or mobile action bar with exact product name/version and disclosure access. Keep eight/three branching and exact affiliate href unchanged; avoid overlapping content at 390px. |
| A06 / P2 | Product alternatives / type semantics | `catalog.py`: creatine peers filled to three cards with protein profiles; `product_refresh.py` explains noninterchangeability | The heading still says alternatives while some entries serve a different task. The disclaimer fixes factual scope but requires extra interpretation. | Could distract from the actual comparison or encourage irrelevant clicks | Separate same-purpose alternatives from a clearly named related-learning route. Card count should follow available products, not a fixed three-card visual template. |
| A07 / P1 | Contact / user recovery | Current `/contact/` explicitly has no public channel | Users cannot actually submit a correction. This is a genuine missing service, not a styling problem. | Weakens accountability and may reduce trust in sensitive editorial material | Preserve honest state until a verified operator contact exists. Then provide an accessible correction flow with page URL and source fields; do not invent a mailbox or a form endpoint. |
| A08 / P2 | Header / brand microtype | `refinement.css`: logo small text 6px on mobile, hidden at <=360px; 17px logo | Source establishes very small secondary lettering, not its rendered legibility. | Small descriptor may add visual noise without helping identify the publication | Prefer the main wordmark plus a readable publication descriptor elsewhere; inspect actual 390px capture and zoom before choosing removal or reflow. |
| A09 / P2 | Brand language / shared surfaces | `refinement.css`: purple headings, rounded product cards, tinted answer blocks, asymmetric hero radius; `vi2.py` layers the legacy CSS | Repeated palette and boxes are code facts; “AI-generated appearance” is only a hypothesis until the page is viewed. | May weaken distinction if all information gets the same visual emphasis | Establish editorial, decision and commercial component roles with different spatial structures, not different random colors. Keep user-approved purple/coral identity unless a new direction is approved. |
| A10 / P1 | Long guides / learning and decision controls | `protein-guide-revised.html`: diagram → TOC → eight sections, table and calculator; product links span multiple information levels | User must understand diet, label and cost sequentially. The task is complex; task structure rather than extra decoration should carry the redesign. | Readers may miss the calculator or convert before understanding version limits | Test a concise decision summary and clear within-page routes: source, sweetener, cost, exact package. Keep full source text, semantic anchors and existing calculator inputs/results. |

## Cognitive load and personas

- First-time lifter: needs reassurance and a next step; the valid outcome may be training preparation without a purchase. Prioritize the reader path and guide hierarchy over catalogue prominence.
- Ingredient-constrained shopper: needs exact flavor/source/sweetener evidence, not a generic “for women” badge. Library facets and version warnings must reduce memory across pages.
- Ready-to-buy reader: needs confirmed package identity and the current destination. A purchase CTA must not suggest an unverified current price or certification.
- Keyboard/mobile reader: source declares focus rings, 48px control minima and reduced-motion handling. Those are positive implementation signals, **not** evidence that rendered focus order, clipping, tap behavior or all contrast pairs pass.

Questions skipped: user has explicitly requested three documented directions and approval before implementation; parent should ask for the direction after presenting the synthesized Phase 1 report. This assessment does not authorize implementation.
