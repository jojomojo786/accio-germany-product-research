# DE portfolio — inventory, reorder & working-capital calendar

WS-01 · WS-02 · OF-01 · BG-01 · OF-02 excluded (gated pending re-sourcing)  
Horizon: Jan–Dec (M1–M12), with the procurement lead-up in Nov–Dec of the prior year.  
All amounts EUR. **Every figure is an estimate** built from the workspace landed-cost and scenario models; supplied inputs are marked `[input]`.

## The verdict in one line

EUR 15,000 buys the MOQ-minimum launch (600 units, EUR 6,581) and one reorder — it does not fund the forecast plan, which needs about EUR 35,335 of additional capital to keep a EUR 4,300 cash floor.

## Plan at a glance

| | Plan A — commercial | Plan B — EUR 15k executable |
|---|---:|---:|
| Units sold in year 1 | 4,160 | 720 |
| Unmet demand (units) | 0 | 3,440 |
| Net revenue (ex-VAT) | 118,676 | 21,503 |
| Contribution after ads, FBA, referral | 21,380 | 3,134 |
| Goods purchased (landed) | 53,051 | 7,320 |
| Purchase orders | 20 | 5 |
| Lowest cash balance | -31,035 (Aug) | -2,202 (Dec) |
| Extra capital to hold a EUR 4,300 floor | 35,335 | 6,502 |
| FBA storage for the year | 3,799 | 636 |

## 1. Monthly unit forecast (base case)

| SKU | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WS-01 | 0 | 8 | 53 | 88 | 108 | 111 | 111 | 122 | 146 | 177 | 232 | 204 | **1,360** |
| WS-02 | 0 | 7 | 50 | 78 | 98 | 101 | 101 | 105 | 117 | 131 | 166 | 166 | **1,120** |
| OF-01 | 0 | 10 | 63 | 93 | 110 | 116 | 120 | 131 | 147 | 148 | 152 | 140 | **1,230** |
| BG-01 | 0 | 24 | 60 | 129 | 90 | 52 | 31 | 19 | 15 | 13 | 7 | 10 | **450** |
| **Total** | **0** | **49** | **226** | **388** | **406** | **380** | **363** | **377** | **425** | **469** | **557** | **520** | **4,160** |

- WS-01 carries the November peak at 2.05x its average month (1.70x on the pre-reset index); the -18.9% is applied as a one-off baseline reset (x0.811), not a continuing decline.
- BG-01 is constrained, not observed: April = 17.5x the weakest month, Mar–May = 60.6% of annual. Landing in January lifts the realised Mar–May share to 62.2% — conservative by about 1.6 points.
- OF-01 is held flat (0.93–1.08). WS-02 tracks WS-01 but flatter, so the gateway SKU does not carry peak stock.

## 2. Reorder points, safety stock, order quantities

Policy: monthly review; safety stock = z x CV x lead-time demand / sqrt(3) for a 3-month sea lead time; reorder point = lead-time demand + safety stock; order-up-to = lead-time demand + cover + safety stock, then rounded to MOQ and carton multiple.

| SKU | MOQ | Carton | ROP range | Safety stock range | Cover days | Order quantities placed |
|---|---:|---:|---|---|---:|---|
| WS-01 | 200 | 5 | 315–777 | 66–164 | 75 | Nov 200, Jan 370, Mar 200, May 335, Jul 585, Sep 200 |
| WS-02 | 100 | 10 | 263–538 | 37–75 | 60 | Nov 100, Jan 350, Mar 160, May 240, Jul 380, Sep 160 |
| OF-01 | 100 | 20 | 312–524 | 46–77 | 45 | Nov 100, Jan 380, Mar 180, May 300, Jul 300, Sep 220 |
| BG-01 | 200 | 2 | 40–385 | 11–106 | 45 | Nov 220, Feb 286 |

## 3. Order calendar — Plan A (commercial)

