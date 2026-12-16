# Germany Product Research — Selling Physical Products in Germany

Research project answering: **how can we make money selling products in Germany, which products, from which suppliers, at what margins, and under which legal requirements?**

Built with **Accio Work (Claude Opus 5.5)** across **26 tasks** plus independent live verification and fact-checking. Everything is stored locally and catalogued in a SQLite database.

**🌐 Visual website:** https://jojomojo786.github.io/accio-germany-product-research/ — interactive charts, product scorecard, pricing checks, finance, compliance, roadmap, evidence gallery and searchable files.

## Quick start

- **Read the synthesis:** [`research/germany-seller-research-report.md`](research/germany-seller-research-report.md)
- **Investment-committee decision (final):** [`accio-deliverables/de_investment_memo.md`](accio-deliverables/de_investment_memo.md) + [`de_decision_matrix.xlsx`](accio-deliverables/de_decision_matrix.xlsx)
- **Independent fact-check memo:** [`research/fact-check-memo.md`](research/fact-check-memo.md) (tax/VAT/PPWR/Amazon fees/€3 duty verified; VAT threshold corrected to €9,000)
- **Explore the data:** `sqlite3 data/germany_research.db`
- **Browse evidence screenshots:** [`screenshots/`](screenshots/) (32 PNGs) · **Full file manifest:** [`MANIFEST.md`](MANIFEST.md)

## Final recommendation (Task 17 investment memo)

