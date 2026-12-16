# Germany Product Research — Selling Physical Products in Germany

Research project answering: **how can we make money selling products in Germany, which products, from which suppliers, at what margins, and under which legal requirements?**

Everything is stored locally in this folder and catalogued in a SQLite database.

## Quick start

- **Read the synthesis:** [`research/germany-seller-research-report.md`](research/germany-seller-research-report.md)
- **Independent fact-check memo:** [`research/fact-check-memo.md`](research/fact-check-memo.md) (tax/VAT/PPWR/Amazon fees/€3 duty verified; VAT threshold corrected to €9,000)
- **Read the Accio market-entry plan:** [`accio-deliverables/germany_market_entry_plan.md`](accio-deliverables/germany_market_entry_plan.md)
- **Read the compliance checklist:** [`accio-deliverables/germany_compliance_checklist.md`](accio-deliverables/germany_compliance_checklist.md)
- **Explore the data:** `sqlite3 data/germany_research.db`
- **Browse evidence screenshots:** [`screenshots/`](screenshots/)

## Folder structure

```
germany-product-research/
├── README.md
├── accio-deliverables/     # 6 files produced by Accio Work (Claude Opus 5.5)
│   ├── germany-niche-screen-10-products.md
│   ├── germany_market_entry_plan.md
│   ├── germany_compliance_checklist.md
│   ├── de_product_shortlist.xlsx     (Supplier Shortlist + Hero SKUs)
│   ├── de_unit_economics.xlsx        (Inputs, Unit Economics, Launch Budget, Ramp & Breakeven)
│   └── de_product_shortlist.csv
├── data/
│   ├── germany_research.db           # SQLite database (see tables below)
│   ├── build_research_db.py          # rebuild DB from source files
│   ├── amazon-de-verification-summary.csv
│   └── suppliers.csv, skus.csv, compliance_tasks.csv, findings.csv, sources.csv,
│       artifacts.csv, screenshots.csv (flat extracts)
├── screenshots/                      # PNG evidence (Accio outputs + Amazon.de searches)
├── sources/
│   └── fba-rate-card-2026-EN.pdf     # official Amazon Europe FBA Rate Card, effective 2 Nov 2026
└── research/
    └── germany-seller-research-report.md
```

## SQLite database tables (`data/germany_research.db`)

| Table | Rows | What it holds |
|---|---|---|
| `artifacts` | 11+ | Every deliverable/source file: path, category, description, origin, bytes, SHA-256 |
| `screenshots` | 9+ | Screenshot files with source URL, title, description, capture date |
| `suppliers` | 20 | Task 2 live Alibaba supplier options: SKU, supplier, location, years, verified, price range USD, MOQ, rating, landed cost, retail, contribution, margin, product URL, analyst note |
| `deep_suppliers` | 30 | Task 3 additional live suppliers (6 per SKU) with EUR price band, MOQ, material, red flags, confidence |
| `supplier_top2` | 10 | Task 3 top-2 ranking per SKU with negotiation target, landed cost, contribution, main risk |
| `skus` | 5 | The 5 launch SKUs: product, weight/carton, unit cost, landed cost, retail, net revenue, contribution, margin |
| `amazon_verification` | 14 | Live Amazon.de top-12 result check per niche: median/min/max rating, results <4.2, price range, bought-badge count, search result count |
| `sources` | 15 | URLs used for market/fee/compliance research with notes |
| `compliance_tasks` | 16 | German legal/tax/compliance obligations with detail, cost estimate, timing, status |
| `findings` | 14 | Key verified findings with evidence, confidence, implication |
| `accio_tasks` | 4+ | Log of Accio tasks run, status, artifacts produced, credit notes |

### Example queries

```sql
-- Verified suppliers sorted by SKU and price
SELECT sku, supplier, price_low_usd, price_high_usd, moq, supplier_rating, product_url
FROM suppliers WHERE verified = 'Yes' ORDER BY sku, price_low_usd;

-- Does the "top sellers under 4.2 stars" premise hold?
SELECT niche, median_rating, results_below_4_2, top_results_checked
FROM amazon_verification ORDER BY median_rating;

-- Compliance tasks and costs
SELECT area, task, cost_estimate, timing FROM compliance_tasks;

-- Screenshot evidence
SELECT filename, url, description FROM screenshots;
```

## Key findings at a glance