| # | Order | Arrival | SKU | Units | Value EUR | Deposit 30% | Balance 70% + QC |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | Nov | Jan | BG-01 | 220 | 2,647 | Nov 794 | Dec 2,153 |
| 2 | Nov | Jan | OF-01 | 100 | 616 | Nov 185 | Dec 731 |
| 3 | Nov | Jan | WS-01 | 200 | 2,612 | Nov 784 | Dec 2,128 |
| 4 | Nov | Jan | WS-02 | 100 | 947 | Nov 284 | Dec 963 |
| 5 | Jan | Apr | OF-01 | 380 | 2,341 | Jan 702 | Feb 1,939 |
| 6 | Jan | Apr | WS-01 | 370 | 4,832 | Jan 1,450 | Feb 3,683 |
| 7 | Jan | Apr | WS-02 | 350 | 3,314 | Jan 994 | Feb 2,620 |
| 8 | Feb | May | BG-01 | 286 | 3,441 | Feb 1,032 | Mar 2,708 |
| 9 | Mar | Jun | OF-01 | 180 | 1,109 | Mar 333 | Apr 1,076 |
| 10 | Mar | Jun | WS-01 | 200 | 2,612 | Mar 784 | Apr 2,128 |
| 11 | Mar | Jun | WS-02 | 160 | 1,515 | Mar 455 | Apr 1,361 |
| 12 | May | Aug | OF-01 | 300 | 1,848 | May 554 | Jun 1,594 |
| 13 | May | Aug | WS-01 | 335 | 4,375 | May 1,313 | Jun 3,363 |
| 14 | May | Aug | WS-02 | 240 | 2,273 | May 682 | Jun 1,891 |
| 15 | Jul | Oct | OF-01 | 300 | 1,848 | Jul 554 | Aug 1,594 |
| 16 | Jul | Oct | WS-01 | 585 | 7,640 | Jul 2,292 | Aug 5,648 |
| 17 | Jul | Oct | WS-02 | 380 | 3,599 | Jul 1,080 | Aug 2,819 |
| 18 | Sep | Dec | OF-01 | 220 | 1,355 | Sep 407 | Oct 1,249 |
| 19 | Sep | Dec | WS-01 | 200 | 2,612 | Sep 784 | Oct 2,128 |
| 20 | Sep | Dec | WS-02 | 160 | 1,515 | Sep 455 | Oct 1,361 |
| | | | **Total** | **5,266** | **53,051** | **15,915** | **43,135** |

- Orders cluster every two months (Nov, Jan, Mar, May, Jul, Sep) so LCL shipments consolidate.
- The November order lands in January — that is what satisfies the BG-01 31 January constraint.
- No purchase order after month 10: anything ordered later lands after the year-end peak.
- Lead time 70–85 days door-to-FC `[input]`; modelled at 78 days, arrival = order + 3 months including a receiving buffer.

### BG-01 — the constrained SKU

| | Order | Arrival | Units | Purpose |
|---|---|---|---:|---|
| PO1 | Nov | Jan | 220 | Lands by 31 Jan; covers the February–April peak plus safety stock |
| PO2 | Feb | May | 286 | Covers the rest of the season; the last order before the May cut-off |

No reorder after May `[input]`. Anything unsold after the season is carried at the Q4 storage rate for a year before it can sell again — the plan sizes PO2 to leave a small buffer, not a season.

## 4. Cash timing and the funding gap

| Month | Amazon disbursement | Purchase cash out | Fixed + storage | Net | Closing (Plan A) | Closing (Plan B) |
|---|---:|---:|---:|---:|---:|---:|
| Nov (M-2) | 0 | -2,046 | 0 | 12,954 | 12,954 | 13,026 |
| Dec (M-1) | 0 | -5,975 | 0 | -5,975 | 6,978 | 7,219 |
| Jan | 0 | -4,203 | -3,167 | -7,370 | -392 | 3,050 |
| Feb | 0 | -9,273 | -2,712 | -10,929 | -11,321 | 1,374 |
| Mar | 537 | -4,279 | -2,204 | -5,946 | -17,267 | -275 |
| Apr | 2,571 | -6,185 | -2,226 | -5,840 | -23,107 | 19 |
| May | 4,985 | -3,080 | -2,130 | 1,395 | -21,712 | 1,254 |
| Jun | 5,667 | -7,656 | -2,122 | -3,581 | -25,293 | 780 |
| Jul | 5,475 | -3,926 | -968 | 1,391 | -23,902 | 56 |
| Aug | 5,281 | -11,373 | -1,041 | -7,133 | -31,035 | 590 |
| Sep | 5,499 | -1,645 | -961 | 4,205 | -26,830 | 48 |
| Oct | 6,287 | -6,773 | -1,419 | -1,905 | -28,735 | -702 |
| Nov | 7,130 | 0 | -1,225 | 7,940 | -20,796 | -1,452 |
| Dec | 17,956 | -844 | -1,223 | 15,890 | -4,906 | -2,202 |

Amazon disburses 85% in M+1 and 15% in M+2 `[input]`; proceeds are net of referral fee, FBA fee, returns and advertising. Goods are paid 30% at order and 70% two months before they sell, and import VAT is paid at arrival and reclaimed the following month.

**Funding options, in order of preference:** (1) reduce to two SKUs for the first season and add the others from generated cash, cutting the capital requirement by roughly 40%; (2) defer the launch by one quarter so the November build is funded from trading rather than equity; (3) raise about EUR 35,000 of additional equity or a revolving facility sized to the August low point. Buying less does not work — the MOQ floor already consumes a third of the capital.

**The gap is timing, not margin.** Year-1 contribution is EUR 21,380, but fixed commitments (setup EUR 8,600 + overhead EUR 9,000) alone exceed the EUR 15,000 capital before a single unit is bought. Plan A needs EUR 35,335 of additional capital to hold a EUR 4,300 floor; it reaches -31,035 in Aug without it.

### Scenario stress — ramp slip

