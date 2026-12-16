# German tax estimate and funding options — DE market entry

Companion note to `de_financial_scenarios.xlsx`. All figures are **estimates for planning**, not tax advice. The tax
rate used throughout the model is **29.8% combined at Hebesatz 400%**, fixed for this exercise.

---

## 1. The tax stack (GmbH, single German location)

| Component | Rate | Applied to | Note |
|---|---|---|---|
| Körperschaftsteuer | 15.000% | Taxable profit | Flat for a GmbH, no progression |
| Solidaritätszuschlag | 5.5% of KSt = 0.825% | The KSt above | Still levied in full, no threshold for companies |
| **Subtotal corporate** | **15.825%** | Taxable profit | |
| Gewerbesteuer Steuermesszahl | 3.5% | Gewerbeertrag | |
| Hebesatz | 400% (factor 4.0) | — | Municipal multiplier, **the assumption used** |
| Gewerbesteuer effective | 14.000% | Gewerbeertrag | 3.5% × 400% |
| **Combined rate used in the model** | **29.825% → 29.8%** | Taxable profit | 15.825% + 14.0% |

**29.8% is deliberately conservative for two reasons:**

1. **Gewerbesteuer is itself deductible from taxable profit** (§ 9 GewStG). The true combined burden is roughly
   **27.6–28.0%**, not 29.825%. Using 29.8% overstates tax by about 2 percentage points of profit — the safe direction
   for a plan, but do not be surprised if the actual assessment comes in lower.
2. **A GmbH gets no Gewerbesteuer Freibetrag.** The €24,500 allowance applies to sole traders and partnerships, not to
   a Kapitalgesellschaft. Tax is due from the first euro of profit.

**Structural note:** 29.8% is the rate for a *single* location. A second warehouse or a branch in another municipality
triggers Zerlegung (apportionment) between Hebesätze — a reason to keep the registered seat and the operation in the
same, low-multiplier municipality.

---

## 2. Hebesatz sensitivity — where you register matters

| Hebesatz | GewSt effective | Combined rate | Tax on €100,000 of profit | Context |
|---|---|---|---|---|
| 350% | 12.25% | **28.08%** | €28,080 | Low-multiplier municipality |
| **400%** | **14.00%** | **29.83%** | **€29,825** | **Model assumption** |
| 410% | 14.35% | 30.18% | €30,175 | German average, 2025 |
| 450% | 15.75% | 31.58% | €31,575 | Large city, e.g. Berlin |
| 490% | 17.15% | 32.98% | €32,975 | Munich / highest tier |

The spread between the lowest and highest tier is **~4.9 points of profit**. On the base-case €23,008 of EBITDA that is
roughly **€1,100 a year** — small at this scale, but it is free money and it compounds as the business grows. It is a
tie-breaker when choosing a formation address, not a reason to compromise on logistics.

Also check the **Gewerbesteuer-Vorauszahlung schedule** (10 Feb / 10 May / 10 Aug / 10 Nov) — it is separate from the
Körperschaftsteuer schedule and both hit cash in the first year of profitability.

---

## 3. Year-1 tax estimate — base case

| Line | Amount |
|---|---|
| Gross revenue | €194,463 |
| Net revenue (ex-VAT) | €163,414 |
| Contribution (after all variable costs incl. advertising) | €40,608 |
| Fixed overheads (€750 × 12) | −€9,000 |
| Launch & setup written off | −€8,600 |
| **EBITDA = taxable profit before loss carryforward** | **€23,008** |
| **Tax @ 29.8%** (loss carryforward applied) | **€6,856** |
| **Net profit after tax** | **€16,152** |

| Scenario | EBITDA | Tax @ 29.8% | Net profit |
|---|---|---|---|
| Downside | €5,391 | €1,606 | €3,784 |
| **Base** | **€23,008** | **€6,856** | **€16,152** |
| Upside | €38,120 | €11,360 | €26,760 |

Assumes full expensing of launch costs, no capitalisation, and a Verlustvortrag that offsets the M1–M5 losses before any
tax is charged. A Verlustvortrag is unlimited and unrestricted for Körperschaftsteuer — that is a real advantage of
starting with a GmbH in a loss year.

---

## 4. Cash timing — the part that catches people

| Item | Rate | Timing | Cash impact |
|---|---|---|---|
| Umsatzsteuer (output VAT) | 19% | Monthly or quarterly return | Pass-through. Collected inside the retail price, remitted, never revenue. The model therefore runs on **net revenue** throughout. |
| Einfuhrumsatzsteuer (import VAT) | 19% | Paid at customs clearance | Reclaimable in full as Vorsteuer, **economically neutral but a real 1–2 month cash gap.** On the base case that is roughly €1,000–1,900 tied up at any time during ramp. |
| Körperschaftsteuer Vorauszahlung | 15.825% | 10 Mar / 10 Jun / 10 Sep / 10 Dec | Quarterly. First-year company pays small amounts and trues up on assessment. |
| Gewerbesteuer Vorauszahlung | 14.0% | 10 Feb / 10 May / 10 Aug / 10 Nov | Same mechanic, different dates — budget both. |

The model charges tax only once cumulative profit turns positive, which is the correct treatment for a loss-making first
year but understates the *cash* outflow in year 2, when the assessment for year 1 arrives on top of current-year
prepayments. Keep roughly one quarter of the year-1 tax figure (≈€1,700) as a standing buffer.