- **Recommendation:** private-label own brand on Amazon.de via FBA; start with **WS-01 modular steel pegboard tool board** (€44.90 retail) and **WS-02 magnetic tool holder bars** (€29.90), then **OF-01 aluminium laptop stand** (€34.90) and **OF-02 gas-spring monitor arm** (€69.90); balcony planter **BG-01** (€39.90) seasonal last.
- **Capital / returns (model estimate):** €14k lean / €29.9k full; break-even ~month 8; month-12 pre-tax profit ~€8k on ~€33k monthly revenue.
- **Verified market data:** HDE 2026 — German online revenue €92.3bn in 2025 (+3.9%), marketplaces 56.7% share (+5.9%). Amazon.de 423.4m visits Aug 2026; Otto €7.5bn GMV; Kaufland GMV +11.9%.
- **Verification correction:** live Amazon.de top-12 results in all 10 niches have median ratings **4.4–4.7** — the phase-1 "<4.2 stars" premise is not supported. Compete on a specific differentiated spec/bundle, not on an assumed quality gap.
- **Pricing corrections (Task 4):** OF-02 at €69.90 is 3.75× the identical suptek listing at €18.63 (4.4★, 1,578 reviews) → re-price to €29.90–32.90 or change product; OF-01 at €34.90 is above the whole €6.84–33.81 band → re-price to €24.90–27.90 or add a visible feature; WS-02 needs 5 bars or €24.90; WS-01 demand is contracting (−18.9% over 90 days) — treat as a November-peak volume SKU; BG-01 has extreme April seasonality (17.5× weakest month) — stock must land by end of January.
- **Legal setup (Task 5):** recommended entity is a German **UG (haftungsbeschränkt)** (€500–900 formation) — it is its own GPSR responsible person and avoids the packaging authorised representative required of non-German sellers since 12 Aug 2026; operating from abroad adds ~€2,000–4,000/yr of representatives. Private label makes you the GPSR "manufacturer". Full playbook, fillable GPSR technical file template and 43-task 12-week timeline included.
- **Fees (2026):** referral fees: DIY & Tools 13%, Computers 7%, Computer Accessories 15% up to €100, Lawn & Garden 15%; Professional plan €39/mo; FBA DE small parcel ≤1.4kg €3.15 (non-peak) / €3.37 (peak 15 Oct–14 Jan); 2% fuel surcharge from 2 Nov 2026.
- **Compliance gate:** LUCID (free) + dual-system packaging licence; GPSR EU responsible person + technical file + German instructions; no CE/WEEE/batteries for these 5 SKUs; product liability insurance €300–600/yr; since 12 Aug 2026 non-German sellers need a German packaging authorised representative (€170–490/yr); from 1 Jul 2026 EU €3 duty per item on parcels ≤€150.

## Notes / caveats

- Supplier prices, MOQ and ratings are live Alibaba listings captured via Accio ProductSearch on 16 Dec 2026 — verify directly with suppliers before ordering.
- Margin figures are model estimates from `de_unit_economics.xlsx`, not quotes. Re-check the Amazon.de fee schedule for the exact browse node.
- Chrome blocked automatic multiple downloads from Accio; the `.xlsx` files were retrieved via the Accio workspace API and verified (SHA-256 of `de_unit_economics.xlsx`: `18cf88eb0390ba1a68183aaffd16e71a475826a37b0322f9d6633a2be55e615d`).

## Deliverables index (37 artifacts, 22 screenshots)

### Accio deliverables

