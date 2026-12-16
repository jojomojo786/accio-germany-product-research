# 30-Day Product Validation Protocol: WS-01 · WS-02 · OF-01 · OF-02 · BG-01

**Purpose:** reach an evidence-based go/no-go for each SKU in 30 days, before any production PO.
**Toolkit:** `de_review_mining_template.xlsx` (sheets: ASIN Buy List, Theme Library, Review Mining, Theme Summary, Scoring Rubric, Decision Memo, KPI Dashboard). Sample criteria: `de_sample_inspection_checklists.md`.
**Labels used here:** **[DATA]** = captured in Task 4 (third-party Flapen DE dataset, Jul 2026 snapshots; estimates, not Amazon-official). **[CALC]** = computed from workspace files. **[EST]** = analyst estimate or judgement that needs validating.

---

## 0. Starting position (Task 4 and 5 findings)

| SKU | Corrected price | Niche rating [DATA] | Review moat | Demand / season | Desk score [CALC] | Desk verdict |
|---|---|---|---|---|---|---|
| WS-01 pegboard | €44.90 (unchanged) | 4.26 | ~1,550 avg [CALC] | **−18.9 % over 90 days** [DATA]; Nov peak | 3.40 | CONDITIONAL |
| WS-02 magnet bars | €29.90 → **€24.90** | 4.38 | ~590 avg [CALC] | flat [EST] | 3.35 | CONDITIONAL |
| OF-01 laptop stand | €34.90 → **€27.90** | 4.59 | **4,051** [DATA] | head term −27 % YoY [DATA] | 2.35 | NO-GO |
| OF-02 monitor arm | €69.90 → **€32.90** | 4.53 | **11,031** [DATA] | flat [EST] | kill switch | **NO-GO** (CM ≈ 2.9 % at €32.90) |
| BG-01 planter set | €39.90 (unchanged) | 4.44 | ~1,630 avg [CALC] | **April peak is 17.5× the weakest month** [DATA] | 2.50 | CONDITIONAL |

**Main hypothesis to test:** none of these niches has a quality gap, since every niche averages ≥ 4.26 stars. Validation therefore checks whether we can **match the 4.4–4.5 floor at the corrected price and still earn our margin**, plus whether one visible differentiator exists. It does not check whether we can beat bad products.
**Weights are frozen on Day 1.** A SKU's verdict can change only when new evidence goes into the override block (Scoring Rubric H34:L40). Editing weights after seeing a result is not allowed.

---

## 1. Day-by-day plan

Owners: **F** = Founder (decision owner) · **S** = Sourcing lead · **Q** = QC / product analyst · **V** = review coder (VA, German reader). Hours are per-day **[EST]**.

