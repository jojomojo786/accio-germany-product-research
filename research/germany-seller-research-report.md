# Selling Products in Germany — Research Synthesis & Verification Report

**Date:** 16 December 2026
**Author:** OpenCode research agent (synthesis of Accio Work deliverables + independent live verification)
**Project folder:** `/Users/adeelafzal/germany-product-research`
**Structured data:** `data/germany_research.db` (SQLite) + CSV extracts in `data/`

---

## 1. Executive summary

The goal was to find out **how to make money selling products in Germany**, **find products**, **download the files**, and **research them deeply**.

What was done:

1. **Accio Work** (Claude Opus 5.5) was used in two linked tasks on `https://www.accio.com/work/app`:
   - Phase 1 (pre-existing task): screened 10 German product niches → `germany-niche-screen-10-products.md`.
   - Phase 2 (new task): built a go-to-market plan, found 20 live Alibaba suppliers for 5 launch SKUs, and produced a unit-economics model, compliance checklist and CSV → 5 more artifacts.
2. All **6 Accio artifacts were downloaded** and stored in `accio-deliverables/` (the `.xlsx` files were fetched directly from the Accio workspace API because Chrome blocked multiple automatic downloads; SHA-256 verified for `de_unit_economics.xlsx`).
3. **Independent verification** was run on live Amazon.de search results (top 12 organic results per niche, 14 queries, captured 16 Dec 2026) and against Amazon's official 2026 fee schedule / FBA rate card and German/EU compliance sources.
4. **Screenshots** of Accio's outputs and the Amazon.de evidence were saved in `screenshots/` and indexed in the SQLite DB.
5. Everything (artifacts, screenshots, suppliers, SKUs, verification data, sources, compliance tasks, findings) is catalogued in **`data/germany_research.db`**.