| File | What it is |
|---|---|
| `accio-deliverables/de_account_health_checklist.xlsx` | Account health checklist (7 sheets): 20 metrics across Amazon/Otto/Kaufland, monthly tracker, warnings/IP/safety, 16 listing suppression triggers, appeal docs, audit schedule |
| `accio-deliverables/de_alternative_products.xlsx` | Replacement/alternative product sourcing: 30 live supplier records across 5 categories (dual arm, 360 laptop stand, heavy-duty arm, 5-bar magnetic set, 4-panel pegboard), Unit Economics, Ranking, Assumptions |
| `accio-deliverables/de_alternative_products_brief.md` | Brief ranking 5 alternative categories: D 5-bar magnetic set GO (40.3% CM), C heavy-duty arm GO (32.2%), E pegboard THIN, A dual arm NO-GO, B 360 laptop stand THIN |
| `accio-deliverables/de_brand_packaging_brief.md` | Brand, packaging & product-design brief: 10 brand names (HALTWERK recommended, KANTRO fallback), EUIPO classes/fees, German packaging panel copy, manual outlines, spec sheets, QC summary, storyboard, pre-print gates |
| `accio-deliverables/de_channel_comparison.xlsx` | Channel comparison workbook: 34-dim matrix, fee build-up for 15 SKU-channel combos, pricing & bundles, SKU-channel fit, 90-day plan, 30-item launch checklist, risk register |
| `accio-deliverables/de_competitor_keyword_research.xlsx` | Amazon.de competitor (top 10 per SKU), keyword map (15 targets/SKU), PPC launch plan, 8-week ACOS targets, commercial watchouts |
| `accio-deliverables/de_cs_returns_recall_sop.md` | Customer service, returns, warranty & recall SOP: SLAs, German/English templates, returns grading, statutory rights, GPSR incident/recall workflow, review responses, escalation matrix |
| `accio-deliverables/de_financial_scenarios.xlsx` | Revised financial model: 6 sheets (Revised Unit Economics, Scenarios, Cash Flow, Sensitivity, Tax & Funding, KPIs) with 1,533 live formulas |
| `accio-deliverables/de_gpsr_technical_file_template.md` | Fillable GPSR technical file template with 13 per-SKU sections, worked WS-01 example, risk scoring, hazard list, evidence register |
| `accio-deliverables/de_inventory_calendar.md` | Inventory calendar narrative: forecast, reorder policy, 20-PO calendar, cash finding (Plan A commercial vs Plan B EUR 15k executable), stress tests |
| `accio-deliverables/de_inventory_reorder_plan.xlsx` | Inventory & reorder plan (7 sheets): Forecast, Reorder Plan, Cash Timing, Storage, Triggers, Summary, Assumptions |
| `accio-deliverables/de_legal_setup_playbook.md` | German legal/tax setup playbook: entity, VAT, LUCID/VerpackDG, GPSR, CE/WEEE, insurance, EUIPO, EORI, 12-week timeline, go/no-go |
| `accio-deliverables/de_legal_templates_de.md` | German legal document templates: Widerrufsbelehrung + Muster-Widerrufsformular, AGB, Impressum, Datenschutzerklaerung, Gewaehrleistung/Garantie, marketplace seller info + GPSR block, placeholders, link matrix, English notes |
| `accio-deliverables/de_listing_copy_de.md` | Ready-to-use German Amazon.de listing copy for the 5 SKUs: title, 5 bullets, description, backend terms |
| `accio-deliverables/de_logistics_landed_cost.xlsx` | Logistics workbook (9 sheets): Inputs, SKU Specs, HS Codes, Freight, Landed Cost, Packaging, FBA Fees & Storage, Forwarder Selection |
| `accio-deliverables/de_negotiation_playbook.md` | Supplier negotiation playbook: per-SKU plans, 9-stage sequence with 9 email templates + WhatsApp/WeChat etiquette, PO terms narrative, payment protection, cost targets, backwards calendar |
| `accio-deliverables/de_otto_kaufland_playbook.md` | Otto & Kaufland expansion playbook: eligibility, fees, fulfilment, listing/ad tools, payouts, compliance, 90-day plan, budget, risks |
| `accio-deliverables/de_packaging_specs.md` | Per-SKU packaging, FBA prep and labelling spec (EAN, GPSR address, LUCID, carton marks, corner protection) |
| `accio-deliverables/de_po_terms_checklist.xlsx` | PO toolkit: 60-clause checklist (15 blocks), Negotiation Targets with live formulas + lever library, PO Summary Template, Supplier Risk Scorecard |
| `accio-deliverables/de_product_shortlist.csv` | Flat CSV export of the supplier shortlist (import-ready) |
| `accio-deliverables/de_product_shortlist.xlsx` | 20 live Alibaba supplier options across 5 SKUs + hero SKU summary (2 sheets) |
| `accio-deliverables/de_product_specs_qc.xlsx` | Specs (72 purchasable characteristics), QC (72 checks), Packaging (52 print-ready German panel rows), Content storyboard (55 rows: 7 images + 4 A+ per SKU) |
| `accio-deliverables/de_review_mining_template.xlsx` | Review mining toolkit: ASIN Buy List (50 listings), Theme Library (24 tags), Review Mining (~200 rows with dropdowns), Scoring Rubric, Decision Memo, KPI Dashboard |
| `accio-deliverables/de_rfq_templates.md` | 10 ready-to-send RFQ messages (top 2 suppliers per SKU) with 11 question blocks each |
| `accio-deliverables/de_sample_inspection_checklists.md` | 69 measurable sample/PSI checkpoints across the 5 SKUs with accept/reject criteria |
| `accio-deliverables/de_setup_timeline.xlsx` | 43-task setup tracker: Timeline, Gantt (12 weeks), Cost summary, Assumptions |
| `accio-deliverables/de_supplier_deep_dive.xlsx` | 30 new live suppliers (6 per SKU), top-2 ranking per SKU, not-captured fields, method legend |
| `accio-deliverables/de_tax_funding_notes.md` | Tax & funding notes: 29.8% combined tax, funding options, cash-flow timing, break-even guidance |
| `accio-deliverables/de_test_matrix.xlsx` | Test Matrix, Lab Budget, Certificate Verification, Priority Plan (totals computed from matrix rows) |
| `accio-deliverables/de_testing_certification_plan.md` | Product testing, certification & lab plan per SKU: regulatory status, standards, test plans, certificate verification, budget tiers, priority order |
| `accio-deliverables/de_unit_economics.xlsx` | Live unit-economics model: Inputs, Unit Economics, Launch Budget, Ramp & Breakeven |
| `accio-deliverables/de_validation_protocol.md` | 30-day product validation protocol: day-by-day steps, ASIN buy list, review mining, go/no-go scoring rubric, sample gates, decision memo |
| `accio-deliverables/germany-niche-screen-10-products.md` | Phase 1: screening of 10 German product niches (Amazon.de/Otto/Kaufland), €25-80 retail, margins and complaints |
| `accio-deliverables/germany_compliance_checklist.md` | German compliance checklist: entity, VAT, LUCID/VerpackG, GPSR, CE, WEEE, liability, costs, go/no-go |
| `accio-deliverables/germany_market_entry_plan.md` | Phase 2: go-to-market plan, 5 launch SKUs, supplier strategy, unit economics, 12-month roadmap, risks |