| Day | Step | Owner | Time | Output |
|---|---|---|---|---|
| 1 | Kick-off. Freeze rubric weights and per-SKU thresholds. Confirm corrected prices. Agree the €-budget for incumbent buys and samples | F | 2 h | Signed-off Scoring Rubric rows 44–53 and 65–66 |
| 1 | Send sample + document requests to the 2 shortlisted suppliers per SKU (gas-spring maker datasheet, UV/QUV report, salt-spray, magnet grade, REACH) | S | 3 h | 10 sample POs; document checklist sent |
| 2 | Order the 10 **core** incumbent ASINs (plus the 4 optional ones if budget allows) for delivery to a German address | S | 1 h | Purchase log (ASIN Buy List col K/N) |
| 2 | Set up review export for 18 ASINs (core + optional + mine-only); define the sample: **all 1–3★ reviews from the last 12 months, cap 150 per ASIN; at least 60 per SKU** | Q | 3 h | Raw review files per ASIN |
| 3 | Calibration: V and Q both code the same 20 reviews and compare tags. Target ≥ 80 % agreement, otherwise refine Theme Library definitions | Q, V | 3 h | Calibrated tag set |
| 4 | Mine **WS-01** (tectake ×2, Arebos, Panorama24, B0855QJFXG). Replace "TO CAPTURE" with verbatim quotes, n, sample size | V | 6 h | Review Mining rows filled |
| 5 | Mine **WS-02** (DEUBA, B0BZSBW5ML, heavy-duty B0C4TDZM8F) | V | 5 h | Rows filled |
| 6 | Mine **OF-01** (Nulaxy, Lamicall, AOVUYCK, Babacom, CIRYCASE) | V | 6 h | Rows filled |
| 7 | Mine **OF-02** (suptek MD01A, ErGear, NB Smoovex, BONTEC dual, HUANUO, MOUNTUP) | V | 6 h | Rows filled |
| 8 | Mine **BG-01** (KADAX, GarPet, Lechuza, Spetebo, Tymar, Stimo) | V | 6 h | Rows filled |
| 8 | Incumbent units arrive. Unbox, photograph and weigh each one, measure the carton, count parts | Q | 4 h | Teardown photo log |
| 9 | QA 10 % of coded rows; resolve "OTHER" tags; finalise Severity and Fixable scores | Q | 3 h | Theme Summary final |
| 10 | Run checklist tests on the incumbents (WS01-01/03/06, WS02-01, OF01-02/03, OF02-01 start 7-day sag, BG01-04/06/10) | Q | 6 h | Benchmark values per checklist ID |
| 11 | Turn every row with priority ≥ 30 into a spec line and send the updated spec sheet to suppliers | Q, S | 4 h | Spec sheet v2 per SKU |
| 12 | Differentiator test: for OF-01 (360°/lip/bag), WS-02 (5 bars vs 3) and OF-02 (dual-arm bundle), quote the cost delta from suppliers | S | 3 h | Cost delta per option |
| 13 | Price acceptance check: show 3 price points to a 20-person panel (e.g. a PickFu-style poll or warm network) per SKU. **[EST] method, budget ≈ €40–60 per SKU** | F | 3 h | Preferred price and share choosing ours vs the benchmark |
| 14 | **Checkpoint 1.** Review the themes, the benchmarks and the OF-02 rescue options. Drop any SKU that cannot meet its must-pass conditions, so no sample money is spent on it | F | 2 h | Memo note; SKU list for samples |
| 15–16 | Supplier samples arrive (express ≈ 7–12 days from Day 1 **[EST]**). Log them in, check them against the PO, tag golden-reference unit 1 | Q | 4 h | Sample intake log |
| 16 | Read the OF-02 incumbent 7-day sag result (started Day 10) | Q | 1 h | Benchmark sag mm |
| 17–19 | Run the full checklist on each sample (see §4). Start the 7-day load tests (WS01-06 hook creep, OF02-01 sag, OF01-04) | Q | 6 h/day | Checklist results per ID |
| 18 | Send coupons for salt spray (96 h) and drop tests to a lab if the supplier report is missing or older than 24 months | S | 2 h | Lab PO |
| 20 | Side-by-side comparison: our sample vs the core incumbent on the top-3 themes per SKU | Q | 4 h | Comparison sheet with photos |
| 21 | **Checkpoint 2.** Set the provisional sample verdict (Pass / Conditional / Fail) and request re-samples for any Conditional | F, Q | 2 h | Scoring Rubric row 67 provisional |
| 22 | Re-quote landed cost with the final spec: unit price at MOQ, carton dims and weight, HS code and duty | S | 4 h | Updated block A (rows 6–13) |
| 23 | FBA fee check: measure the sample carton and re-tier the FBA fee (decisive for OF-02 ≤ €5.90 and BG-01) | Q | 2 h | FBA fee overrides |
| 24 | Compliance pass per SKU: GPSR risk assessment draft, warnings, claims ≤ 80 % of measured (UWG), REACH/UV declarations. Re-score compliance risk 1–5 | Q | 5 h | Override row 40 |
| 25 | Refresh demand: 90-day trend and peak/trough month for all 5 SKUs from the same third-party tool. Replace the [EST] values for WS-02, OF-02 and seasonality | Q | 3 h | Overrides rows 37–38 |
| 26 | Re-check the competitive set: price, rating and review count of the top-10 (moat and price-gap overrides) | V | 3 h | Overrides rows 35–36 |
| 24–26 | 7-day load tests end: read the creep and sag values | Q | 1 h | Final sample results |
| 27 | Enter all overrides and the final sample verdict. The rubric computes the verdicts | Q | 3 h | Scoring Rubric section D final |
| 28 | Write one Decision Memo per SKU (sheet "Decision Memo", select the SKU in C4) | F, Q | 5 h | 5 memos (PDF print) |
| 29 | Decision meeting: GO / CONDITIONAL / NO-GO, PO size, PSI date, cash check against the KPI Dashboard opening cash | F, S, Q | 2 h | Signed memos |
| 30 | Hand-off: lock spec sheets and golden samples, place POs for GO SKUs, pre-fill KPI Dashboard thresholds and the week-1 rows | S, Q | 4 h | POs, PSI booking, live dashboard |

**Limits of the 30-day window:**
- A 1,000 h UV test (BG01-01/02) takes about 6 weeks and cannot finish inside 30 days. BG-01 can only pass on an **existing** supplier report for the exact resin and colour.
- A 5,000-cycle gas-spring test (OF02-02) needs a spring-maker datasheet or a lab test.

---