---

## 5. Funding — what this plan actually needs

**The model says the base case does not need external funding.** On the ramp, the 5-SKU path absorbs only about
**€4,300 of the €15,000** at its trough:

| Scenario | Year-1 units | Gross revenue | Contribution | Lowest cash | Closing cash M12 |
|---|---|---|---|---|---|
| Downside | 3,906 | €132,023 | €22,991 | €12,132 | €21,976 |
| **Base** | **5,580** | **€194,463** | **€40,608** | **€10,670** | **€28,118** |
| Upside | 6,975 | €243,079 | €55,720 | €9,283 | €34,021 |

Two things follow, and both contradict the launch-budget headline:

- **The €29,700 launch budget overstates the requirement.** It double-counts PPC (€4,500 in the budget while the ads %
  line already carries advertising) and it front-loads a first inventory of €10,400 plus €2,900 freight — far deeper
  than a 5–6 week sea lead time actually needs to serve a ramp starting at 160 units a month.
- **The binding constraint is margin, not capital.** At €7.28 of blended contribution per unit, a 5–10% cost or price
  shock removes more value than any plausible financing cost. Fix the unit economics first.

One caution on the closing-cash figure: **roughly one month of stock (≈€6,000) is committed but unpaid at M12**, so the
honest year-end number is closer to **€22,000**, not €28,118.

### Timing risk, not amount risk

The buffer equals about **four months of fixed cost and launch spend**. That defines the survivable delay:

- **2-month ramp delay** → survivable on the €15,000.
- **4-month ramp delay** → not survivable; overhead and launch cash keep going out while disbursement has not started.
  This is the case to insure against, and it needs **€10,000–15,000**, not the whole launch budget.

### Options, ranked by fit for this plan

| Option | Indicative amount | All-in cost | Time to cash | Fit |
|---|---|---|---|---|
| **Supplier credit: 30/70 → 20/80 or net 30** | €2–5k working capital per cycle | 0% (price may move 1–3%) | 1–2 weeks | **Best** |
| Founder equity | €15,000 available | 0% | Immediate | Partial — covers base, thin buffer |
| KfW ERP-Gründerkredit (StartGeld / Universell), via Hausbank | €25k–125k typical | ~5–8% p.a. | 4–8 weeks | Good — verify current terms |
| Bürgschaftsbank guarantee | 80% of loan principal | ~1–1.5% p.a. | 4–6 weeks | Good (enabler, not cash) |
| Hausbank Betriebsmittelkredit / Kontokorrent | €10–25k | ~6–9% p.a. | 2–4 weeks | Moderate — newco needs the guarantee behind it |
| Amazon Lending | €5–50k, invite-only | ~8–16% | Days once invited | Moderate — arrives after the trough |
| Revenue-based financing | €10–100k | 12–25% effective | 1–2 weeks | Poor — cost exceeds the contribution margin |
| State / regional grants | €2–10k | Free | 3–6 months | Opportunistic — fund marketing, not working capital |

### Recommended sequence

1. **Do not raise more than the trough requires.** Size off the Cash Flow memo rows, never off the €29,700 headline.
2. **Negotiate supplier terms before borrowing anything.** Moving 30/70 to 20/80 removes cash out rather than adding
   cash in, and it costs nothing. Do it on the *second* order, once you are a proven buyer.
3. **If a facility is needed, use a Bürgschaftsbank-backed KfW line**, applied for 4–8 weeks before it is needed.
   Revenue-based lenders price at 12–25%, which at a 24.8% contribution margin is the difference between a viable and a
   non-viable first year.
4. **Keep the €15,000 as equity, not a shareholder loan.** Interest on a shareholder loan is taxable income for the
   company and creates a repayment obligation exactly when cash is tightest.
5. **Do not fund the 5-SKU line on €15,000 *and* a slow ramp.** Either launch 2 SKUs (lean launch €4,700, much smaller
   inventory trough) or accept that the 5-SKU path has no room for a delay.

---

## 6. What would change these conclusions

| Trigger | Effect on tax | Effect on funding |
|---|---|---|
| Hebesatz resolves at 450%+ (large city) | +1.8 pts → tax on base case ≈ €8,250 | Negligible |
| Entity is a UG or GmbH & Co. KG rather than a GmbH | KG: GewSt Freibetrag €24,500 applies, Soli unchanged | Structure matters more than rate here |
| Profit exceeds ~€200k | Consider GewSt add-back planning and § 8b exemptions | Facility becomes cheaper than equity |
| Ramp slips 4+ months | Year-1 tax → €0 (larger Verlustvortrag) | **Triggers the €10–15k facility** |
| OF-02 dropped, mix reallocated | Blended CM 24.8% → **~28%**; tax rises with profit | Need falls further |

**The single highest-value action is not financial.** Dropping or re-sourcing OF-02 lifts blended contribution from
€7.28 to roughly €8.33 per unit — worth about €5,900 of year-1 contribution at current volume, more than any financing
term on the list above, and it removes the one SKU that cannot cover its own launch allocation.

---

*Prepared from `de_unit_economics.xlsx`, `de_competitor_keyword_research.xlsx` and `de_product_shortlist.csv`.
Tax figures are estimates. Confirm entity form, Hebesatz and Vorauszahlung treatment with a Steuerberater before filing.*