### Research & data

| File | What it is |
|---|---|
| `research/germany-seller-research-report.md` | Synthesis + verification report (all 16 tasks, corrections, pricing, financials, compliance) |
| `research/fact-check-memo.md` | Independent fact-check of tax/VAT/PPWR/Amazon fees/€3 customs duty |
| `data/germany_research.db` | SQLite database with artifacts, screenshots, suppliers (50), top-2 ranking, SKUs, Amazon verification, sources, compliance tasks, findings, task log |
| `data/amazon-de-verification-summary.csv` | Live Amazon.de top-12 ratings/prices for 14 queries across the 10 niches |
| `sources/fba-rate-card-2026-EN.pdf` | Official Amazon Europe FBA Rate Card (effective 2 Nov 2026) |
| `screenshots/` | 22 PNG evidence screenshots (Accio task outputs + Amazon.de searches) |
| `MANIFEST.md` | Full file manifest with SHA-256 hashes |

### Accio task log

| # | Task | Artifacts |
|---|---|---|
| 1 | Task 1 - German market: 10 rising Amazon niches | germany-niche-screen-10-products.md |
| 2 | Task 2 - Market-entry plan & 20 suppliers (new task 'German market: 10 rising Amazon niches (1)') | germany_market_entry_plan.md;  germany_compliance_checklist.md;  de_product_shortlist.xlsx;  de_unit_economics.xlsx;  de_product_shortlist.csv |
| 3 | Task 3 - Supplier deep-dive, RFQ pack, sample inspection plan (new task '(2)') | de_supplier_deep_dive.xlsx;  de_rfq_templates.md;  de_sample_inspection_checklists.md |
| 4 | Task 4 - Competitor, keyword & listing copy research (new task '(3)') | de_competitor_keyword_research.xlsx;  de_listing_copy_de.md |
| 5 | Task 5 - German legal & tax setup playbook, GPSR template, 12-week timeline (new task '(4)') | de_legal_setup_playbook.md;  de_gpsr_technical_file_template.md;  de_setup_timeline.xlsx |
| 6 | Task 8 - Otto & Kaufland expansion playbook + channel comparison (new independent task) | de_otto_kaufland_playbook.md;  de_channel_comparison.xlsx |
| 7 | Task 7 - Logistics, packaging, HS codes & landed-cost engineering (new independent task) | de_logistics_landed_cost.xlsx;  de_packaging_specs.md |
| 8 | Task 9 - Brand, packaging & product specs/QC brief (new independent task) | de_brand_packaging_brief.md;  de_product_specs_qc.xlsx |
| 9 | Task 10 - 30-day validation protocol, scoring rubric & review-mining toolkit (new independent task) | de_validation_protocol.md;  de_review_mining_template.xlsx |
| 10 | Task 6 - Financial stress test & revised pricing model (task '(5)') | de_financial_scenarios.xlsx;  de_tax_funding_notes.md |
| 11 | Task 11 - Supplier negotiation playbook, PO terms checklist & supplier risk scorecard (new independent task) | de_negotiation_playbook.md;  de_po_terms_checklist.xlsx |
| 12 | Task 12 - Product testing, certification & lab plan per SKU (new independent task) | de_testing_certification_plan.md;  de_test_matrix.xlsx |
| 13 | Task 13 - Alternative product sourcing to replace OF-02/OF-01 (new independent task) | de_alternative_products.xlsx;  de_alternative_products_brief.md |
| 14 | Task 15 - Customer service, returns, recall SOP & account health checklist (new independent task) | de_cs_returns_recall_sop.md;  de_account_health_checklist.xlsx |
| 15 | Task 16 - German legal document templates (new independent task) | de_legal_templates_de.md |
| 16 | Task 14 - Inventory planning, reorder calendar & working-capital plan (new independent task) | de_inventory_reorder_plan.xlsx;  de_inventory_calendar.md |