## 2. Incumbent ASINs to buy and analyse

These come from the competitor workbook (`1_Competitors`); the full list with formulas is in the **ASIN Buy List** sheet.

| SKU | BUY – core | BUY – optional | Mine only (no purchase) |
|---|---|---|---|
| WS-01 | B08LZSQQHW tectake #1 (€26.22) · B09MFRWFQ2 Arebos #2 (€25.69) | B07DWVZP74 Panorama24 (thin-sheet failure reference) | B0855QJFXG (4.0★, quality complaints) |
| WS-02 | B08XLYZTVJ DEUBA 6×45 cm (€24.48) · B0BZSBW5ML 5×30 cm (€22.23) | B0C4TDZM8F heavy-duty (USD only; EUR price not captured) | — |
| OF-01 | B07P6X63SD Nulaxy 14,577 reviews (€17.04) · B0FJ8CSGBB Lamicall, the only one at €33.81 | B0GF1W2CQS AOVUYCK €7.02 price attacker | — |
| OF-02 | **B0CGX7BY2T suptek MD01A, the same model as our supplier's, at €18.63** · B0FQM6QB48 ErGear anti-sag (€21.15) | B0G523STF2 NB mechanical spring | B01MR397OH BONTEC (39,115 reviews) |
| BG-01 | B0C3CLCXGG KADAX 3×60 cm 4.2★ (€32.08) · B0D8QQW2JB GarPet 4.8★ (€36.91) | B003E5YT5A Lechuza (quality ceiling) | B0GNYV7LD3 Spetebo |

**Purchase budget [CALC]:** 10 core units come to **€258** and the 3 EUR-priced optional units add **€87**, excluding shipping and the USD-only listing. All units are kept as teardown references.

## 3. Review-mining method (Review Mining sheet)
- **One row = one theme on one ASIN**, aggregated over the review sample. Columns: theme tag (dropdown from the Theme Library), severity 1–5, frequency (n mentions ÷ negative reviews read), verbatim German quote plus an English gloss, fixable-by-our-spec score 0–3, linked checklist ID, and the resulting spec requirement.
- **Priority score = Severity × Frequency % × Fixable × 10** (scale 0–150). **≥ 30 means the theme must go into the spec sheet**; such rows turn red.
- 31 **SEED** rows are pre-filled from the niche-level complaint themes. Their severity and fixability are **[EST]**, and their quotes are marked "TO CAPTURE" because product-level review text was **not captured** in Task 4.
- Themes scored Fixable 0–1 (such as VALUE, brand trust, or the review moat itself) feed the price and bundle decision, not the spec.

## 4. Sample evaluation plan (links to `de_sample_inspection_checklists.md`)

| SKU | Units | Gate tests: any Critical fail rejects the sample | Benchmark against | 7-day test |
|---|---|---|---|---|
| WS-01 | 2 per supplier | WS01-01 gauge ≥ 0.80 mm · 03 burrs · 04 pitch · 06 hook 10 kg/24 h · 10 count = 38 | tectake, Arebos | Hook creep |
| WS-02 | 2 sets | WS02-01 pull force per side · 03 N-grade vs reference · 10 lengths · 12 printed claim ≤ 80 % of measured | DEUBA (6 bars) | 500 g wrench + 1 kg hammer held 24 h |
| OF-01 | 2 | OF01-02 wobble ≤ 2.0 mm · 03 hinge torque ≥ 80 % · 05 level lock · 08 edges · 11 stability with 16" device | Nulaxy, Lamicall | 10 kg static load (OF01-04) |
| OF-02 | 2 + spring datasheet | OF02-01 sag ≤ 2 mm/24 h and ≤ 4 mm/7 d · 03 rated load +10 % · 04 VESA · 05 clamp 10–90 mm · 12 pinch points · 14 German manual | **suptek MD01A: our sample must beat it** | Sag at 7 days |
| BG-01 | 2 sets | BG01-03 virgin PP + HALS declaration · 04 wall ≥ 2.0 mm · 05 frost · 06 drainage · 07 litres ± 5 % · 09 leak · 10 rail fit · 11 wind | KADAX, GarPet | Leak 24 h; UV = report only |

**Decision rule:**
- **Sample verdict:** 1 Critical fail = **Fail**. 2 or more Major fails = **Fail**. 1 Major fail = **Conditional**, which allows one re-sample.
- **Rubric:** a **Fail** triggers the kill switch in the Scoring Rubric (row 67 → 68).
- **Photo evidence:** every reading is photographed with the instrument visible.

## 5. Go/no-go rubric (Scoring Rubric sheet)