**FINAL INVESTMENT-COMMITTEE RECOMMENDATION (Task 17, after all 18 tasks): CONDITIONAL GO — two SKUs, MOQ only.** Fund **D (5-bar magnetic tool set, 40.3% CM)** and **C (gas-spring arm re-scoped to 34"/10 kg, 32.2% CM)** on **€15,000 equity plus a €10–15k committed-undrawn facility**, overhead capped at €450/month. **Kill OF-02; do not launch OF-01, the 3-bar WS-02, A, B or E.** WS-01 enters at M4–5 on a landed-cost gate; BG-01 is a November order. Treasury is governed by Task 14 (suppliers paid two months before sale; Task 6 double-counts the same €15k; fixed commitments €17,600 exceed the equity cheque before a unit is bought) — Task 6 survives only as a profitability statement. A two-SKU MOQ launch loses €6,275–9,875 in year 1; approve it as validation spend against a €25–30k downside on the full plan, not as a P&L. Five binary GO conditions are in `de_decision_matrix.xlsx` → Cover. **Open conflict [C]:** the €21,380 contribution figure runs advertising at 70% of plan; at full rates the same 4,160 units contribute €13,431 (below fixed-cost base, a €7,900 swing) — re-run before the capital decision. Setup budget should be €11,000, not €8,600.

**Original bottom line recommendation (from the Task 2 Accio plan, adjusted by verification — superseded by the Task 17 recommendation above):**

- **Model:** private-label own brand, FBA on Amazon.de. Reject dropshipping and arbitrage: GPSR makes you the importer/responsible operator anyway, and thin margins cannot absorb 15% referral + FBA + returns.
- **Launch niche:** **workshop & tool organisation** (WS-01 modular steel pegboard set, WS-02 magnetic tool bars) — light, non-electrical (no CE, no WEEE, no battery law), low return risk, year-round demand. Pegboards are the more credible first SKU because tool bags are dominated by Stanley/Bosch/WORKPRO/AmazonBasics.
- **Second wave:** **OF-01 aluminium laptop stand** (highest margin %, tiny landed cost) and **OF-02 gas-spring monitor arm** (highest €/unit contribution).
- **Seasonal later:** **BG-01 balcony railing planter set** — good margin but bulky and must be ordered November / launched February.
- **Capital — revised and contested:** the original plan said €14,000 lean / €29,900 full. Task 6 (accrual model, revised prices) says **€15,000 is enough for the 5-SKU path** with a ~€4,300 cash trough and year-1 base case: €194,463 gross, €40,608 contribution, €23,008 EBITDA, €16,152 net. **But Task 14 (cash-basis inventory simulation) finds fixed commitments alone (€17,600) exceed €15,000 before any stock is bought; €15,000 buys only the MOQ floor (600 units) and yields 720 units sold / €3,134 contribution, while the full commercial plan (4,160 units) needs ~€50,000 capital.** Treat the real funding requirement as unresolved between ~€15k (slowed, MOQ-level launch) and ~€35k–50k (full plan) until reconciled.
- **Product portfolio revised by validation:** OF-02 is a **kill/no-go** (margin 2.9% at €32.90; identical suptek MD01A at €18.63; 11,031-review moat); OF-01 is **no-go at €34.90** (price 1.66× top-10 avg; 4,051-review moat; re-price to €24.90–27.90 with 360° differentiator or drop). Task 13 alternatives: **GO — 5-bar magnetic set (D, 40.3% CM at €27.90) and heavy-duty single arm re-scoped to 34"/10 kg (C, 32.2% CM at €54.90)**; pegboard upgrade (E) and 360° laptop stand (B) are thin; dual arm (A) no-go. WS-01 (3.40) and WS-02 (3.35) are conditional, BG-01 (2.50) conditional on seasonality.
- **Biggest gate is compliance, not competition:** LUCID + GPSR + German entity/tax setup; budget roughly €1,650–2,550 one-off and €700–1,450/year (plus bookkeeping) if operating through a German entity. Task 12 testing plan: Tier B lean launch €10,010–19,860 (recommended); Tier A compliance minimum €2,850–5,000.

**Critical verification finding:** the phase-1 premise that "top sellers average under 4.2 stars" is **not true in live Amazon.de results**. Across the 10 niches, top-12 organic median ratings are **4.4–4.7**, and only draught-proofing had a median near 4.4 with 4/12 results below 4.2. A second, independent pass in Task 4 confirmed measured niche averages of **4.26 (WS-01), 4.38 (WS-02), 4.59 (OF-01), 4.53 (OF-02), 4.44 (BG-01)**. The opportunity therefore cannot be "turn up with a better product and beat 4.0★ incumbents". It must be a **specific differentiated spec/bundle and realistic pricing** validated against the exact ASINs you intend to beat. Demand is real (many "500+ bought in past month" badges), but so is brand competition.

**Pricing corrections from Task 4 (important — revise the Accio plan before launch):**

| SKU | Accio planned retail | Observed competitor band / average | Task 4 recommendation |
|---|---|---|---|
| OF-02 monitor arm | €69.90 | €11.25–42.55, avg €24.24; the supplier model MD01A is on Amazon.de as suptek at **€18.63, 4.4★, 1,578 reviews** (planned price is 3.75× the identical device) | **Re-price to €29.90–32.90 or switch to a clearly different product** (e.g. dual arm or visible bundle) |
| OF-01 laptop stand | €34.90 | €6.84–33.81, avg €16.03; only Lamicall holds €33.81 with 360° rotation | **Re-price to €24.90–27.90 or add a visible differentiator** (360° rotating base, laptop grip, carry bag) |
| WS-02 magnetic bars | €29.90 | Competitors sell 5–6 bars for €22–31; our set has 3 bars | **Add 5 bars or lower price to €24.90**; do not start exact-match on "magnetleiste" (mostly knife-strip intent) |
| WS-01 pegboard | €44.90 | Avg €40.92 (€24.35–85.61); top-5 clicked products at 4.5★; demand **−18.9% over 90 days** | Keep as volume SKU with November peak, buy inventory tightly; do not treat as a growth SKU |
| BG-01 planter | €39.90 | Avg €31.27 (€22.87–38.71); extreme seasonality: busiest 13 weeks = **60.6% of annual volume**, April peak **17.5×** weakest month | Stock must be in the warehouse by end of January; no reorder after May |

---

## 2. How money is made selling products in Germany

### 2.1 Market context (verified)

| Indicator | Value | Source |
|---|---|---|
| German online revenue 2025 | **€92.3bn, +3.9% YoY** | HDE Online-Monitor 2026 (via byrd) |
| Marketplace share of online revenue | **56.7%**, growing **+5.9%** (faster than overall) | HDE Online-Monitor 2026 |
| Amazon.de visits (Aug 2026) | **423.4m** | byrd / Similarweb-type data |
| Otto visits (Aug 2026) | 56.4m; platform GMV **€7.5bn**; 12.6m active customers; open to DE/NL/PL/AT/FR/ES sellers in 2026; no own fulfilment | Otto Group / byrd |
| Kaufland.de visits (Aug 2026) | 31.9m; marketplace GMV **+11.9%** in FY2025; international **+124%**; NL launch Sept 2026 | Kaufland press / byrd |
| Amazon.de Professional selling plan | **€39/month excl. VAT** (Individual €0.99/item) | sell.amazon.de |

The Accio phase-1 report quoted €83.1bn (+3.2%) for "online goods" — a narrower goods-only scope (bevh/Datacloud Retail). Both sources agree directionally: **marketplaces are taking share and growing faster than the overall online market**.

### 2.2 Entry-model comparison

| Model | Verdict | Reason |
|---|---|---|
| **Private label + FBA** | **Recommended** | Controls product spec, listing, reviews and brand; only model that can escape the price war; Brand Registry unlocks A+ content, Sponsored Brands and Vine. |
| Retail/online arbitrage | Reject | No control over supply or defects; ~15% gross arbitrage margin cannot absorb referral + FBA + returns + advertising. |
| Dropshipping from China | Reject | Under GPSR you are the importer/responsible economic operator even without touching goods; 3–5 week delivery; from 1 Jul 2026 a €3 EU customs duty per item applies to parcels ≤€150. |

### 2.3 Amazon.de fee facts to model correctly (official, 2026)

**Referral fees (selected categories, sell.amazon.de/en/preisgestaltung):**

| Category | Referral fee |
|---|---|
| **DIY & Tools** (workshop SKUs likely here) | **13%** |
| Computers | 7% |
| Consumer Electronics | 7% |
| Electronic / Computer Accessories | 15% up to €100, 8% above €100 |
| Furniture | 15% up to €200, 10% above |
| Furniture Accessories | 13% |
| Household Essentials | 8% up to €20, 15% over €20 |
| Kitchen | 15% |
| Lawn & Garden (planters) | 15% |
| Office Supplies | 15% |
| Everything else | 15% |

Accio's model uses a **flat 15%** referral fee. For WS-01/WS-02 (likely DIY & Tools at 13%) that is conservative by roughly **€0.50–0.75/unit**; for OF-01/OF-02/BG-01 it is in the right range (verify actual browse node before pricing).

**FBA fulfilment fees (Amazon Europe Rate Card, effective 2 Nov 2026; DE/CEP, €, non-peak / peak 15 Oct–14 Jan):**

| Size tier | Weight | Non-peak CEP | Peak CEP |
|---|---|---|---|
| Small parcel ≤35×25×12 cm | ≤1.4 kg | €3.15 | €3.37 |
| Small parcel | ≤1.9 kg | €3.17 | €3.39 |
| Small parcel | ≤3.9 kg | €4.28 | €4.57 |
| Standard parcel ≤45×34×26 cm | ≤1.4 kg | €3.67 | €3.92 |
| Standard parcel | ≤1.9 kg | €3.69 | €3.94 |
| Standard parcel | ≤2.9 kg | €4.29 | €4.58 |
| Standard parcel | ≤3.9 kg | €4.83 | €5.16 |
| Standard parcel | ≤5.9 kg | €4.96 | €5.30 |
| Standard parcel | ≤8.9 kg | €5.77 | €6.16 |
| Standard parcel | ≤11.9 kg | €6.39 | €6.83 |

- A **2% fuel & logistics surcharge** applies to FBA fulfilment fees from **2 Nov 2026** (was 1.5%).
- **Low-Price FBA** exists for items priced ≤€20 incl. VAT (e.g. small parcel ≤400 g: €2.99 CEP non-peak).
- Storage (standard size, non-dangerous): **€27.54/m³/month Jan–Sep; €52.20 Oct–Dec**.
- **New Seller Incentives:** 10% rebate on first €45,000 eligible branded sales (total incentives up to €47,250); €90 shipping credit; up to €850 Sponsored Products credit; free monthly storage/removal/returns for eligible new FBA ASINs.

Accio's FBA assumptions (€3.60–€8.50/unit) are in the right range or conservative; the model should be re-run with the exact unit weight/dimensions once samples arrive.

---

## 3. The product shortlist (5 SKUs)

Source: `accio-deliverables/de_product_shortlist.xlsx` / `de_unit_economics.xlsx`; extracted to `data/skus.csv` and `data/suppliers.csv`.

| SKU | Product | Niche | Retail € | Base-case landed cost € | Contribution €/unit | CM % net |
|---|---|---|---|---|---|---|
| **WS-01** | Modular steel pegboard tool board, 38-pc set with hooks | Workshop | 44.90 | 9.23 | **11.78** | 31.2% |
| **WS-02** | Magnetic tool holder bar set, 3-pc (8"/12"/18") | Workshop | 29.90 | 7.07 | 6.62 | 26.3% |
| **OF-01** | Aluminium laptop stand, 6–10 level adjustable, foldable | Ergonomic office | 34.90 | 3.57 | **11.28** | 38.5% |
| **OF-02** | Single gas-spring monitor arm, 17–32", VESA 75/100 | Ergonomic office | 69.90 | 9.84 | **20.85** | 35.5% |
| **BG-01** | Balcony railing planter set, 3×60 cm, self-watering | Balcony gardening | 39.90 | 5.24 | 8.96 | 26.7% |

**Supplier starting points (20 live Alibaba options in DB):**

| SKU | Recommended first contact | Unit price | MOQ | Notes |
|---|---|---|---|---|
| WS-01 | Hangzhou Vcantiger Automobile Products Co., Ltd. | $8.30–8.90 | 200 sets | Complete 38-pc kit, Verified, 11 yrs, 4.8 supplier rating |
| WS-02 | Ningbo Dicong Machinery Co., Ltd. | $9.00 | 20 sets | Verified, 17 yrs, 60 cm bars |
| OF-01 | Shenzhen BHD Technology Co., Ltd. | $2.55–3.55 | 30 pcs | Verified, 14 yrs, 10-level alloy stand, low MOQ |
| OF-02 | Ningbo Charm-Tech Import & Export Corp. Ltd | $7.90–9.50 | 100 pcs | Verified, 13 yrs, 4.9 rating |
| BG-01 | Taizhou Shengerda Plastic Co., Ltd. | $3.00–4.60 | 200 pcs | Verified, 22 yrs, UV-stabilised PP |

Other supplier options include Jinhua Xuanrong (WS-01, $9–10.5, MOQ 100), Ningbo Wewin Magnet (WS-02, $1.8–2.1, MOQ 50), NingBo Finomag (WS-02, $3.5–8, MOQ 2), Shenzhen X-World (OF-01, $1.45–1.6, MOQ 10), Suptek/Yuanfan (OF-02, $8.99–9.99, MOQ 50), Taizhou Sol Plastics (BG-01, $5–30, MOQ 5) etc. See `suppliers` table.

### 3.1 Deep supplier dive (Task 3, 30 additional live suppliers)

`de_supplier_deep_dive.xlsx` adds **30 new live Alibaba suppliers (6 per SKU)** and a **top-2 ranking per SKU**; `data/deep_suppliers.csv` and `data/supplier_top2.csv` hold the same data. Key top-2 picks and negotiation targets:

| SKU | Rank 1 | Target | Rank 2 | Target |
|---|---|---|---|---|
| WS-01 | Hangzhou Vcantiger (38-pc kit) | $7.85 at 500+ sets (−8%) | Beijing Xunengsun (panel only, €2.92–3.71) | €2.95 at 500 pcs |
| WS-02 | Dailymag (double-sided, $6 for 12") | $5.40 at 500 pcs (−10%) | Hangzhou SDM Magnetics (OEM) | €4.55 at 300 pcs |
| OF-01 | Shenzhen BHD (10-level) | $2.60 at 1,000 pcs (−8%) | Shenzhen X-World (7-level, $1.45–1.60) | $1.50 at 1,000 pcs |
| OF-02 | Ningbo Charm-Tech | $7.60 at 500 pcs (−8%) | Ningbo Jiesheng (€8.36–8.93) | €8.20 at 500 pcs |
| BG-01 | Taizhou Shengerda (PP, UV) | $3.40 at 500 pcs (−11%) | Taizhou Zhuoxin (PVC trellis planter) | €7.00 at 500 sets |

Also delivered: **10 ready-to-send RFQ messages** (`de_rfq_templates.md`, 11 question blocks each — material/spec, drawings, carton/weight, certifications, OEM/packaging, sample cost, lead time, payment terms, Trade Assurance, FOB/CIF, lot traceability) and **69 measurable sample/PSI checkpoints** (`de_sample_inspection_checklists.md`) with Critical/Major/Minor accept-reject criteria tied to each SKU's complaint pattern, AQL II (Critical 0 / Major 2.5 / Minor 4.0), and cross-SKU production inspection rules.

Caveat: page-level fields (customization options, certifications/test reports, lead time) were **not exposed by the ProductSearch API** and are marked "not captured" in the workbook — the RFQs are designed to collect them. Do not assume any supplier holds REACH/RoHS/UV reports until they send them.

**Inconsistency to note:** the *Supplier Shortlist* sheet's landed cost/contribution uses the low-end quote (e.g. Vcantiger landed €8.95, contribution €12.06) while the *Hero SKUs* / *Unit Economics* sheet uses the base-case midpoint (WS-01 landed €9.23, contribution €11.78). Use the **Unit Economics** sheet as the planning base case (more conservative).

**Sourcing rules:** order 2–3 samples from 3 suppliers per SKU (~€150–300); use Trade Assurance; 30% deposit / 70% on pre-shipment inspection; book SGS/TÜV/QIMA inspection (€250–350/man-day); lead time 70–85 days door-to-FC by sea LCL; duty ~2.7% metal hardware / ~6.5% plastics on customs value; import VAT 19% recoverable. Commission a freedom-to-operate search (~€400) for pegboard slot geometry before ordering WS-01.

---

## 4. Live Amazon.de verification (16 Dec 2026)

**Method:** for each German head term, the first 12 organic `s-search-result` cards on Amazon.de were parsed for title, price, star rating and "bought in past month" badge. Data: `data/amazon-de-verification-summary.csv`; table `amazon_verification`; screenshots in `screenshots/amazon-de-*.png`.

| Niche / query | Rated results | Median rating | Range | Results <4.2 | Price range | With bought badge | Search result count |
|---|---|---|---|---|---|---|---|
| Laptop stands (`laptopständer`) | 12 | **4.7** | 4.6–4.7 | 0 | €8.39–56.99 | 6 | over 1,000 |
| Monitor arms (`monitorhalterung gasfeder`) | 12 | **4.5** | 4.1–4.7 | 1 | €20.32–55.32 | 6 | 367 |
| Kitchen (`schubladenauszug küche`) | 12 | **4.5** | 4.3–4.6 | 0 | €10.80–76.99 | 6 | — |
| Balcony raised beds (`hochbeet balkon`) | 12 | **4.4** | 3.4–4.5 | 3 | €22.99–109.80 | 3 | over 1,000 |
| Balcony privacy (`balkonsichtschutz`) | 12 | **4.45** | 3.5–4.6 | 2 | €9.99–48.95 | 7 | — |
| Laundry care (`wäscheständer wand`) | 11 | **4.5** | 4.3–4.6 | 0 | €24.99–59.95 | 11 | — |
| No-drill bathroom (`duschablage ohne bohren`) | 12 | **4.5** | 4.4–4.7 | 0 | €9.95–29.74 | 5 | — |
| Dog beds (`orthopädisches hundebett`) | 12 | **4.5** | 4.3–4.8 | 0 | €27.45–56.99 | 9 | — |
| Bicycle wall mounts (`fahrradhalter wand`) | 12 | **4.5** | 4.3–4.7 | 0 | €19.99–99.00 | 8 | — |
| Draught-proofing (`zugluftstopper`) | 12 | **4.4** | 4.0–4.6 | 4 | €6.79–21.99 | 3 | — |
| Bread proofing baskets (`gärkorb brot`) | 12 | **4.55** | 4.0–4.8 | 1 | €11.89–33.96 | 9 | — |
| Tool bags (`werkzeugtasche`) | 11 | **4.7** | 4.3–5.0 | 0 | €10.43–59.99 | 9 | over 4,000 |
| Pegboard tool walls (`pegboard werkzeug wand`) | 11 | **4.4** | 3.8–4.6 | 1 | €11.88–83.95 | 9 | 232 |
| Magnetic tool rails (`magnetleiste werkzeug`) | 12 | **4.6** | 4.4–4.6 | 0 | €10.45–35.99 | 10 | 296 |

**What this changes:**

1. **The "under 4.2★" thesis is false as a general market fact.** Only draught-proofing (low-price, commoditised) and a few sub-segments (trellis raised beds: 3.4★ at €59.99; 5-tier wooden bed 3.8★; some bread sets 4.0–4.2; one pegboard hook assortment 3.8★) show rating gaps.
2. **Demand is real and high.** Laptop stands show multiple "500+ bought in past month" badges at €8–23; dog beds 900+; laundry wall dryers 600–700+; tool bags/belts 400–500+; bicycle mounts 500+.
3. **Brand dominance is the real barrier.** Laptop stands: Amazon Basics, UGREEN, Babacom, Lamicall, BONTEC. Tool bags: Stanley, Bosch, WORKPRO, AmazonBasics. Monitor arms: BONTEC, HUANUO, Invision, AmazonBasics. Pegboards are the least brand-concentrated of the workshop options.
4. **Implication for the 5 SKUs:** OF-01 at €34.90 is 50–150% above the €13–23 best-selling laptop stands — the product must justify a premium with a visible, review-driven feature (e.g. 360° rotating base, 17" stability, foldability) and German-language content. WS-01 pegboard at €44.90 sits in the observed €26–54 pegboard/tool-wall band (Arebos €26.51, tectake €41.79, Keepo €48) — pricing is credible. OF-02 at €69.90 sits above most single arms (€20–55) — needs clear load/VESA/desk-fit differentiation. BG-01 at €39.90 is within the observed €23–50 range for balcony raised beds.
5. **Listing density supports the launch pair:** Amazon.de returns only **232 results for "pegboard werkzeug wand"** and **296 for "magnetleiste werkzeug"**, versus **4,000+ for "werkzeugtasche"** (tool bags), **1,000+ for laptop stands** and **1,000+ for raised beds**. Pegboards and magnetic rails are the least crowded shortlisted searches — a strong argument for WS-01/WS-02 first and against tool bags.

---

## 4.1 Competitor, keyword & listing research (Task 4)

Artifacts: `de_competitor_keyword_research.xlsx` (sheets: README, 1_Competitors, 2_Keywords, 3_PPC_Launch, 4_ACOS_8W, 5_Watchouts) and `de_listing_copy_de.md` (ready German titles, 5 bullets, descriptions, backend search terms for all 5 SKUs, with placeholders for specs to be filled from samples).

**Top-10 competitor summary per SKU (Task 4 capture; product-level 1–3★ review text not captured — only niche-level topic shares):**

| SKU | Head keyword | n | Price avg (min–max) | Avg rating | Reviews moat |
|---|---|---|---|---|---|
| WS-01 | Werkzeugwand | 10 | €40.92 (€24.35–85.61) | 4.37 | top-5 clicked products at 4.5★; 7 brands incl. tectake, Arebos, MONZANA, CCLIFE, Panorama24, botle |
| WS-02 | Magnetleiste Werkzeug | 8 | €26.66 (€15.66–61.22) | 4.42 | DEUBA, Relaxdays, GIANTEX, Bakaji, POPPSTAR, Wera etc.; competitors bundle 5–6 bars |
| OF-01 | Laptopständer | 10 | €16.80 (€7.02–33.81) | 4.60 | **avg 4,051 reviews**; 100% sponsored + Prime; UGREEN, Lamicall, Nulaxy, Babacom, Tonmom etc. |
| OF-02 | Monitorhalterung Gasfeder | 10 | €23.24 (€18.39–31.09) | 4.54 | **avg 11,031 reviews**; 100% sponsored + Prime; BONTEC, HUANUO, NB, ErGear, MOUNTUP, suptek etc. |
| BG-01 | Balkonkasten Halterung | 10 | €31.27 (€22.87–38.71) | 4.56 | Lechuza, Relaxdays-type brands (EDA, GarPet, KADAX, Spetebo, Stimo, Tymar) |

**Keyword highlights (estimates from third-party annual data in the workbook):**

| SKU | Top German keywords (est. monthly volume) |
|---|---|
| WS-01 | werkzeugwand 21,170 · lochwand 8,920 · lochwand werkstatt 5,250 · werkzeug wandhalterung 2,920 (20 keywords) |
| WS-02 | magnetleiste 10,000 (mostly knife-strip intent — avoid exact match) · magnetleiste selbstklebend 3,830 · magnetschiene 1,170 · magnet leiste 920 |
| OF-01 | laptop ständer 73,000 · laptop stand 15,750 · laptopständer 15,000 · laptop halterung 7,580 |
| OF-02 | monitor halterung 16,000 · monitor arm 6,080 · monitorhalterung 1,750 · bildschirmhalterung 1,000 |
| BG-01 | blumenkasten 24,670 · blumenkasten balkongeländer 10,920 · balkonkasten 8,500 · blumenkasten balkon 6,000 |

**PPC launch plan (analyst estimates; break-even ACOS = CM % of net revenue):**

| SKU | Break-even ACOS | Exact bid | Daily budget | Month-1 cap | 8-week ACOS path |
|---|---|---|---|---|---|
| WS-01 | 31.2% | €0.65 | €25 | €750 | 70% → 28% |
| WS-02 | 26.3% | €0.70 | €20 | €600 | 65% → 24% |
| OF-01 | 38.5% | €0.55 | €30 | €900 | (see sheet 4_ACOS_8W) |
| OF-02 | 35.5% | €0.95 | €35 | €1,050 | (see sheet 4_ACOS_8W) |
| BG-01 | 26.7% | €0.45 | €20 | €600 | (see sheet 4_ACOS_8W) |

**Watchouts from Task 4:**
- **OF-02 price not defensible at €69.90:** supplier model MD01A (Ningbo Fenghua Yuanfan Suptek) is listed as suptek at €18.63, 4.4★, 1,578 reviews; observed single-arm band €11.25–42.55, avg €24.24. Cut price to €29.90–32.90 or switch product (e.g. dual arm / visible bundle).
- **OF-01 price above whole observed band:** €6.84–33.81, avg €16.03; only Lamicall holds €33.81 with 360° rotation as a visible differentiator. Cut to €24.90–27.90 or add a visible feature.
- **Quality-gap criterion not confirmed:** niche averages 4.26 / 4.38 / 4.59 / 4.53 / 4.44; only WS-01 is near 4.2, and even there the top 5 clicked products sit at 4.5★. Position on price, bundle content and a differentiated feature — not "better quality".
- **WS-01 demand contracting:** −18.9% over 90 days, −3.4% over 26 weeks; nearly all top terms negative (werkzeugwand −16.6%, lochwand −24.5%, werkstattwand −29.7%), though volume remains ~635K/year. Treat as a volume SKU with a November peak, buy tightly.
- **BG-01 extreme seasonality:** busiest 13 weeks = 60.6% of annual volume; April peak 17.5× weakest month; the +54.6% 90-day signal is a lead-in effect, not a trend. Production/sea freight must land in the warehouse by end of January; no reorder after May.
- **WS-02 head term contaminated & bundle weaker:** "magnetleiste" (120K/year) is mostly knife-strip intent; 30% of negative reviews concern magnet strength; competitors offer 5–6 bars for €22–31 vs our 3 bars at €29.90. Either upgrade to 5 bars or lower price to €24.90.
- **Review moat:** top-10 average reviews OF-02 11,031 and OF-01 4,051; 100% of listed products in both niches are sponsored + Prime. Plan a 6–9 month launch window; build reviews via Vine and follow-on purchases, not price alone.
- **Data gaps:** CPC data was not capturable (bids are estimates); product-level 1–3★ review text was not captured, only niche-level topic shares; no competitor ASIN review-velocity or Keepa price history.

---

## 4.2 Otto & Kaufland expansion playbook (Task 8)

Artifacts: `de_otto_kaufland_playbook.md` (18 sections) and `de_channel_comparison.xlsx` (sheets: Read me, Comparison matrix, Fee build-up, Pricing, SKU-channel fit, 90-day plan, Launch checklist, Risks).

**Decision:** Kaufland first (month 6), Otto gated (months 7–9); the Task 4 price cuts change which channel carries which SKU.

Key findings:
- **Channel economics diverge after price corrections:** at €32.90 OF-02 is contribution-negative on Amazon.de (**−€0.27/unit**: FBA €7.20 + 15% referral + 15% ads) but contributes **+€4.48** on Otto self-fulfilled at €5.60. WS-02 at €24.90 shows the same pattern more mildly: **€3.02 on Amazon vs €4.51 on Kaufland vs €5.14 on Otto**.
- **Base fees gate entry on volume:** Otto €99.90/month needs ~150 orders/month before the fee stops eating WS-02 margin; Kaufland Plus (€59.95 incl. €30 ad credit) is cheaper than Basic if running ads.
- **Bundles, not discounts, rescue corrected prices:** Schreibtisch-Set OF-01 + OF-02 at €54.90 earns **€13.21 (28.6% of net)** — turns the €4.48 single-unit contribution into a profitable basket and lifts AOV toward Otto's norm.
- **Recommended channel pricing (within every Task 4 band):** WS-01 €44.90 Amazon/Kaufland, €47.90 Otto; WS-02 €24.90 Amazon, €26.90 Kaufland/Otto (5-bar €34.90 on Otto); OF-01 €26.90 Amazon, €27.90 Kaufland/Otto; OF-02 €31.90 Amazon, €32.90 Kaufland/Otto; BG-01 €39.90 Amazon, €42.90 Kaufland/Otto.
- **Caveats:** Otto commission is assortment-specific (marked [E]; confirm in Sortimente-Übersicht during application); Kaufland rates from its published tariff page; both platforms charge commission on gross price incl. shipping, so a nominal 13% reads as ~15.5% of net — harsher than the original `de_unit_economics.xlsx`, which applied fees to net revenue. **The older unit-economics file is superseded for channel pricing.**

---

## 4.3 Brand, packaging & product spec/QC brief (Task 9)

Artifacts: `de_brand_packaging_brief.md` (8 sections) and `de_product_specs_qc.xlsx` (Specs: 72 purchasable characteristics; QC: 72 checks; Packaging: 52 print-ready German panel rows; Content storyboard: 55 rows = 7 images + 4 A+ modules per SKU).

- **Brand names:** 10 candidates with conflict-risk notes; recommended **HALTWERK** with **KANTRO** as coined fallback. Two four-class EUTMs ≈ €2,400; EUIPO examines absolute grounds only and no longer issues search reports, so conflicts arrive as oppositions — a register clearance search is not optional (no register search was run; names are candidates, not cleared marks).
- **OF-02 does not work at €29.90–32.90:** with €9.84 landed and €7.20 FBA, €32.90 returns ~6% contribution and €29.90 is break-even. Holding an 18% floor needs **≈€40.50 retail** or landed cost **≤€4.50 at €29.90**. Recommendation: source a lighter arm for the €29.90 slot, or hold OF-02 at €39.90+.
- **WS-02 set architecture is a margin decision:** 3 bars at €24.90 lands at ~17.8% CM (on the floor); 5 bars at €24.90 clears 18% only if the two extra bars cost **≤€1.86 each landed**.
- **80% claim rule (inverted):** design target = printed claim ÷ 0.8 — buy to 10/15/22.5 kg pull force so the printed 8/12/18 kg claim survives a UWG challenge; OF-01 prints 8 kg from a 10 kg measured minimum.
- **Packaging/manual spec:** German panel copy + mandatory GPSR fields (manufacturer name/address, EU responsible person, email), EAN-13, LUCID, made-in-China, material codes; WEEE/CE not applicable (do not mark); per-SKU German manual outlines with load/wall-fixing/pinch/magnet/pacemaker/wind warnings; 9 pre-print gates.
- **Price conflict to resolve before a PO:** the original `de_unit_economics.xlsx` still prices OF-01 €34.90, WS-02 €29.90 and OF-02 €69.90, while Task 4/9 reposition them to €27.90 / €24.90 / €29.90–32.90. Re-run the model and German listing copy at the final prices (see Task 6 output when available).

---

## 4.4 30-day validation protocol & starting verdicts (Task 10)

Artifacts: `de_validation_protocol.md` and `de_review_mining_template.xlsx` (sheets: README, ASIN Buy List — 50 incumbent listings with buy/mine actions (~€258 for 10 buys + 4 optional), Theme Library — 24 complaint tags linked to checklist IDs and spec requirements, Review Mining — ~200 rows with dropdowns, Theme Summary, Scoring Rubric, Decision Memo, KPI Dashboard).

**Starting verdicts at corrected prices (scored from existing data, before new sample/review evidence):**

| SKU | Score /5 | Verdict | Main reason |
|---|---|---|---|
| WS-01 | 3.40 | **Conditional** | Demand down 18.9% over 90 days; contribution margin 31% |
| WS-02 | 3.35 | **Conditional** | Margin only ~18% at €24.90; competitors sell 5–6 bars at about the same price |
| OF-01 | 2.35 | **No-go** | Rating gap scores 0 (niche avg 4.59); price is 1.66× the top-10 average; 4,051-review moat; demand falling |
| OF-02 | Kill switch | **No-go** | Margin ~2.9% at €32.90; 11,031-review moat; safety risk |
| BG-01 | 2.50 | **Conditional** | April peak is 17.5× the weakest month |

- **Validation can only change a verdict with new evidence** entered in an override block; weights are fixed on Day 1.
- **30-day plan:** steps with owner (Founder, Sourcing, QC, review coder), hours and outputs; checkpoints Day 14 and Day 21; rubric entry Day 27; memos Day 28; decision Day 29.
- **Cannot finish in 30 days:** the 1,000-hour UV test for BG-01 and the 5,000-cycle gas-spring test for OF-02 — both SKUs can only pass with an existing supplier report/datasheet.
- **Incumbent ASINs:** 10 to buy (~€258), 4 optional, 3 to mine reviews from only; OF-02's main benchmark is the suptek MD01A listing at €18.63 (same model as the supplier's).
- **Sample gates:** each SKU has gate tests tied to checklist IDs (e.g. WS01-06, OF02-01), 7-day load tests and pass/fail rules; OF-02 has a higher bar (falling-monitor safety risk), BG-01 lower so seasonality is not penalised twice.

---

## 4.5 Replacement product sourcing for the failed SKUs (Task 13)

Artifacts: `de_alternative_products.xlsx` (Suppliers: 30 live supplier records across 5 categories; Unit Economics; Ranking; Assumptions) and `de_alternative_products_brief.md`. All five ProductSearch queries returned live data.

**Result: 2 of 5 alternative categories survive:**

| Cat | Product | Landed [EST] | Ceiling | Retail | CM % | Verdict |
|---|---|---|---|---|---|---|
| D | 5-bar magnetic tool set (20/30/46 cm) — WS-02 upgrade | €3.36 | €8.00 | €27.90 | **40.3%** | **GO** (score 4.60) |
| C | Heavy-duty single gas-spring arm — re-scope to 34"/10 kg | €11.61 | €14.00 | €54.90 | **32.2%** | **GO** (score 4.47) |
| E | 4-panel modular steel pegboard/tool wall | €17.87 | €14.00 | €54.90 | 20.6% | THIN |
| A | Dual gas-spring monitor arm 17–32" | €14.96 | €15.00 | €49.90 | 19.0% | NO-GO |
| B | Laptop stand with 360° rotating base | €7.77 | €6.00 | €29.90 | 23.1% | THIN |

- **OF-02 is not a sourcing failure:** the cheapest credible dual arm is €11.26 (1-pc MOQ, unverified) → €14.96 landed, CM still only 19.0%; reaching 25% needs a €57.11 retail — 46% above BONTEC. Ningbo Fenghua Yuanfan Suptek appears to be the factory behind the MD01A undercutting at €18.63.
- **The €6 ceiling for B is unreachable at listed prices:** it implies ~€4.30 FOB; the cheapest listing is €5.92. At €29.90 it would sit 1.86× the €16.03 band average — the same gap that killed OF-01.
- **C needs a spec decision:** every arm under €9 is 32–34"/10 kg, not 24–38"/12 kg; the one true 38"/27 kg arm lands at €20.58 and drops CM to 12.7%. Re-scope to **34"/10 kg** and C becomes the cleanest win in the set.
- **Recommended next moves:** RFQ Xiamen Kings and U Polemag for magnet grade/pull force (D); quote Master Electric at 34"/10 kg with carton dimensions (C); recalculate unit economics if FBA lands above €5.00.
- All figures labelled estimates; verification pass recomputed landed cost, contribution, break-even and ranking from the saved workbook.

---

## 4.6 Alternative product RFQ pack & fully-loaded supplier validation (Task 18)

Artifacts: `de_alt_rfq_pack.md` (4 ready-to-send RFQs: Kings and U Polemag for D; Master Electric and Micron for C; quotes at 500 and 1,000 units; pass/fail reply check) and `de_alt_supplier_validation.xlsx` (Supplier Scoring of 12 suppliers on 8 weighted criteria, Checklist D 16 items / Checklist C 18 items tied to WS02/OF02 IDs, Unit Economics 8 cases + 5 sensitivities, Next Steps & Risks: 12-step plan + 13 risks, Assumptions).

**Fully-loaded margins (include QC inspection, Amazon prep/labelling, payment/FX, packaging registration, storage; referral fee charged on VAT-inclusive price as Amazon does) are lower than Task 13 showed:**

| Product / supplier | 500 units | 1,000 units | Task 13 figure | Read |
|---|---|---|---|---|
| D — Xiamen Kings (5-bar magnetic set) | 28.8% | 32.6% | 40.3% | **GO** — still ~22% if goods cost doubles; risk is whether magnets are really N42 |
| D — Xiamen U Polemag | 13.0% | 17.4% | 26.2% | Quality fallback only if it cuts price ~30% |
| C — Ningbo Master Electric (34"/10 kg arm) | 18.6% | 21.2% | 32.2% | **Conditional GO** — needs 1,000-unit tier, ~8% price cut, or ship together with D |
| C — Renqiu Micron | 16.7% | 19.4% | 30.5% | Backup only (listing says 32") |

- **Weight-limit risks:** each D 5-bar set is ~1.35 kg against Amazon's 1.4 kg small-parcel limit; C arm must ship ≤3.9 kg to stay in the standard-parcel fee band. Workbook has a stress row for crossing these limits (+€1.00 placeholder fee until checked in Seller Central).
- **RFQ asks:** D — written N42 grade + magnet certificate, pull force per side for each of the 5 bars (minimums 10/15/22.5 kg), nickel/REACH statement, housing ≥1.2 mm stainless or 1.0 mm steel, end-cap fixing, box claims capped at 80% of measured pull. C — gas-spring maker/model + datasheet, 10 kg rated at full extension, 34" confirmed, 7-day sag test, 10–90 mm clamp, VESA 75/100, pinch-point covers, German manual.
- **Suggestions:** buy one N42 bar from Hangzhou SDM as the reference bar for testing other samples; ship D and C together in one sea-freight shipment (saves ~€0.49/unit fixed costs at 500 units).
- Supplier facts come from Task 13 listings and have not been re-checked; other figures are estimates.

---

## 5. Unit economics and capital (model estimate)

From `de_unit_economics.xlsx` (live formulas, editable yellow inputs):

- **Assumptions:** USD→EUR 0.90; German VAT 19%; referral 15% flat (model); return loss 55% of returned unit's net revenue; fixed overhead €750/month; launch capital €15,000 lean.
- **WS-01 worked example (€44.90 retail):** net revenue €37.73; landed cost −€9.23; referral −€5.66; FBA −€5.50; returns −€1.04; advertising −€4.53; **contribution €11.78 (31.2% of net)**. At the actual DIY & Tools 13% referral fee this would be **~€12.53** before any FBA adjustment (WS-02: €6.62 → **~€7.12**). The model is therefore slightly conservative on referral fees for the workshop SKUs.
- **Startup capital:** €14,000 lean (2 SKUs) / €29,900 full (5 SKUs). Blocks: company/tax/compliance, EUIPO trademark €850, samples/inspection/packaging, inventory €3,850/€10,400, freight/duty/clearance, listing content, PPC launch €2,500/€4,500, contingency.
- **Ramp (base case):** M3 revenue €5,440 / profit €696; M6 revenue €17,040 / profit €3,781; M8 revenue €22,630 / cumulative break-even +€2,646; M12 revenue €33,110 / profit €8,054 / cumulative +€30,601. Year-1 revenue ≈ €206,000 and pre-tax profit ≈ €45,600 (before owner salary and corporation tax).
- **Sensitivity:** a −10% price cut reduces WS-01 contribution by 25% (€11.78→€8.86); +20% unit cost −€1.55; returns 5%→12% −€1.55; ads 12%→20% −€1.76. Price is the biggest lever — do not start a price war.
- **Cash warnings:** stock ties up €12,000–15,000 at steady state; BG-01 must be ordered in November for a February launch or skipped in year one.

These are **model estimates**, not observed results. Re-check the fee schedule for the exact browse node and re-quote suppliers before committing capital.

### 5.1 Logistics, packaging & landed-cost engineering (Task 7)

Artifacts: `de_logistics_landed_cost.xlsx` (9 sheets: README, Inputs, SKU Specs, HS Codes, Freight, Landed Cost, Packaging, FBA Fees & Storage, Forwarder Selection) and `de_packaging_specs.md`.

**Revised landed cost and contribution at 500 units, sea LCL (€/unit):**

| SKU | Core landed | Fully loaded | FBA fee | New contribution | vs prior model |
|---|---|---|---|---|---|
| WS-01 | 10.79 | 13.06 | 4.93 | 8.52 | −3.26 |
| WS-02 | 7.92 | 9.47 | 3.21 | 4.61 | −2.01 |
| OF-01 | 4.63 | 6.16 | 3.21 | 9.58 | −1.70 |
| OF-02 | 11.73 | 14.05 | 4.93 | 18.91 | −1.94 |
| BG-01 | 9.77 | 12.03 | 4.93 | 5.74 | −3.22 |

- All five remain contribution-positive at 500 units, but at **22–33% of net revenue** rather than the 26–38% previously assumed. The earlier inbound freight assumptions (€0.60–1.80) were wrong for WS-01, OF-02 and BG-01 because freight is driven by packed cube, not goods value.
- **BG-01 fails on storage, not price:** held 180 days it accrues **€6.07** storage against a €5.74 contribution; combined with €5.74 sea freight the pack must change — a design fitting **45×35×20 cm (~0.020 m³)** recovers roughly **€3/unit**.
- **Dimension-tier risk:** WS-01 (58 cm) and BG-01 (62 cm) exceed the 45 cm standard-parcel handling assumption; priced at weight tier, with a sensitivity showing **+€3.74/unit** for WS-01 if the dimension tier applies. Verify in Seller Central's fee preview before carton tooling.
- **OF-02 weighing clause:** at the shortlist's 4.5 kg upper estimate it crosses 3.9 kg gross and leaves the tier; cap net weight at **3.55 kg (3.70 kg shipped)** — enforceable in the PO and worth €1.30–3.00/unit.
- **Air freight** is only rational for WS-02 (€4.90/unit) and OF-01 (€5.43/unit) vs OF-02 (€19.71) and BG-01 (€27.16) at 500 units; use for 100–200 unit stock-out rescues, never a full order.
- **HS classifications need a customs agent before the first PO:** indicative headings in the workbook; OF-01 has a plausible 0% alternative (9403 89 00) and an aluminium-extrusion anti-dumping question; BG-01 is a 6.5% line where a wrong subheading is expensive. Request binding tariff information (vZTA) from Zoll.
- **Packaging spec** covers per-SKU FBA prep, poly bags/labels, carton marks (EAN-13, GPSR importer address, LUCID number, Made in China) and corner protection.

### 5.2 Financial stress test & revised model (Task 6)

Artifacts: `de_financial_scenarios.xlsx` (sheets: Revised Unit Economics, Scenarios, Cash Flow, Sensitivity, Tax & Funding, KPIs; 1,533 live formulas) and `de_tax_funding_notes.md`.

- **Price corrections cut blended contribution by ~36%, not 20%:** AOV falls €42.20 → €34.85 and contribution falls €11.45 → €7.28/unit, because referral, ads and refund losses scale down with price while landed cost and FBA do not. At 5,580 units, pre-Task-4 prices overstate year-1 contribution by **~€23,300**.
- **OF-02 is the decisive finding:** at €32.90, net revenue €27.65; costs €9.84 landed + €7.20 FBA + €4.15 referral + €4.15 ads + €1.52 refunds = €26.86, leaving **€0.79/unit (2.9%)**. It cannot cover its €1,118 launch allocation inside 12 months; platform fees alone are 41% of net; the verified supplier floor (€9.10) is only €0.74 below plan, so re-sourcing alone won't save it. **Dropping OF-02 and reallocating mix lifts blended CM to €8.33 (~28%), worth ~€5,900 year-1 contribution.**
- **€15,000 is enough for the 5-SKU path:** the base case absorbs only ~€4,300 at its cash trough (lowest balance €10,670), because Amazon disburses net of fees and the ramp does not need the launch budget's €10,400 first inventory. The €29,700 headline double-counted PPC (€4,500 in budget plus 12–16% ads line) and over-sized the initial buy. Capital is not the constraint — **margin is**. A 2-month ramp slip is survivable, a 4-month one is not; arrange a €10–15k facility rather than the full launch budget.

**Year-1 scenarios:**

| Scenario | Units | Gross revenue | Contribution | EBITDA | Tax @29.8% | Net |
|---|---|---|---|---|---|---|
| Downside | 3,906 | €132,023 | €22,991 | €5,391 | €1,606 | €3,784 |
| Base | 5,580 | €194,463 | €40,608 | €23,008 | €6,856 | €16,152 |
| Upside | 6,975 | €243,079 | €55,720 | €38,120 | €11,360 | €26,760 |

- **Sensitivity (single-factor shocks):** advertising +8pts is the worst (−€2.34/unit, −€13,073 year 1); price −10% (−€11,096); unit cost +20% (−€6,600); returns to 12% (−€5,239); FBA +15% (−€4,589); FX ±€3,300. The combined stress (−€6.45/unit) never breaks even inside 12 months.
- **QC flag:** Task 4's OF-01 break-even ACOS of 38.5% does not reconcile to the cost build — recomputed **21.3% at €34.90 and 31.9% at €27.90** (pre-ad figure 54.5%). Treat 38.5% as superseded; OF-01's launch plan is tighter than implied.
- **Tax:** held at **29.8%** (KSt 15% + Soli 0.825% + GewSt 14.0% at 400% Hebesatz); conservative by ~2pp because GewSt's own deductibility is ignored.
- **Rating KPI:** sub-4.2 premise stays falsified (measured 4.26–4.59); target the **4.4–4.5 competitive floor**, not "beat 4.2".

### 5.3 Supplier negotiation, PO terms & payment protection (Task 11)

Artifacts: `de_negotiation_playbook.md` (per-SKU plans, 9-stage sequence with 9 ready-to-send email templates + WhatsApp/WeChat etiquette, PO terms narrative, payment protection, cost-target table, backwards calendar) and `de_po_terms_checklist.xlsx` (README, 60-clause PO Terms Checklist across 15 blocks with criticality/status/signature gate, Negotiation Targets with live formulas + 15-row lever library, PO Summary Template with 12-point completeness check, Supplier Risk Scorecard for 10 suppliers across 8 weighted criteria).

**Negotiation targets (USD/unit, same spec):**

| SKU | Current quote | Target | Walk-away | Savings @500 | @1,000 |
|---|---|---|---|---|---|
| WS-01 | 8.60 | 7.85 | 8.10 | $375 | $750 |
| WS-02 | 7.00 | 6.30 | 6.65 | $350 | $700 |
| OF-01 | 3.05 | 2.60 | 2.95 | $225 | $450 |
| OF-02 | 8.70 | 7.60 | 8.35 | $550 | $1,100 |
| BG-01 | 3.80 | 3.40 | 3.80 | $200 | $400 |
| **Total** | | | | **$1,700** | **$3,400** |

- **Leverage is not even:** WS-01 and OF-01 have genuine substitutes (aggressive anchors justified); OF-02 and BG-01 do not (ranked alternates cost more: $9.29–9.92 and $8.36), so negotiate spec/tooling/payment terms rather than a hollow price ultimatum.
- **WS-02 is won on configuration, not discount:** the 5-bar upgrade only works at ≤€1.86/bar landed — ask for two short bars at ~$0.60 each inside the set.
- **BG-01 is the critical path:** its UV report is a precondition for the PO and takes ~6 weeks — request it at RFQ stage or accept a launch ~3 weeks behind the other SKUs.
- **PO checklist:** 20 Critical, 36 High, 4 Medium clauses (deliberately tiered); includes Incoterms, 30/70 payment, Trade Assurance, specs as contractual quality criteria, AQL/tolerance, packaging/carton marks, GPSR label/importer address, lot marking, certifications, lead time/delay penalties, warranty/defect replacement, supplier indemnity, dispute resolution.
- **Caveats:** figures labelled [SIG] workspace-derived or [EST] analyst target; WS-02's current quote is the weakest number (modelled from the 12" price plus short bars — replace with actual set quote); Alibaba policy mechanics to verify on the order page.

### 5.4 Inventory planning, reorder calendar & cash-basis conflict (Task 14)

Artifacts: `de_inventory_reorder_plan.xlsx` (sheets: Summary, Forecast, Reorder Plan, Cash Timing, Storage, Triggers, Assumptions) and `de_inventory_calendar.md`.

- **Forecast:** 4,160 units/year — WS-01 1,360, WS-02 1,120, OF-01 1,230, BG-01 450. WS-01 peaks in November at **2.05×** its average month; BG-01's curve is solved from the constraints (April 17.5× weakest month, Mar–May 60.6% of year; January landing lifts realised share to 62.2%).
- **Reorder policy:** cover 75/60/45/45 days by SKU; safety stock = z × CV × lead-time demand ÷ √3; order-up-to rounded to MOQ then carton. Reorder points: WS-01 315–777, WS-02 263–538, OF-01 312–524, BG-01 40–385 (collapsing to safety stock after season).
- **Order calendar:** 20 POs, 5,266 units, **€53,051**, clustered Nov/Jan/Mar/May/Jul/Sep; BG-01 two buys only (Nov→Jan 220, Feb→May 286); no PO after month 10.
- **⚠ Major conflict with Task 6 on capital (unresolved — reconcile before committing):** this cash-basis inventory model says **fixed commitments alone (setup €8,600 + overhead €9,000 = €17,600) exceed the €15,000 launch capital before a single unit is bought**, and €15,000 buys only the MOQ floor of 600 units (€6,581) plus one reorder. Its two bracketing plans:

| Plan | Units sold | Unmet demand | Contribution | Lowest cash | Extra capital for €4,300 floor |
|---|---|---|---|---|---|
| A — commercial (unconstrained) | 4,160 | 0 | €21,380 | −€31,035 (Aug) | €35,335 |
| B — €15k executable | 720 | 3,440 (83%) | €3,134 | −€2,202 (Dec) | €6,502 |

  The €4,300 trough from Task 6 is reproducible only at roughly **€50,000** of capital. The gap is basis, not arithmetic: Task 6 is accrual (VAT-inclusive revenue, goods costed when sold); Task 14 pays goods two months before they sell and books revenue ex-VAT (Assumptions sheet Note 1 reconciles line by line). **This is the single biggest unresolved planning question — the real funding requirement is likely €35k–50k, not €15k, unless initial orders are cut to MOQ-level and growth is slowed.** Task 6's €15k conclusion should not be relied on without reconciling this.
- **Stress:** a 2-month ramp slip → 3,865 sold, 295 unmet, trough −€20,537; 4-month slip → 2,934 sold, 1,226 unmet; BG-01's entire season becomes unreachable if timing slips.
- **Decisions flagged:** trim BG-01's second order from 286 to ~230 (removes 56 units that would sit Jan–Dec); year-end stock is deliberately heavy at 1,106 units / €11,692 to bridge Jan–Mar when no PO can be placed after month 10.

### 5.5 Investment-committee decision memo & decision matrix (Task 17)

Artifacts: `de_investment_memo.md` and `de_decision_matrix.xlsx` (sheets: Cover with five binary GO conditions; Options comparison — four funding structures, six weighted criteria, A scores 4.00 vs C 3.35 / D 2.90 / B 2.15; Capital scenarios — both models side by side, trough reconciliation, EBITDA arithmetic, setup budget, four [C] rows, M6 gates; Portfolio scorecard — 10 SKUs on both landed-cost bases; Risk register — top 10 + three carried risks with owner/trigger/residual; Milestones — 90-day, 12-month, kill criteria, liquidation floors).

- **Recommendation: CONDITIONAL GO — two SKUs, MOQ only:** fund D (5-bar magnetic tool set) and C (gas-spring arm 34"/10 kg) on **€15,000 equity + €10–15k committed-undrawn facility**, overhead capped at **€450/month**. Kill OF-02; do not launch OF-01, 3-bar WS-02, A, B or E. WS-01 enters at M4–5 on a landed-cost gate; BG-01 is a November order.
- **Capital conflict resolved in favour of Task 14 for treasury:** suppliers are paid two months before sale; Task 6 double-counts the same €15,000 (charging setup through EBITDA while counting it as available capital); Task 14's €17,600 fixed commitments exceed the entire equity cheque before a unit is bought. Task 6 survives only as a profitability statement.
- **Fourth conflict [C]:** the published €21,380 contribution runs the advertising curve at 70% of plan; at full rates the same 4,160 units contribute **€13,431** — below the fixed-cost base. A €7,900 swing, the difference between +€3,800 and −€4,200 EBITDA; re-run before the capital decision.
- **Setup under-provisioned:** models carry €8,600 but the mid case is €9,970; **recommended €11,000**.
- **Honest framing:** a two-SKU MOQ launch loses **€6,275–9,875 in year 1**; approve as validation spend against a €25–30k downside on the full plan, not as a P&L.
- Figures labelled [E] estimate, [M] measured, [C] unresolved conflict; workbook holds static values and reads correctly anywhere.

### 5.6 Growth, exit, creative & 90-day launch execution (Tasks 19–21)

**Task 19 — Year 2–3 growth & exit plan** (`de_growth_exit_plan.md`, 2,514 words):
- **Y2 (M13–24):** €200k net revenue, 25.9% contribution, €22k EBITDA. D and C extend into variant families (8-bar, 12-bar, dual arm) under an admission rule of ≥25% CM, 200 MOQ, ≤€1.5k testing, no new regulatory regime. Kaufland to 100 orders/month; Otto kept only if it clears 150 orders/month; AT/NL added.
- **Y3 (M25–36):** €480k net revenue, 27.9% contribution, €62k EBITDA, SDE €100k. Pan-EU sequenced AT/NL M22 → FR M26 → IT/ES M30, with VAT registration, filings, EPR (Citeo/Triman, CONAI, Ecoembes, Afvalfonds), localised GPSR and €6–10k setup; compliance budgeted M20 for M22 launch.
- **Exit:** 2.5–4.0× SDE gives EV €250–400k, plus stock at cost and net of facility debt → **€280–430k proceeds (~15–25× on the €15k)**. Buyer set is owner-operators/small strategics; pre-sale GM hire is value-destructive (costs €27k EBITDA, multiple stays SDE-based); KANTRO is an M24 decision.

**Task 20 — German A+ content & creative copy for D and C** (`de_creative_copy_d_c.md`, ~2,650 words): per product 7 image briefs (Hauptbild → GPSR-Etikett incl. 2000px specs, prop-logo taping, no-tool main image), 5 A+ modules (brand story, 3 Merkmale, comparison + FAQ), 3 video scripts 15–25s with shot/O-Ton/EN translation, 5 Sponsored-Brands headlines all ≤49 characters, compliance blocks. **80% rule applied both directions:** D measured 10/15/22.5 kg → printed 8/12/18 kg; C claims 10 kg so sample must hold 12.5 kg for 24h (gating condition). Flags C re-scope (32"/2–9 kg, €29.90–32.90 → 34"/10 kg, €54.90) as blocking for image 4/A+ M5 and requires withdrawing old 32" packaging; D moved €24.90 → €27.90. Comparison modules compare only own variants; FAQ leads with "why 18 kg when 22.5 was measured?". Open items: "pro Leiste" vs "je Seite" unit on current carton; N42 material certificate before magnet grade appears in an image.

**Task 21 — 90-day launch execution plan for D and C** (`de_90_day_launch_plan.md`, 1,495 words): W1–W13 table with owner/tasks/dependency/gate/spend. Hard stops: **Gate 1 (W7–8): signed PI at D ≤€3.80 / C ≤€12.50; Gate 2 (W13): 25+ reviews at ≥4.3★.** Critical path Handelsregister → Gewerbe → Steuernummer/USt-IdNr. → marketplace verification, with 4 RFQs and Amazon account opened W2–3. Deferring BG-01 removes the 45–55 day UV test; D+C run ~7-week test path, Tier B only (€2,580–4,960), N42 reference bar from Hangzhou SDM and named spring maker/datasheet/5,000-cycle sag as evidence gates. C's 1,000-unit price is W7 negotiation anchor (18.6% CM at 500 vs 21.2% at 1,000); if it fails, launch single-SKU on D. Cash: setup €11,000 itemised, inventory+landing ~€8,100, peak need **€18,500–19,500**, facility draws €4,000–5,000 and clears on M+1 disbursement.

### 5.7 German FAQ, Produktdetails answers & objection handling (Task 22)

Artifact: `de_faq_objections_d_c.md` (~11.7k chars, ~1,600 words). Per product (D and C): 10 German FAQs covering load, fit, installation, compatibility, care, safety, warranty and returns; 8 one-line Produktdetails answers; 5 objection responses written for public review/Q&A reply (formal Sie, solution in first two sentences, no blame, no public discussion of safety incidents); compliance guardrails.

- **D load wording standardised to "pro Leiste" (8/12/18 kg):** the current carton says "je Seite" — same numbers, different unit; mismatch is the cheapest UWG target in the set (flagged blocking).
- **22.5 kg objection** answered with the 80% rule in plain language, not "we measured higher, trust us".
- **C 49-inch objection:** clear no, argued from weight and VESA rather than diagonal; weigh the customer's own monitor before answering in a live thread.
- **Warranty wording deliberately weak:** "24 Monate gesetzliche Gewährleistung", no advertised Garantie (a voluntary guarantee triggers §479 BGB disclosure duties not yet drafted) — marked [PRÜFEN].
- **Returns** mention Wertersatz for drilled holes; the SOP rule that "montiert = kein Umtausch" is a competition violation, so the copy cannot say it.
- **Six blocking items:** 45 vs 46 cm (drawing says 457 mm vs task 46 cm), set weight 1.35 kg vs 0.8 kg in spec workbook, pro Leiste vs je Seite, N42 certificate, load/sag test protocols, and C re-scope residue (old 32"/9 kg cartons and manuals must come out of circulation before these answers go live).

### 5.8 Amazon.de PPC campaign structure & keyword plan for D and C (Task 23)

Artifact: `de_ppc_plan_d_c.md` (~1,530 words; 25 exact / 15 phrase / 10 broad / 30 negatives per SKU).

- **Campaign structure (4 types per SKU, 6 ad groups):** Auto discovery (tapers from 100% of week-1 non-brand spend to ~10% by week 6), Exact, Phrase, Product/ASIN targeting split into attack (named competitor ASINs) and defence (own ASINs, low bid), with mutual negatives to prevent cannibalisation.
- **Starting bids (€):** D 0.62 exact / 0.48 phrase / 0.34 broad / 0.42 auto; C 0.68 / 0.52 / 0.38 / 0.45.
- **ACOS glide path:** D 65% → 28–30%, crossing break-even in **week 6**; C 90% → 34%, explicitly **not reaching break-even by week 8** (anchored to day-90 gate "ACOS trending under 60%").
- **Rules:** raise/pause/negate/promote/demote thresholds, twice-weekly search-term-report cadence, hard stops tied to memo's 70% delist trigger, dayparting windows.
- **Task 4 keyword transfer:** WS-02 — 5 transfer / 6 demote / 4 exclude; OF-02 — 5 transfer / 5 demote / 5 exclude (each with reason).
- **D adhesive terms are negatives, not targets:** "magnetleiste selbstklebend", "selbstklebende magnetleiste", "metallleiste selbstklebend", "magnetstreifen wand" (~50K annual searches) excluded — the product is screwed, not adhesive.
- **C cannot be made profitable on paper at €54.90:** break-even CPC ~€0.55 vs niche clearing at €0.85–1.20; bids deliberately under-bid the market. **CM basis conflict surfaced:** 28.8/32.6% (D) and 18.6/21.2% (C) from Task 18 govern the plan; the memo's 40.3%/32.2% is labelled [C] — a ~11–13 point ACOS headroom gap to resolve before the first bid. All bids/budgets/caps/CVR assumptions are [EST]; day-14 recalibration is the first real milestone.

### 5.9 Supplier due diligence & onboarding for D and C (Task 24)

Artifact: `de_supplier_due_diligence_d_c.md` (1,199 words, six sections).

- **Supplier read:** Xiamen Kings 2.75 (D primary; €0.28/bar — verify magnet grade/quality), Xiamen U Polemag 3.55 (D fallback), Ningbo Master Electric 3.70 (C primary; listed as supplier rather than factory — verify), Renqiu Micron 3.50 (C backup; 32" listing, MOQ 1).
- **Document matrix with verification tests:** business licence = Alibaba account = bank beneficiary; ISO 9001 confirmed on cert body register; insurance limit + EU territorial scope; REACH report dated <24 months. D-critical: N42 certificate, pull-force report. C-critical: gas-spring datasheet, cycle/sag reports.
- **8 verification steps (desk → live → physical):** Alibaba profile, scripted recorded video call, dated factory footage/presence token, third-party audit, reference customers, sample order, Trade Assurance.
- **Red flags:** automatic stops — bank beneficiary mismatch, Trade Assurance refusal, unnamed gas spring; investigate-first — €0.28/bar anomaly, supplier-not-factory listing, 32" listing/MOQ 1.
- **Budget [EST]:** D samples €385 → ≈€430 all-in; C samples €276 → ≈€310; samples ≈€740; programme ≈€1,750 (range €1,600–2,200) including optional lab screen, one audit, two PSI at ~€300/PO.
- **Onboarding W1–W8** with exit gate per week ending at PO release + PSI booking; 8-weight scorecard plus four hard gates that override the score. Insurance treated as likely gap with contractual-indemnity fallback.

### 5.10 Packaging inserts, quick-start cards & review-request copy (Task 25)

Artifact: `de_packaging_inserts_d_c.md` (1,090 prose words; German copy + English printer notes).

- **Karte D (A6 double-sided):** front thank-you + brand line, scope of delivery (2×20 / 2×30 / 1×46 cm, 4.0×30 mm screws + plugs); back four mounting steps, load table 8/12/18 kg per bar vs 10/15/22.5 kg measured, magnet warning (15 cm from pacemakers/defibrillators, cards/data media, children), care, Gewährleistung, contact, QR placeholder.
- **Karte C (A6 double-sided):** four steps from clamp/grommet (10–90 mm / 10–50 mm) through arm fitting, VESA 75/100 with two-person lift, tension adjustment; gas-spring and pinch warnings, 34" and 10 kg simultaneously, glass/<10 mm exclusion, care, contact, QR.
- **Review-request wording:** allowed German text without incentive or gating, with opt-out link, plus nine no-gos. **Critical channel rule:** review requests inside Amazon-shipped inserts are not allowed — only Amazon's "Request a Review" / permitted buyer messaging; the insert text applies to own shop, OTTO and Kaufland.
- **Disposal/recycling table:** PAP 20/22, LDPE 4, EPP → PP 5; GPSR label reminder (manufacturer = EU authorised rep for own brand, one block, 10-year retention).
- **Print specs:** A6 + 3 mm bleed, 350 gsm matt, 4/4, no lamination over QR, minimum font sizes for warnings, QR proof check, loose cards not shrink-wrapped.
- **Three [PRÜFEN] print blockers:** "pro Leiste" vs carton artwork still saying "je Seite"; Gewährleistung/Garantie line without documented extension; drilling diagram must come from approved drawing.

**Task 26 — HALTWERK brand story** (`de_brand_story_haltwerk.md`, 1,780 bytes): 147-word German brand story, 5 brand values (Funktion vor Effekt; nachvollziehbare Maße; Werkstattnähe; reparieren statt ersetzen; klare Sprache) and 3 taglines — no superlatives, no competitor names, no invented certificates.

---

## 6. German compliance & tax playbook (2026)

Full checklist: `accio-deliverables/germany_compliance_checklist.md`; structured rows: `compliance_tasks` table.

**Key principle:** importing from China and selling under your own name makes you the **importer and responsible economic operator** in the EU — GPSR documentation, label address, liability and market-surveillance contact are yours.

| Area | What is required | Cost (est.) | Timing |
|---|---|---|---|
| Entity | Gewerbeanmeldung (€20–60) or UG/GmbH (€500–900). UG recommended to limit product liability | €20–900 one-off | Before trading |
| Tax / VAT | Tax registration free; USt-IdNr.; Steuerberater €150–350/month; 19% VAT; import VAT 19% recoverable; confirm Amazon deemed-supplier VAT treatment in writing | Free + monthly advisor | Month 0 |
| Packaging EPR | **LUCID registration (free)** and enter LUCID in Amazon Seller Central (blocks listings otherwise); dual-system licence €250–600 yr 1 (e.g. €209 for 20 kg paper via rep-germany/Noventiz) | €250–600/yr | Before first shipment |
| Packaging 2026 change | Since **12 Aug 2026** (VerpackDG/PPWR) a seller without a German branch must appoint a **German authorised representative for packaging** before first sale and name it in LUCID (€170–490/yr). A German UG/GmbH avoids this. | €170–490/yr if non-German entity | Month 0 |
| GPSR | EU responsible person named on product/packaging (self if German entity, else €190–500/yr); technical file, risk assessment, traceability, recall process, German instructions; retain 10 years | €0–500/yr + €300–800 setup | Before first sale |
| CE | **Not required** for any of the 5 SKUs (non-electrical). Do NOT apply CE mark; document why in technical file. Optional GS/TÜV €1,500–4,000/SKU | €0 | Month 1 |
| WEEE / Batteries | **Not applicable** (no electrical/electronic equipment or batteries). Re-activates if bundling LED worklight, USB hub or battery product | €0 | Recheck per SKU |
| Product liability | Produkthaftpflicht €3–5m cover; effectively required by Otto; recall extension +€100–250/yr | €300–600/yr | Month 0–1 |
| Customs | EORI; duty ~2.7% metal hardware / ~6.5% plastics on customs value; import VAT 19% recoverable; consider import VAT deferral. **From 1 Jul 2026: temporary €3 customs duty per item/tariff heading on low-value parcels ≤€150 from outside EU** (until 1 Jul 2028) | Duty 2.7–6.5% | Before import |
| Trademark | EUIPO 1 class €850; unlocks Brand Registry, A+ content, Vine, 10% branded-sales rebate | €850 | Month 1 |
| IP | Freedom-to-operate search for pegboard geometry (~€400) | ~€400 | Before WS-01 order |
| **Total to be legal at launch** | | **€1,650–2,550 one-off + €700–1,450/yr** (+ bookkeeping) | |

### 6.1 Legal setup playbook & GPSR template (Task 5)

Deliverables: `de_legal_setup_playbook.md`, `de_gpsr_technical_file_template.md`, `de_setup_timeline.xlsx` (43 tasks across Timeline / Gantt / Cost summary / Assumptions; week 1 anchored 11 Jan 2027, shift if starting later).

Key points:

- **Entity recommendation: UG (haftungsbeschränkt) with a German registered address and stock in Germany.** UG costs €500–900 to form (€1 minimum capital; must retain 25% of annual surplus until capital reaches €25,000); GmbH costs €800–1,500 plus €12,500 paid-in. Sole trader is cheap (€20–60) but gives unlimited personal liability on wall-mounted hardware. Upgrade to GmbH once annual profit exceeds ~€60k.
- **Operating from abroad is not viable for this plan:** since 12 Aug 2026 (PPWR / VerpackDG) a producer without a German establishment must appoint a packaging authorised representative and enter it in LUCID; plus a GPSR EU responsible person (€200–500/yr) and a §22f fiscal representative — roughly **€2,000–4,000/yr** of extra overhead and slower Otto/Kaufland onboarding. A German UG is its own GPSR responsible person and needs no packaging authorised representative.
- **Private label makes you the manufacturer under GPSR**, not merely the importer: risk assessment, technical file and 10-year retention are yours even though you did not design the product.
- **Registration sequence (order matters):** name/trademark clearance → notarised UG formation (non-resident founder needs notarised + apostilled power of attorney, +1–2 weeks, €150–400) → bank account/capital → Gewerbeanmeldung (€20–60) → automatic IHK/BGHW forwarding (€50–200/yr) → tax registration Fragebogen (Steuernummer, 2–6 weeks) → USt-IdNr. (BZSt, 1–4 weeks, parallel) → EORI (free, 1–5 days) → customs agent mandate → LUCID (free, 1–5 days) → dual-system licence (€250–600 yr 1) → product liability insurance (€300–600/yr for €3–5m cover; recall extension +€100–250/yr) → marketplace onboarding (Amazon Professional €39/mo).
- **VAT:** 19% standard; import VAT 19% on customs value (goods + freight + insurance), recoverable but paid up front — a real cash-flow item at €15–30k order value; since 1 Jan 2025 monthly returns apply if prior-year VAT exceeds **€9,000** (not €7,500; quarterly if ≤€9,000, exemption possible if ≤€2,000). Founding-year rule: §18(2) UStG monthly filing is suspended for 2021–2026, so a 2026-founded company files monthly only if expected current-year tax exceeds €9,000; from 2027 the monthly rule applies in the founding year and the following year. Confirm the marketplace deemed-supplier VAT split in writing with the Steuerberater (once German-established and shipping from German stock, those sales are yours, not Amazon's); OSS/IOSS not needed for domestic-only launch.
- **Fact-check memo:** `research/fact-check-memo.md` (independent subagent verification, 16 Dec 2026) confirms the corporate tax burden (~29.8–30.1% combined: 15% KSt + 5.5% Soli + ~14% GewSt at 400% Hebesatz), PPWR/VerpackDG 12 Aug 2026, Amazon referral fees and the €3 customs duty. It flags two wording corrections now applied here: the VAT threshold is €9,000 (not €7,500) and the €3 customs duty is per item type/tariff classification, not per parcel. Packaging authorised-representative cost estimates vary by provider (€170–490/yr in our research vs €300–800/yr in the playbook).
- **GPSR template:** file-control sheet + 13 per-SKU sections (product ID, manufacturer, EU RP, description, materials, risk assessment with scoring, tests/standards, traceability/lot, German instructions, incident/recall, CE assessment, 10-year retention), a worked WS-01 example, hazard lists (OF-02 gas-spring drop/clamp slip; WS-01 anchor pull-out; BG-01 wet soil + wind load; WS-02 magnet/pacemaker warning) and a six-question inspector checklist.
- **Two items to verify before committing money:** HS headings are indicative only (request free binding tariff information from German customs/Zoll); the deemed-supplier VAT split needs a written answer from the Steuerberater.

### 6.2 Product testing, certification & lab plan (Task 12)

Artifacts: `de_testing_certification_plan.md` and `de_test_matrix.xlsx` (Test Matrix, Lab Budget, Certificate Verification, Priority Plan; budget totals computed from matrix rows).

- **RoHS is not in scope:** RoHS 2011/65/EU applies to electrical/electronic equipment, and none of the five SKUs is EEE. What buyers mean by "RoHS" is heavy-metal screening of coating/plating — a **REACH Annex XVII** question. The plan labels the output "RoHS-style" so procurement forms match and cites REACH as the actual basis.
- **Regulatory status:** no CE, no WEEE/ElektroG, no BattG for all five; GPSR applies; PPWR applies and **has been live since 12 Aug 2026** (100 mg/kg heavy-metal limit and packaging minimisation are current obligations).
- **Budget tiers (est.):** A compliance minimum €2,850–5,000 (REACH SVHC, heavy metals, PPWR, one PSI); **B lean launch €10,010–19,860 — recommended** (every test that protects a person); C full buyer-ready €12,470–25,130; C+ with GS marks on OF-01/OF-02 €19,970–38,630.
- **Testing cost vs landed cost:** at 300–800 units, Tier B testing runs 0.5–1.5× the landed cost of a unit (OF-02 worst at €12.46/unit); at 2,000 units the same spend is €1–2/unit. Bundle chemical work, test once, and do not launch five SKUs at 300 units each.
- **Priority order: BG-01 → OF-02 → WS-01 → OF-01 → WS-02.** BG-01 first purely on lead time (1,000 h xenon-arc = 45–55 days; book in week 0 or delay launch); OF-02 second because if the supplier cannot name the gas-spring maker and provide a datasheet, drop the SKU.
- **Judgement caveats:** CNAS/ILAC-MRA China-lab reports are accepted by most German buyers but a contract can override; the PED threshold argument for the gas spring should be confirmed against the spring maker's own declaration before it goes in the technical file. Costs/lead times ±30–40% planning ranges.

### 6.3 Customer service, returns, recalls & account health SOP (Task 15)

Artifacts: `de_cs_returns_recall_sop.md` and `de_account_health_checklist.xlsx` (sheets: README, 1_Metrics, 2_Monthly_Tracker, 3_Warnings_IP_Safety, 4_Listing_Suppression, 5_Appeal_Docs, 6_Audit_Schedule).

- **Service levels:** reply to customers in under 24h, 7 days a week (internal target under 12h); 7 message types (order delay → safety incident); per-SKU red flags (e.g. planter falling from a balcony, pacemaker question about magnet bars).
- **German/English templates:** order delay, damaged item, missing parts, return request, warranty claim, safety incident (with a "never write" list to avoid admitting liability); review-response templates for each situation; 4-level escalation matrix.
- **Returns:** step-by-step workflow; 4 return grades (resell, discount, refurbish, quarantine); cost rules (when to refund without return, posting parts instead of full sets); return-reason codes; per-SKU return-rate targets [EST].
- **Statutory rights:** 14-day withdrawal for consumers, refund within 14 days, deductions for used items, 24-month Gewährleistung with the 12-month burden-of-proof rule, order of remedies, voluntary guarantees vs statutory rights; warranty decision tree.
- **Safety incidents/recalls (GPSR):** 4 severity levels, 10-step incident workflow, German/English recall notice, insurer email, EU Safety Business Gateway authority notification checklist; recall cost estimate **~€7k–21k per lot [EST]**.
- **Account health:** 20 metrics across Amazon/Otto/Kaufland — Amazon ODR <1%, late shipment <4%, cancellation <2.5%, valid tracking >95%, Account Health Rating ≥200; monthly tracker with red/amber/green; IP/safety/LUCID warnings; 16 listing suppression triggers (GPSR fields, LUCID, images, claims, magnet hazmat); per-SKU readiness grid; appeal Plan of Action structure; daily→annual audit schedule including quarterly mock recall drill and annual LUCID volume report.
- **Verify before relying on it:** Otto/Kaufland thresholds tagged [POL — verify] in their seller portals; German customer/authority templates should be lawyer-reviewed once; lot numbers must be on every label before launch or a recall covers every unit ever sold; recall costs are often excluded from standard product liability policies — confirm recall cover in writing.

### 6.4 German legal document templates (Task 16)

Artifact: `de_legal_templates_de.md` (1,138 lines; German templates first, English notes from §9). **Drafts requiring German lawyer review.**

- **Contents:** overview table of 7 documents (mandatory yes/no + exact link placement); **Widerrufsbelehrung** (official model text Anlage 1 EGBGB, all four period variants, §312g exceptions, return-cost/Wertersatz, model form Anlage 2, §356a cancellation button); **AGB** (10 sections: scope, contract, prices/payment, shipping, retention of title, warranty, liability, dispute resolution, governing law); **Impressum** (§5 DDG + §18(2) MStV, 10-row trap table); **Datenschutzerklärung** (10 blocks: controller, data categories, Art. 6 basis mapping, recipients, retention clocks, rights); **Gewährleistung vs. Garantie** (§479-compliant guarantee text + card); **marketplace seller info + GPSR block** for all three platforms, GPSR checklist, LUCID/PPWR/REACH; 20 placeholders + 12-step pre-launch link matrix.
- **Deviations to know:** **no live EU ODR link** — the ODR platform shut down 20 July 2025 and Regulation 524/2013 was repealed, so the old link duty is gone and a leftover `ec.europa.eu/consumers/odr` link is itself an Abmahnung target; the template carries the §36 VSBG statement instead. **No Selbstbelieferungsvorbehalt** in §5 (invalid against consumers, §308 Nr. 3 BGB). **GPSR article numbers marked indicative** (duties stated correctly; numbering flagged).
- **Assumption:** HALTWERK imports under its own brand, so under GPSR it counts as **manufacturer (Art. 13)**, not distributor — full obligation set applies.

---

## 7. Risks and kill criteria

1. **Compliance gate (high impact):** listing deactivation without LUCID/GPSR compliance. Complete checklist before first listing.
2. **Review/quality gap assumption (high):** live data shows high incumbent ratings; if samples do not clearly beat the chosen ASIN's 1–3★ complaints, do not order.
3. **Price war from Chinese sellers going direct (high likelihood):** defend with brand, A+ content, German support, bundles — not discounts.
4. **FBA fee/storage creep:** re-run model at +15% fees quarterly; bulky BG-01 most exposed.
5. **Seasonal cash trap:** BG-01 order Nov / launch Feb or skip year one.
6. **Design/patent infringement:** pegboard geometry FTO search.
7. **Supplier failure / quality drift:** two qualified suppliers per SKU, inspect every batch.
8. **FX:** model at 1 USD = €0.90; 10% move shifts landed cost ~10%.
9. **Product liability:** €3–5m cover; a single claim would exceed the launch budget.

**Kill criteria (decide before launch):** after 90 days and 25+ reviews, delist if rating <4.3, ACOS >70% with no downward trend, or return rate >15%.

---

## 8. Recommended 90-day action plan

**Days 1–30 (validate & set up):**
1. Decide entity: German UG/GmbH (avoids packaging authorised rep; limits liability) vs sole trader.
2. Start LUCID registration, tax registration, GPSR technical file template, product liability insurance quotes.
3. Order samples: WS-01 from Vcantiger + Xuanrong + one more; WS-02 from Dicong + Finomag/Wewin; OF-01 from BHD/X-World.
4. Buy the top-selling incumbent pegboard, magnetic bars and laptop stand on Amazon.de; read every 1–3★ review; write spec sheets fixing the top 3 defects.
5. Commission FTO search on pegboard geometry; file EUIPO trademark (~€850).

**Days 31–60 (first order & listing):**
6. Negotiate 30/70 terms with Trade Assurance; place 300×WS-01 + 400×WS-02; book pre-shipment inspection.
7. Build German listings: title/keywords, 7 images + 1 video, A+ modules, German instructions, GPSR label artwork with EU address.
8. Set up Seller Central (Professional €39/mo), Brand Registry, Vine enrolment, PPC campaign structure.

**Days 61–90 (launch & read data):**
9. Launch WS-01/WS-02 at €44.90/€29.90 (priced above incumbents), PPC exact-match, monitor reviews daily.
10. Add OF-01 in month 4; open Kaufland month 6; Otto month 7–9 once 4.4★+ and insurance are in place; order BG-01 in November for February.

---

## 9. Files and structured data

```
germany-product-research/
├── README.md
├── accio-deliverables/
│   ├── germany-niche-screen-10-products.md   (phase 1 screen)
│   ├── germany_market_entry_plan.md          (phase 2 plan)
│   ├── germany_compliance_checklist.md
│   ├── de_product_shortlist.xlsx             (20 suppliers + hero SKUs)
│   ├── de_unit_economics.xlsx                (live model: Inputs, Unit Economics, Launch Budget, Ramp & Breakeven)
│   └── de_product_shortlist.csv
├── data/
│   ├── germany_research.db                   (SQLite: artifacts, screenshots, suppliers, skus, amazon_verification, sources, compliance_tasks, findings)
│   ├── build_research_db.py                  (rebuilds the DB from source files)
│   ├── amazon-de-verification-summary.csv
│   └── *.csv extracts (suppliers, skus, compliance_tasks, findings, sources, artifacts, screenshots)
├── screenshots/                              (Accio final answer/artifacts + Amazon.de evidence PNGs)
├── sources/
│   └── fba-rate-card-2026-EN.pdf             (official Amazon Europe FBA rate card, effective 2 Nov 2026)
└── research/
    └── germany-seller-research-report.md     (this report)
```

### Useful SQL queries

```sql
-- Cheapest verified suppliers per SKU
SELECT sku, supplier, price_low_usd, price_high_usd, moq, supplier_rating, product_url
FROM suppliers WHERE verified='Yes' ORDER BY sku, price_low_usd;

-- Live rating verification vs the 4.2 premise
SELECT niche, median_rating, results_below_4_2, top_results_checked FROM amazon_verification ORDER BY median_rating;

-- Evidence links for each screenshot / source
SELECT filename, url, description FROM screenshots;
SELECT title, url, used_for FROM sources;
```

---

## 10. Source list (all accessed 16 Dec 2026)

- Accio Work app — https://www.accio.com/work/app (tasks run with Claude Opus 5.5)
- Amazon.de pricing & referral fees — https://sell.amazon.de/en/preisgestaltung
- Amazon Europe FBA Rate Card (effective 2 Nov 2026) — https://m.media-amazon.com/images/G/02/sell/images/261014-FBA-Rate-Card-EN.pdf (saved locally)
- Amazon Seller Central EPR packaging Germany — https://sellercentral-europe.amazon.com/help/hub/reference/external/G6SQMSCSKWJQEPJQ
- AVASK 2026 Amazon Europe checklist — https://avask.com/blog/selling-on-amazon-europe/
- Vaytax LUCID/VerpackG foreign sellers 2026 — https://vaytax.com/blog/lucid-verpackg-foreign-sellers
- rep-germany.de packaging authorised representative pricing — https://rep-germany.de/en/
- EU Shield GPSR responsible person cost — https://eushield.eu/gpsr-responsible-person-cost/
- European Commission €3 customs duty low-value parcels — https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en
- HDE Online-Monitor 2026 via byrd — https://blog.getbyrd.com/online-marktplatze-deutschland
- EHI online retail press release — https://www.ehi.org/presse/onlinehandel-in-deutschland-legt-wieder-zu/
- Kaufland marketplace press (Sept 2026) — https://unternehmen.kaufland.de/presse/newsroom/2026/september/kaufland-marktplatz-waechst-weiter-start-in-den-niederlanden
- Otto Group FY2025/26 results — https://www.ottogroup.com/en/medien/newsroom/meldungen/successful-financial-year-2025-26-the-otto-group-posts-significant-progress-across-all-profit-levels.php
- Amazon.de search result pages for 14 verification queries — see `sources` table
- Alibaba.com live supplier listings via Accio ProductSearch — URLs in `suppliers` table
