# Her Strength Guide

Production: https://herstrengthguide.com/ . Audience: women 40–60 beginning strength training.

Build from this directory: `python build.py`. Local preview: `python -m http.server 8765 --directory dist`. Build the Cloudflare Worker: `python build_worker.py`.

29 pages, 11 product guides and 8 checked affiliate purchase destinations. Three profiles remain reference-only. The training orientation includes an original blank CSV log; no entries are uploaded.

QA: `python audit_sitewide.py`, `python check_products.py`, `python check_product_seo.py`, `python check_product_refresh.py`, `python check_protein_cluster.py`, and `node check_worker.mjs` after building the Worker. See docs for source evidence, live checks and unverified browser/performance items.

Production permits indexing; workers.dev uses noindex. Public editorial contact and individual author/reviewer details remain dependent on verified operator information.