| Criterion | Weight | Score 5 (best) → 1 | Source |
|---|---|---|---|
| Rating gap (niche average) | 15 % | ≤ 4.10 → ≤ 4.50 | [DATA] |
| Price gap (our price ÷ top-10 EUR average) | 15 % | ≤ 1.00× → ≤ 1.80× | [CALC] |
| Review moat (top-10 average reviews) | 15 % | ≤ 500 → ≤ 8,000 | [DATA]/[CALC] |
| Seasonality (peak ÷ trough) | 10 % | ≤ 1.5× → ≤ 10× | BG-01 [DATA], others [EST] |
| Demand trend | 10 % | ≥ +10 % → ≥ −20 % | WS-01 / OF-01 [DATA], others [EST] |
| Landed cost vs realistic price (CM % of net) | **20 %** | ≥ 35 % → ≥ 15 % | [CALC] at corrected price |
| Compliance risk (1–5) | 15 % | ≤ 1 → ≤ 4 | [EST] |

**Kill switches** (any one forces NO-GO): CM below 10 %, compliance risk = 5, or sample verdict = Fail.

**Per-SKU thresholds (GO / CONDITIONAL floor):**

| SKU | GO | CONDITIONAL floor | Must-pass conditions |
|---|---|---|---|
| WS-01 | 3.50 | 2.75 | Gauge, burr and hook tests pass. The Day-25 demand refresh shows no worse than −25 %. First PO ≤ 300 sets |
| WS-02 | 3.50 | 2.75 | Bundle fixed: either 5 bars, or 3 bars at €24.90 with pull force ≥ DEUBA |
| OF-01 | 3.50 | 2.75 | A visible differentiator exists, and the price panel accepts ≥ €24.90 |
| OF-02 | **3.75** | 3.00 | Landed cost ≤ €6.50 and FBA fee ≤ €5.90, **or** repositioned as a dual-arm bundle. Spring maker named. Safety-critical, so the bar is higher |
| BG-01 | **3.25** | 2.50 | Valid UV report and stock in Germany by end of January. No reorder after May. Seasonality is already scored, so the threshold is lower to avoid penalising it twice |

**What validation can realistically change [EST]:**
- **WS-01, WS-02:** move to GO only if the evidence improves (e.g. WS-02 ships 5 bars at the same CM, or the WS-01 demand decline flattens).
- **OF-01:** stays NO-GO unless a differentiator lifts both price acceptance and the rating score.
- **OF-02:** stays NO-GO unless re-sourcing hits the cost ceilings.

## 6. Decision memo (Decision Memo sheet: one page, A4)
Select the SKU in C4. The verdict, score, threshold, kill switch, the 7-criterion scorecard and the economics (retail, landed cost, contribution, CM %, break-even ACOS, landed-cost ceiling) fill in automatically. The founder completes 6 boxes of up to 3 bullets each:
1. Top review themes we fix
2. Sample result by checklist ID
3. Risks and mitigations
4. What would change the decision
5. First PO (units × landed cost, cash left after the PO, PSI date)
6. Sign-off

## 7. Launch KPI dashboard (KPI Dashboard sheet)
- **Thresholds per SKU:**
  - Rating floor 4.4 and target 4.5. This follows the Task 5 F4 finding: reach the competitive floor and hold it.
  - Reviews by week 12 **[EST]**.
  - Conversion target **[EST]**.
  - Return-rate ceiling = model return rate × 1.25.
  - Break-even ACOS (pre-ad CM %).
  - TACOS target = planned ad % of net revenue.
- **ACOS glide path:** 12 weeks, from 1.6× break-even in W1 down to 0.8× by W11–12 **[EST]**. Recalibrate after 14 days of impressions.
- **Weekly tracker** (5 SKUs × 12 weeks):
  - Inputs: price, rating, total reviews, sessions, units, ad spend, ad sales, total sales, returns.
  - Calculated: review velocity, conversion, ACOS, TACOS, return rate.
  - An auto **Flags** column shows RATING / ACOS / RETURNS / CONV / TACOS breaches in red.
- **Monthly portfolio view (M1–M12):**
  - Orders vs target: the base-case ramp, to re-baseline at the corrected prices.
  - Cumulative reviews, blended rating, TACOS, return rate.
  - Cash in/out and closing cash balance from the €15,000 opening, with a **€3,000 cash floor [EST]**. Breaching the floor means no new POs.

**Review cadence:**
- **Weekly:** flags plus an ACOS vs glide-path check.
- **Monthly:** re-run the Scoring Rubric for any SKU whose rating stays below 4.4 for 3 weeks or whose return rate breaches its ceiling for 2 weeks in a row. These are the stop/fix triggers.