| Scenario | Units | Unmet | Net revenue | Contribution | Lowest cash | Month |
|---|---:|---:|---:|---:|---:|---|
| Base — launch on plan | 4,160 | 0 | 118,676 | 21,380 | -31,035 | Aug |
| 2-month ramp slip | 3,865 | 295 | 111,197 | 20,127 | -20,537 | Oct |
| 4-month ramp slip | 2,934 | 1,226 | 85,451 | 15,749 | -16,798 | Aug |

The slip lowers the cash requirement as well as the revenue — fewer units get ordered — so the trough improves. That is not comfort: it is the same failure seen from the other side.

Slipped months are treated as **permanently lost**, not deferred. BG-01 is the exposure: landing in January and selling from May puts the April peak out of reach, and there is no second season.

## 5. Storage and aged-inventory risk

Storage for the year: **EUR 3,799** on a peak of about 12.8 m3. The rate doubles to EUR 52.20/m3 in October–December `[input]`, so the November build is timed to land in September.

| SKU | Peak on-hand | Peak month | Units >120 days cover | Worst dwell | 271-day surcharge risk |
|---|---:|---|---:|---:|---|
| WS-01 | 766 | Oct | 150 | 167 days | Low |
| WS-02 | 442 | Oct | 0 | 96 days | Low |
| OF-01 | 322 | Oct | 0 | 83 days | Low |
| BG-01 | 220 | Jan | 68 | 263 days | Watch — carries into next season |

WS-01 is the larger aged-stock exposure: about 150 units sit beyond 120 days of cover at the October peak, cleared by the November sell-through — acceptable, but it is what makes the Q4 storage bill EUR 669 in October.

**Year-end stock: 1,106 units, EUR 11,692 at landed cost** — about 2.7 months of sales. That is deliberate: it bridges January–March without a purchase order, and no PO can be placed after month 10 anyway. It is also why the large December disbursement does not clear the cash deficit — the money is sitting in the warehouse, not the bank.

BG-01 is the one SKU that will age: the 220-unit first order plus the 286-unit second order exceed season demand by roughly 56 units, which sit from January to December and cross the 271-day threshold in late January before the next season opens. The surcharge exposure is trivial (about EUR 49 a month on 1.8 m3) but it is dead capital; trimming the second order to about 230 units removes it and still covers the peak.

## 6. KPI triggers

| KPI | Amber | Red | Action |
|---|---|---|---|
| Forward cover | 45 days | 30 days | At 30 days a sea reorder is arithmetically too late — air-bridge or accept the stockout and cut ad spend on that ASIN |
| Position vs ROP | ROP | ROP x 0.8 | Place the PO in the same review |
| Sell-through vs forecast (4 wk) | 85% | 70% | Cut the next PO 40%; do not reorder into a falling curve |
| Contribution margin | 12% | 6% | Reprice, renegotiate landed cost, or delist at the next PO |
| Aged stock >120 days | 50 units | 150 units | 15% coupon on the aged ASIN only; recheck in 3 weeks |
| Aged stock >270 days | 20 units | 60 units | Clear at the liquidation floor, then remove or dispose |
| Closing cash | EUR 5,500 | EUR 4,300 | Freeze all new POs |
| BG-01 landing | 15 Jan | 31 Jan | Switch to air for the balance of PO1 — the April peak is unreachable otherwise |
| BG-01 season capture by 31 May | 70% | 55% | No reorder is possible after May; discount from 1 June rather than hold |
| WS-01 stock on 1 September vs Sep–Nov demand | 1.3x | 1.1x | Air-freight the gap in September or accept a November stockout |

Liquidation floor = (loaded + FBA) / 0.85 x 1.19 — the price at which referral fee and VAT are covered and goods plus fulfilment are recovered with zero contribution:

| SKU | Retail | Break-even / liquidation floor | Discount to retail |
|---|---:|---:|---:|
| WS-01 | 44.90 | 25.19 | -44% |
| WS-02 | 24.90 | 17.75 | -29% |
| OF-01 | 27.90 | 13.12 | -53% |
| BG-01 | 39.90 | 23.74 | -40% |

Below that floor every sale destroys cash; discounting stops there and switches to removal or disposal.

## Hard stops

- BG-01: stock lands by 31 January, no purchase order after 31 May.
- No purchase order after month 10 for any SKU.
- Do not place a PO while closing cash is below EUR 4,300.
- OF-02 stays out of the plan until it has a validated landed cost — without one it cannot be given a reorder point or a safety stock.

---

**Basis note on the EUR 4,300 trough.** The prior scenario model showed about EUR 4,300 on an accrual basis, with VAT-inclusive revenue and goods costed when sold. This plan is cash-basis: goods are paid two months before they sell and revenue is ex-VAT. That timing difference is what moves the August low point to -31,035. Adding EUR 35,335 of capital reproduces the +4,300 trough exactly. Full workings in the `Assumptions` sheet.
