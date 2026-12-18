# Her Strength Guide — sitewide SEO audit

Audit date: November 30, 2026. Scope: all 29 canonical HTML pages, 25 other build resources, internal links/fragments, page metadata, heading structure, sitemap, image attributes, analytics loading, structured-data boundaries, URL normalization, domain configuration and external reference availability. This is an on-page/technical and editorial-risk audit, not a new keyword-volume study or GSC indexing report.

## Outcome

The emitted-HTML audit reports zero blocking errors across 29 pages. All 29 are reachable through links from the homepage. Production responses were checked against the exact local build. Existing article/product regression checks remain separate evidence for package facts, 8 affiliate destinations, 3 reference-only product profiles and visible FAQ/schema agreement.

The audit does **not** establish that all pages are indexed, that Google uses the specified canonicals, or that rankings/CTR will improve. No new GSC or GA reports were obtained and no paid SEO requests were made.

## Confirmed issues repaired in this release

| Finding | Prior evidence | Repair |
| --- | --- | --- |
| Heading-level jumps on 6 pages | Three article decision maps used H3 before the first H2; guides/protein/creatine index cards jumped H1 to H3 | Diagram step labels now use styled strong text; index card titles use H2. Existing article section hierarchy is preserved. |
| Abstract hub/page labels | “The reading room”, “The product library”, “A closer look before you choose”, and similar headings did not clearly name the page task | Updated titles/H1 on nine index, navigation and responsibility pages. Detailed guide/product titles retain their separately agreed intent. |
| Explicit index-file duplicates | Live `/index.html` and `/guides/choosing-protein/index.html` both returned 200 | Known index aliases now permanently redirect to their clean slash URL. Unknown files remain 404. |
| Combined URL variants could require extra hops | Host/scheme normalization ran separately from path cleanup | Host, HTTPS, explicit index file and known missing slash are normalized together. All query strings are preserved. |
| `www` unreachable | Cloudflare showed no `www` DNS record and no corresponding Worker domain; local resolution failed | Added the `www` custom-domain binding to the same existing Worker. Live HTTPS www now returns 301 to the canonical apex domain. No existing mail records were altered. |
| Incomplete article breadcrumb trail | Visible breadcrumbs omitted the current article or lacked an article parent; schema used a shorter trail | All four long-form articles now show Home → Guides/Reviews → current article. BreadcrumbList carries the same three destinations. |

The Worker test exercises all 29 direct pages, their index-file aliases and combined HTTP/www aliases, plus HEAD, 404 and preview noindex behavior: 91 local response checks. Live production redirects were separately verified; this is not merely a unit-test result.

## Checks and retained decisions

- Exactly one H1, title, description and self-referencing absolute canonical on each page; unique titles and descriptions across the 29-page inventory.
- Canonical URLs are clean HTTPS apex URLs without parameters/fragments. Sitemap inventory equals the canonical HTML inventory and includes tracked revision dates.
- All internal resources and linked fragments resolve in the build; all pages are reachable from home. The eleven products retain positive peer inbound coverage from the preceding product review.
- Meaningful images have alt text and explicit dimensions. No unmatched Whey+ product photograph is introduced; its brand-share fallback remains clearly distinct from a product photo.
- Article attribution remains the publishing Organization. No fabricated Person, datePublished, reviewedBy, Product, Offer, Review, AggregateRating or Dataset is introduced. Existing FAQs map only to visible questions/answers; neither tables nor checklists become FAQs.
- GA4 and Clarity code is present once per intended load path, and homepage Search Console verification remains. Script presence is not proof that the analytics dashboards received events.
- Production permits indexing. Missing pages return a genuine 404. Preview noindex and robots behavior pass the local Worker test; live workers.dev access timed out during this run, so fresh live preview verification remains unconfirmed.
- Three product titles are 66–68 characters. This is an editorial review note, not a hard SEO failure: exact flavor/package identity and the previously requested title format are retained. One comparison description is 119 characters and remains clear; it is not padded to an arbitrary character target.

## Remaining priorities

