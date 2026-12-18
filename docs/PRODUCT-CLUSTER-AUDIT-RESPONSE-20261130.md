# Eleven product pages: audit response and implementation

Scope: all eleven existing product profiles, existing supporting guide links, the disclosure explanation, and a small protein-to-creatine navigation bridge. No new products, paid keyword calls, price snapshots, ratings or clinical claims were added.

## Confirmed and repaired

1. Casein's misplaced whey sentence now identifies casein. Egg+'s misplaced whey sentence now identifies egg-white protein and asks readers to check the egg-allergen information; it does not promise milk-allergy safety. Whey Factors no longer carries the plant-based sentence.
2. All remaining “inspected” wording in these eleven rendered pages is replaced by explicit attribution to the label image in the retailer listing. No handling or personal testing of a physical tub is implied.
3. Warrior Blend's specification Version includes 375g. Two main headings carry 375g; a five-column reference table distinguishes 375g/15 servings/19g protein from 750g/30 servings/25g powder/19g protein/UPC 814784024295. The smaller package's **25g is labeled arithmetic (375g ÷ 15), not a verified scoop instruction**. Full ingredients and facility notices are not transferred between sizes. The 750g review is linked beside the limitation and in the size table.
4. Every profile now has a distinct hero introduction, version-comparison question and paragraph, plus a 40–60 word answer under What distinguishes. Existing topic headings and truthful method, price and dose boundaries remain.
5. Specification tables add Servings, Serving size, Protein per serving and Sweetener status. Values distinguish manufacturer information, retailer label images, arithmetic, not-applicable creatine fields, and unresolved exact-flavor information. Missing Casein+ serving/protein information is not filled from an alternative card or another flavor.
6. Eight verified affiliate products retain one exact hero CTA each, with an explicit commission notice before the button. The repeated lower purchase button becomes an exact-version verification section. The three reference-only profiles retain zero purchase buttons and no offer section.
7. Product titles now consistently use product/variant + Guide + Her Strength Guide. Full product names remain in H1; a few title names are shortened without changing the variant to avoid unnecessary length.
8. All eleven existing graphs receive one Article with the actual H1/description/revision date and Organization attribution, and one FAQPage generated strictly from the two visible native details/summary answers. primaryImageOfPage matches the final social image. No Person, publication date, reviewedBy, Product, Review, AggregateRating, Dataset, Offer, price or rating data was added.
9. Requested sweetener/source-comparison bridges are present, and both creatine pages retain their creatine buying-guide routes. Protein peer cards rotate across all nine protein profiles; both creatine pages link to each other. Every product receives at least one peer inbound route. Alternative card quantities are explicitly attributed to the named alternative. Creatine pages explain that linked protein profiles are not interchangeable creatine alternatives.
10. Disclosure now names the actual Amazon purchase destinations and makes the commission-independent inclusion/comparison policy explicit. The protein hub has a small link to the existing creatine hub without changing its organization.

## Findings that differed from the current source

- Whey+ already had a **text-only product hero**; the concentrate image identified in the report belongs to a related product card, not that hero. No matching unflavored photo is currently established, so the text-only hero is retained. Its WebPage now explicitly identifies the same original branded share-default image used by OG. No generic image is labeled as a Whey+ product photograph.
- The 375g page already had a contextual link to the 750g review from the previous change set. This task adds a better-positioned limitation/table route rather than claiming the previous page had no link.
- The report refers to a separate 55-rewrite change package, but that package was not attached. Original product-specific paragraphs were implemented from the supplied report and existing evidence; this is not a claimed literal application of an unseen file.
- The report's FAQ eligibility statement is outdated. FAQ schema is implemented as explicitly requested with no Google rich-result or ranking promise.
- Natural Factors' old source URL returned 429 without exposing a canonical tag during this run. The research tool could read the page, so it remains a useful source and is not declared broken. No unverified replacement canonical URL was guessed.
- Source research could read Sunwarrior pages, but native-browser manufacturer-link verification remains uncompleted because of prior CUA connectivity failures. WAF/429 results are not treated as true 404s.
- The existing Sunwarrior creatine clinician-referral sentence is retained. It is not copied into Legion's page; the intentional asymmetry from the report is preserved.

## Validation

`check_product_refresh.py` verifies entity corrections, package disambiguation, declared spec rows, 40–60 word distinctive paragraphs, source attribution wording, one/zero CTA branching, disclosure ordering, exact affiliate ASINs, three distinct alternative cards, positive peer inbound for all eleven, allowed schema types, and primary-image fallback. Existing all-page metadata/schema checks, product SEO checks, local asset/link checks, and article-cluster checks also pass. Live checks are recorded separately after deployment.

Limits: no current desktop/mobile screenshots, manufacturer checkout/stock verification, GSC inspection, certification validation, hands-on tests, order attribution, or new traffic/ranking claims.