**CONDITIONAL GO — two SKUs, MOQ only.** Fund **D (HALTWERK 5-bar magnetic tool set, €27.90, 40.3% CM)** and **C (HALTWERK heavy-duty 34"/10 kg gas-spring monitor arm, €54.90, 32.2% CM)** on **€15,000 equity + €10–15k committed-undrawn facility**, overhead ≤€450/month. Kill OF-02; do not launch OF-01, 3-bar WS-02, A, B or E. WS-01 enters at M4–5 on a landed-cost gate; BG-01 is a November order.

**Open conflicts [C] to resolve before the capital decision:** Task 14's cash-basis inventory model says fixed commitments (€17,600) exceed the €15k equity cheque before stock; Task 6's €15k "sufficient" conclusion is accrual-based and double-counts setup. Task 17 also flags the €21,380 contribution figure runs advertising at 70% of plan — at full rates the same units contribute €13,431 (€7,900 swing). Setup budget should be €11,000, not €8,600. Task 18 fully-loaded margins for D/C are lower than Task 13 (D 28.8–32.6%; C 18.6–21.2% → C conditional on 1,000-unit price or bundling). Task 23 flags the CM basis gap (~11–13 pts ACOS headroom).

## Key verified findings

- **German market:** HDE Online-Monitor 2026 — online revenue €92.3bn in 2025 (+3.9%), marketplaces 56.7% share (+5.9%). Amazon.de 423.4m visits Aug 2026; Otto €7.5bn GMV; Kaufland GMV +11.9%.
- **"Under 4.2★" premise falsified:** live Amazon.de top-12 results across all 10 niches have median ratings 4.4–4.7 (niche averages 4.26–4.59). Compete on price/bundle/differentiated feature, not assumed quality gaps.
- **Pricing corrections (Task 4):** OF-02 €69.90 is 3.75× identical suptek listing at €18.63 (4.4★, 1,578 reviews) → kill/re-source; OF-01 €34.90 above whole €6.84–33.81 band → no-go; WS-02 needs 5 bars or €24.90; WS-01 demand −18.9% over 90 days; BG-01 April peak 17.5× weakest month.
- **Fees (2026):** referral DIY & Tools 13%, Computers 7%, Computer Accessories 15% up to €100, Lawn & Garden 15%; Professional plan €39/mo; FBA DE small parcel ≤1.4kg €3.15 non-peak / €3.37 peak; 2% fuel surcharge from 2 Nov 2026.
- **Compliance gate:** German UG recommended; LUCID + dual-system packaging licence; GPSR EU responsible person + technical file + German instructions; no CE/WEEE/batteries for these SKUs; product liability insurance €300–600/yr; non-German sellers need packaging authorised rep since 12 Aug 2026 (€170–490/yr); from 1 Jul 2026 EU €3 duty per item on parcels ≤€150. Testing: Tier B lean launch €10,010–19,860 (recommended); RoHS out of scope (REACH heavy-metal screening applies).
- **Logistics:** revised landed costs (500 units sea LCL) WS-01 €10.79/13.06, WS-02 €7.92/9.47, OF-01 €4.63/6.16, OF-02 €11.73/14.05, BG-01 €9.77/12.03; BG-01 fails on storage (€6.07 vs €5.74 contribution) unless redesigned to ~0.020 m³.
- **Alternative sourcing (Task 13/18):** D 5-bar magnetic set GO (fully loaded 28.8% @500 / 32.6% @1,000); C 34"/10 kg arm conditional GO (18.6% @500 / 21.2% @1,000); E pegboard & B 360° laptop stand thin; A dual arm no-go.
- **Growth/exit (Task 19):** Y2 €200k net rev / €22k EBITDA; Y3 €480k net rev / €62k EBITDA / SDE €100k; exit 2.5–4.0× SDE → EV €250–400k, proceeds €280–430k (~15–25× on €15k).

## Folder structure

```
germany-product-research/
├── README.md · MANIFEST.md · .gitignore
├── accio-deliverables/     # 47 Accio deliverables (Markdown + XLSX + CSV)
├── data/                   # SQLite DB, CSV extracts, helper scripts
├── research/               # synthesis report + fact-check memo
├── screenshots/            # 32 PNG evidence screenshots
└── sources/                # official Amazon Europe FBA Rate Card PDF (effective 2 Nov 2026)
```

## SQLite database tables (`data/germany_research.db`)

| Table | What it holds |
|---|---|
| `artifacts` | Every deliverable/source file: path, category, description, origin, bytes, SHA-256 |
| `screenshots` | Screenshot files with source URL, title, description, capture date |
| `suppliers` | Task 2 live Alibaba supplier options (20) |
| `deep_suppliers` | Task 3 additional live suppliers (30) with EUR price band, MOQ, material, red flags |
| `supplier_top2` | Task 3 top-2 ranking per SKU with negotiation target, landed cost, contribution, risk |
| `skus` | The 5 launch SKUs with unit economics |
| `amazon_verification` | Live Amazon.de top-12 result check per niche (14 queries) |
| `sources` | URLs used for market/fee/compliance research with notes |
| `compliance_tasks` | German legal/tax/compliance obligations with cost estimate, timing, status |
| `findings` | Verified findings with evidence, confidence, implication |
| `accio_tasks` | Log of all 26 Accio tasks run, status, artifacts produced |

## Accio deliverables (47)

| File | What it is |
|---|---|
| `accio-deliverables/de_90_day_launch_plan.md` | Week-by-week 90-day launch execution plan for D and C: W1-W13 table with owners/gates/spend, Gate 1 W7-8 signed PI, Gate 2 W13 25+ reviews >=4.3 stars, Tier B tests EUR 2,580-4,960, cash peak EUR 18,500-19,500 |
| `accio-deliverables/de_account_health_checklist.xlsx` | Account health checklist (7 sheets): 20 metrics across Amazon/Otto/Kaufland, monthly tracker, warnings/IP/safety, 16 listing suppression triggers, appeal docs, audit schedule |
| `accio-deliverables/de_alt_rfq_pack.md` | Ready-to-send RFQs for GO alternatives D (5-bar magnetic set: Kings, U Polemag) and C (heavy-duty 34/10kg arm: Master Electric, Micron) with pass/fail reply check |
| `accio-deliverables/de_alt_supplier_validation.xlsx` | Alternative supplier validation: scoring of 12 suppliers, Checklist D (16 items), Checklist C (18 items), Unit Economics 8 cases + sensitivities, Next Steps & Risks |
| `accio-deliverables/de_alternative_products.xlsx` | Replacement/alternative product sourcing: 30 live supplier records across 5 categories (dual arm, 360 laptop stand, heavy-duty arm, 5-bar magnetic set, 4-panel pegboard), Unit Economics, Ranking, Assumptions |
| `accio-deliverables/de_alternative_products_brief.md` | Brief ranking 5 alternative categories: D 5-bar magnetic set GO (40.3% CM), C heavy-duty arm GO (32.2%), E pegboard THIN, A dual arm NO-GO, B 360 laptop stand THIN |
| `accio-deliverables/de_brand_packaging_brief.md` | Brand, packaging & product-design brief: 10 brand names (HALTWERK recommended, KANTRO fallback), EUIPO classes/fees, German packaging panel copy, manual outlines, spec sheets, QC summary, storyboard, pre-print gates |
| `accio-deliverables/de_brand_story_haltwerk.md` | HALTWERK brand story (147 German words), 5 brand values, 3 taglines |
| `accio-deliverables/de_channel_comparison.xlsx` | Channel comparison workbook: 34-dim matrix, fee build-up for 15 SKU-channel combos, pricing & bundles, SKU-channel fit, 90-day plan, 30-item launch checklist, risk register |
| `accio-deliverables/de_competitor_keyword_research.xlsx` | Amazon.de competitor (top 10 per SKU), keyword map (15 targets/SKU), PPC launch plan, 8-week ACOS targets, commercial watchouts |
| `accio-deliverables/de_creative_copy_d_c.md` | German A+ content & creative copy for D (5-bar magnetic set) and C (34/10kg arm): 7 image briefs each, 5 A+ modules, 3 video scripts, 5 Sponsored Brands headlines, compliance notes |
| `accio-deliverables/de_cs_returns_recall_sop.md` | Customer service, returns, warranty & recall SOP: SLAs, German/English templates, returns grading, statutory rights, GPSR incident/recall workflow, review responses, escalation matrix |
| `accio-deliverables/de_decision_matrix.xlsx` | Decision matrix workbook (6 sheets): Cover/GO conditions, Options comparison, Capital scenarios, Portfolio scorecard (10 SKUs), Risk register, Milestones |
| `accio-deliverables/de_faq_objections_d_c.md` | German FAQ, Produktdetails answers & objection-handling copy for D and C (20 FAQs, 16 detail rows, 10 objection responses) with compliance guardrails and 6 blocking items |
| `accio-deliverables/de_financial_scenarios.xlsx` | Revised financial model: 6 sheets (Revised Unit Economics, Scenarios, Cash Flow, Sensitivity, Tax & Funding, KPIs) with 1,533 live formulas |
| `accio-deliverables/de_gpsr_technical_file_template.md` | Fillable GPSR technical file template with 13 per-SKU sections, worked WS-01 example, risk scoring, hazard list, evidence register |
| `accio-deliverables/de_growth_exit_plan.md` | Year 2-3 growth & exit plan: Y2 EUR 200k net rev / EUR 22k EBITDA, Y3 EUR 480k / EUR 62k EBITDA, Pan-EU sequencing, exit 2.5-4.0x SDE -> EV EUR 250-400k |
| `accio-deliverables/de_inventory_calendar.md` | Inventory calendar narrative: forecast, reorder policy, 20-PO calendar, cash finding (Plan A commercial vs Plan B EUR 15k executable), stress tests |
| `accio-deliverables/de_inventory_reorder_plan.xlsx` | Inventory & reorder plan (7 sheets): Forecast, Reorder Plan, Cash Timing, Storage, Triggers, Summary, Assumptions |
| `accio-deliverables/de_investment_memo.md` | Investment-committee decision memo synthesizing Tasks 1-18: CONDITIONAL GO two SKUs MOQ-only (D 5-bar magnetic set, C 34/10kg arm), EUR 15k equity + EUR 10-15k facility, capital conflict resolved, fourth conflict on ads, five GO conditions |
| `accio-deliverables/de_legal_setup_playbook.md` | German legal/tax setup playbook: entity, VAT, LUCID/VerpackDG, GPSR, CE/WEEE, insurance, EUIPO, EORI, 12-week timeline, go/no-go |
| `accio-deliverables/de_legal_templates_de.md` | German legal document templates: Widerrufsbelehrung + Muster-Widerrufsformular, AGB, Impressum, Datenschutzerklaerung, Gewaehrleistung/Garantie, marketplace seller info + GPSR block, placeholders, link matrix, English notes |
| `accio-deliverables/de_listing_copy_de.md` | Ready-to-use German Amazon.de listing copy for the 5 SKUs: title, 5 bullets, description, backend terms |
| `accio-deliverables/de_logistics_landed_cost.xlsx` | Logistics workbook (9 sheets): Inputs, SKU Specs, HS Codes, Freight, Landed Cost, Packaging, FBA Fees & Storage, Forwarder Selection |
| `accio-deliverables/de_negotiation_playbook.md` | Supplier negotiation playbook: per-SKU plans, 9-stage sequence with 9 email templates + WhatsApp/WeChat etiquette, PO terms narrative, payment protection, cost targets, backwards calendar |
| `accio-deliverables/de_otto_kaufland_playbook.md` | Otto & Kaufland expansion playbook: eligibility, fees, fulfilment, listing/ad tools, payouts, compliance, 90-day plan, budget, risks |
| `accio-deliverables/de_packaging_inserts_d_c.md` | German packaging insert / quick-start cards & compliant review-request wording for D and C: A6 double-sided cards, magnet/gas-spring warnings, review policy no-gos, disposal/recycling notes, printer specs |
| `accio-deliverables/de_packaging_specs.md` | Per-SKU packaging, FBA prep and labelling spec (EAN, GPSR address, LUCID, carton marks, corner protection) |
| `accio-deliverables/de_po_terms_checklist.xlsx` | PO toolkit: 60-clause checklist (15 blocks), Negotiation Targets with live formulas + lever library, PO Summary Template, Supplier Risk Scorecard |
| `accio-deliverables/de_ppc_plan_d_c.md` | Amazon.de PPC campaign structure & keyword/negative plan for D and C: 4 campaign types, 25 exact/15 phrase/10 broad/30 negatives per SKU, bids, budgets, 8-week ACOS glide, Task 4 transfer table |
| `accio-deliverables/de_product_shortlist.csv` | Flat CSV export of the supplier shortlist (import-ready) |
| `accio-deliverables/de_product_shortlist.xlsx` | 20 live Alibaba supplier options across 5 SKUs + hero SKU summary (2 sheets) |
| `accio-deliverables/de_product_specs_qc.xlsx` | Specs (72 purchasable characteristics), QC (72 checks), Packaging (52 print-ready German panel rows), Content storyboard (55 rows: 7 images + 4 A+ per SKU) |
| `accio-deliverables/de_review_mining_template.xlsx` | Review mining toolkit: ASIN Buy List (50 listings), Theme Library (24 tags), Review Mining (~200 rows with dropdowns), Scoring Rubric, Decision Memo, KPI Dashboard |
| `accio-deliverables/de_rfq_templates.md` | 10 ready-to-send RFQ messages (top 2 suppliers per SKU) with 11 question blocks each |
| `accio-deliverables/de_sample_inspection_checklists.md` | 69 measurable sample/PSI checkpoints across the 5 SKUs with accept/reject criteria |
| `accio-deliverables/de_setup_timeline.xlsx` | 43-task setup tracker: Timeline, Gantt (12 weeks), Cost summary, Assumptions |
| `accio-deliverables/de_supplier_deep_dive.xlsx` | 30 new live suppliers (6 per SKU), top-2 ranking per SKU, not-captured fields, method legend |
| `accio-deliverables/de_supplier_due_diligence_d_c.md` | Supplier due-diligence & onboarding checklist for D/C suppliers: document matrix with verification tests, 8 verification steps, red flags, sample budget ~EUR 740 / programme ~EUR 1,750, W1-W8 onboarding, scorecard (Kings 2.75, U Polemag 3.55, Master Electric 3.70, Micron 3.50) |
| `accio-deliverables/de_tax_funding_notes.md` | Tax & funding notes: 29.8% combined tax, funding options, cash-flow timing, break-even guidance |
| `accio-deliverables/de_test_matrix.xlsx` | Test Matrix, Lab Budget, Certificate Verification, Priority Plan (totals computed from matrix rows) |
| `accio-deliverables/de_testing_certification_plan.md` | Product testing, certification & lab plan per SKU: regulatory status, standards, test plans, certificate verification, budget tiers, priority order |
| `accio-deliverables/de_unit_economics.xlsx` | Live unit-economics model: Inputs, Unit Economics, Launch Budget, Ramp & Breakeven |
| `accio-deliverables/de_validation_protocol.md` | 30-day product validation protocol: day-by-day steps, ASIN buy list, review mining, go/no-go scoring rubric, sample gates, decision memo |
| `accio-deliverables/germany-niche-screen-10-products.md` | Phase 1: screening of 10 German product niches (Amazon.de/Otto/Kaufland), €25-80 retail, margins and complaints |
| `accio-deliverables/germany_compliance_checklist.md` | German compliance checklist: entity, VAT, LUCID/VerpackG, GPSR, CE, WEEE, liability, costs, go/no-go |
| `accio-deliverables/germany_market_entry_plan.md` | Phase 2: go-to-market plan, 5 launch SKUs, supplier strategy, unit economics, 12-month roadmap, risks |

## Accio task log (26 tasks)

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
| 17 | Task 18 - Alternative product RFQ pack & supplier validation for GO alternatives D and C (new independent task) | de_alt_rfq_pack.md;  de_alt_supplier_validation.xlsx |
| 18 | Task 17 - Investment committee decision memo & decision matrix (new independent task) | de_investment_memo.md;  de_decision_matrix.xlsx |
| 19 | Task 19 - Year 2-3 growth & exit plan (new independent task) | de_growth_exit_plan.md |
| 20 | Task 20 - German A+ content & creative copy for GO products D and C (new independent task) | de_creative_copy_d_c.md |
| 21 | Task 21 - 90-day launch execution plan for D and C (new independent task) | de_90_day_launch_plan.md |
| 22 | Task 22 - German FAQ, Produktdetails answers & objection-handling copy for D and C (new independent task) | de_faq_objections_d_c.md |
| 23 | Task 23 - Amazon.de PPC campaign structure & keyword/negative plan for D and C (new independent task) | de_ppc_plan_d_c.md |
| 24 | Task 24 - Supplier due-diligence & onboarding checklist for D and C (new independent task) | de_supplier_due_diligence_d_c.md |
| 25 | Task 25 - German packaging inserts, quick-start cards & compliant review-request copy for D and C (new independent task) | de_packaging_inserts_d_c.md |
| 26 | Task 26 - HALTWERK brand story, values & taglines (new independent task) | de_brand_story_haltwerk.md |

## Notes / caveats

- Supplier prices, MOQ and ratings are live Alibaba listings captured via Accio ProductSearch on 16 Dec 2026 — verify directly with suppliers before ordering.
- Margin figures are model estimates, not quotes. Re-check the Amazon.de fee schedule for the exact browse node.
- Legal templates and playbooks are drafts requiring German lawyer/Steuerberater review before use.
- Git repository: https://github.com/jojomojo786/accio-germany-product-research