| Priority | Gap | Next action / dependency |
| --- | --- | --- |
| P1 | Training content is only about 125 words; it mainly directs readers to a trainer and other guides | Develop a substantive beginner orientation with authoritative movement/safety references, practical preparation and progress-recording guidance. Do not imply a personalized exercise prescription or fabricate coaching experience. |
| P1 | No working public editorial contact channel | Supply and verify a real public editorial email/contact destination before enabling a form or promising a response. Current contact copy remains candid rather than inventing an address. |
| P1 | Individual authorship/qualified clinical review is not established | Add real biographies/roles only when supplied and verified. Existing transparent Organization attribution is retained; credentials cannot be manufactured through markup. |
| P1 | Current visual, interaction and real-world performance evidence is absent | Browser connection failures prevented current desktop/mobile screenshots. No Core Web Vitals/Lighthouse score is claimed. Check layout, keyboard/touch interaction and field performance when access is available. |
| P1 | Search outcome/cannibalization data not available in this audit | Obtain query × page × position × country/device data from GSC before diagnosing CTR or cannibalization. Shared words on related pages are not proof of cannibalization. |
| P2 | Long-form coverage is concentrated on protein and creatine | Prioritize distinct beginner-training, meal-planning and recovery questions using evidence and keyword research; do not create thin menopause/cost pages that duplicate existing sections/tools. |
| P2 | Some manufacturer references resist automated fetches | Retain legitimate source links and label 403/429 as limited access, not dead links. Do not replace links with guessed canonical URLs. |

## Intent boundaries

- `/protein/`, `/creatine/`, `/guides/`, `/reviews/`, `/products/`: browsing and navigation; they do not claim to be competing best-product rankings.
- `/guides/choosing-protein/`: choosing a protein powder after 40, meal gap, label constraints and equal-protein cost.
- `/guides/without-sweeteners/`: ingredient and sweetener identification, with a local text checker.
- `/comparisons/protein-types/`: five source categories and their label/dietary distinctions.
- `/guides/creatine-basics/`: evidence and label comparisons after 50, with 40+ context.
- Eleven `/products/<slug>/` pages: exact product/variant facts, suitability considerations and verified or absent purchase destinations.
- `/reviews/warrior-blend-unflavored/`: the 750g reference label, kept separate from the 375g product profile.
- Trust/legal/tool pages: their actual user task. They are not forced into commercial keywords or expanded solely to hit word counts.

## Evidence files

- `sitewide-seo-audit-20261130.json`: static findings and per-page measurements.
- `sitewide-page-inventory-20261130.csv`: all 29 pages with titles, H1s, lengths, image/link counts and schema types.
- `sitewide-http-before-20261130.json`: pre-fix alias/domain HTTP observations.
- `sitewide-live-20261130.json`: deployment ID, live page byte matches and URL behavior.
- `sitewide-sources-assets-20261130.json`: separate reference availability and build-resource checks.
- Existing product/guide QA files retain the more detailed entity, commercial-link and schema assertions.

Method references: [Google canonicalization guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [title-link guidance](https://developers.google.com/search/docs/appearance/title-link). Redirects, canonical tags and sitemap entries should agree; title length alone is not a ranking rule.

## Final live verification

All 29 production pages and all 25 other build resources returned 200 and matched the deployed build byte for byte. Root and nested index-file aliases, HTTP without the trailing slash, and HTTPS www each returned a one-hop 301 to the intended clean HTTPS apex URL with query strings retained. A nonexistent path returned 404.

Twenty-four unique noncommercial references were checked separately: 6 returned 200, 2 returned 203, 11 returned 403, 2 returned 429, 2 redirected to FDA abuse-detection responses ending in 404, and 1 connection timed out. The FDA responses are not ordinary missing-page evidence. No link was removed solely because of these limited-access results. Primary research-tool retrieval in the recent article/product reviews supports retaining the corresponding sources; availability to every browser is not claimed.

Deployment: `a34aa7cd44bd478d8da0946030c34c5f`.

## Same-day autonomous follow-up

The training-depth action is now completed: `/training/` has approximately 1,290 words, eight sections, a preparation diagram, four CDC/NIDDK citations, three visible starting questions and an original blank CSV log. The guide index and reviews page link to it. Raster-image HTML dimensions now match the existing files. See `AUTONOMOUS-FOLLOWUP-20261130.md` and the live follow-up record. PageSpeed mobile measurement was attempted but timed out; it remains unverified. Public contact and individual identity/credentials still require real operator information.
