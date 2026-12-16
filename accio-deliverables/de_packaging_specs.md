# FBA prep & packaging specification — German launch SKUs

**Prepared:** 16 December 2026 · **Scope:** WS-01, WS-02, OF-01, OF-02, BG-01 · **Market:** Amazon.de

Every dimension and weight below is an **estimate** derived from the product shortlist and engineering judgement — not a measured sample. Re-measure the first pre-production unit of each SKU before carton tooling is ordered. Amazon charges storage on the unit as it measures it and fulfilment on the unit as it weighs it, so a 5 mm error on a carton is a permanent margin error.

Companion file: `de_logistics_landed_cost.xlsx` (sheets *SKU Specs*, *Packaging*, *FBA Fees & Storage*).

---

## 1. At a glance

| SKU | Unit box (cm) | Net kg | Ship kg | Master carton (cm) | Pack | Gross kg | m³/unit (carton) | FBA tier | Fee (EUR) |
|---|---|---|---|---|---|---|---|---|---|
| WS-01 | 58 × 40 × 4.5 | 1.95 | 2.10 | 60 × 42 × 25 | 5 | 10.45 | 0.0126 | Standard parcel (≤3.9 kg) | 4.93 |
| WS-02 | 47 × 13 × 4.5 | 0.78 | 0.93 | 48 × 28 × 24 | 10 | 8.30 | 0.0032 | Small parcel (≤1.4 kg) | 3.21 |
| OF-01 | 27 × 25 × 6 | 0.90 | 1.05 | 55 × 53 × 31 | 20 | 18.90 | 0.0045 | Small parcel (≤1.4 kg) | 3.21 |
| OF-02 | 44 × 30 × 12 | 3.55 | 3.70 | 46 × 32 × 25 | 2 | 8.10 | 0.0184 | Standard parcel (≤3.9 kg) | 4.93 |
| BG-01 | 62 × 22 × 22 | 3.10 | 3.25 | 63 × 45 × 24 | 2 | 6.80 | 0.0340 | Standard by weight; **dimension risk** | 4.93 |

Volume is master-carton volume divided by units per carton — the figure freight is billed on. Storage is charged on the smaller retail-box volume instead; see §7.

Fee = non-peak tier rate (EUR 3.15 / 4.83) × 1.02 for the fuel surcharge from 2 Nov 2026. Storage runs **EUR 0.076–0.826 per unit per month** in January–September and roughly doubles in October–December.

**The two numbers that decide whether a carton is acceptable:** 23 kg gross and 63.5 cm on any side. Every master carton above is inside both, but BG-01 is at 63 cm by design — see §4.5.

---

## 2. Shared requirements

### 2.1 Carton limits and construction
- **Gross weight ≤ 23 kg; no side > 63.5 cm.** Exceeding either triggers a repack at the fulfilment centre, billed back to you, and the unit may be refused.
- **Double-wall (BC flute)** for any carton over 15 kg or containing a fragile surface: WS-01, OF-01, OF-02, BG-01. Single-wall B flute is acceptable for WS-02 only.
- **H-tape, 48 mm, top and bottom.** Water-activated or acrylic. **No staples** — Amazon rejects them and they damage adjacent cartons.
- **No loose fill.** No polystyrene beads, no shredded paper, no loose bubble wrap. Amazon rejects cartons where filler escapes during handling. Use moulded pulp, folded corrugate inserts, or air pillows restrained inside the carton.

### 2.2 Poly bags
Required only where the retail unit is not a sealed box:

| Condition | Requirement |
|---|---|
| Bag opening ≥ 12.7 cm (5 in) | Suffocation warning in German, English and French, printed on the bag or on a label inside it |
| Wall thickness | ≥ 0.05 mm (50 micron) LDPE; ≥ 0.04 mm acceptable for light units |
| Barcode | FNSKU must be **on the retail unit or on the bag exterior**, readable without opening the bag |
| Air | Bag must not be vacuum-tight around a fragile item; leave a 20 mm vent fold |

Per SKU: **WS-02 no** (sealed retail box), **OF-01 yes if unsealed**, **WS-01 conditional** (yes only if hooks ship loose), **OF-02 yes** (two-part, hardware separated), **BG-01 yes** (pots are not sealed units).

### 2.3 Corner and surface protection
- **EPE corner blocks, 20 mm minimum**, on every carton containing a coated, anodised or painted surface, and on every rim that takes impact.
- **Powder coat (WS-01)** and **anodised aluminium (OF-01, OF-02)** are the fragile surfaces — they mark before they break, and a marked unit is a return.
- Specify a **minimum coating thickness** in the PO (40 micron for WS-01) and inspect it on the pre-production sample with a scratch test.

### 2.4 FNSKU labelling
- Applied by the 3PL, **on the retail unit**, never on a removable bag or a sleeve that can slip off.
- Overlay the retail barcode unless you are enrolled in commingled inventory — in which case the retail GTIN stays visible and the FNSKU sits beside it.
- One FNSKU per sellable unit. Multipacks and sets (WS-01, WS-02, BG-01) are one FNSKU for the set, not one per component.

---

## 3. Label artwork — what must be printed on the retail box

These four items block a launch. All must be **printed**, not stickered, because the artwork has to reach the printer 8–10 weeks before goods are ready.

| Mark | Content | Note |
|---|---|---|
| **EAN-13 / GTIN** | GS1 Germany prefix **400–440** | Nominal 37.29 × 25.93 mm at 100%; minimum 80% magnification (29.83 × 20.74 mm); **3.63 mm quiet zone** each side; X-dimension 0.33 mm nominal, never below 0.264 mm. Black on white, no gloss varnish over the symbol, never across a fold. Allocate the GTIN before artwork sign-off. |
| **GPSR — manufacturer** | Name, registered trade name, postal address, electronic address (email or URL) | Regulation (EU) 2023/988, applicable since 13 Dec 2024. On the product **or** its packaging. |
| **GPSR — EU responsible person** | Name, postal address, email of the EU-based RP | A separate block from the manufacturer. A German fulfilment address can serve only if the contract actually appoints them. Budget EUR 200–500/yr. |
| **LUCID / VerpackG number** | ZSVR registration number, `DE` + 13 digits | Register at LUCID **before the first carton ships**. Registration is free; the dual-system licence is EUR 250–600 in year one. |
| **Batch / lot code** | Human-readable, linked to the technical file | Keep the technical file and declaration of conformity for **10 years**. A code only a scanner can read fails a market-surveillance inspection. |
| **Made in China** | Country of origin | Customs and market surveillance both look for it. Print it — a sticker looks improvised and costs EUR 0.03–0.05/unit in labour. |
| **FNSKU** | Amazon barcode, applied by 3PL | See §2.4. |

**Do not add a CE mark speculatively.** None of the five SKUs plainly falls inside a CE-marking directive — a monitor arm and a laptop stand are not machinery, and a planter is not electrical. An unjustified CE mark is itself a compliance failure. Assess per SKU against the applicable directive and document the reasoning.

---

## 4. Per-SKU specification

### 4.1 WS-01 — Modular steel pegboard tool board, 38-pc set

| Item | Specification |
|---|---|
| Retail box | 58 × 40 × 4.5 cm, 350 gsm litho-laminated E-flute |
| Net / ship weight | 1.95 kg / 2.10 kg |
| Master carton | 60 × 42 × 25 cm, double-wall BC flute, **5 units**, 10.45 kg gross, 0.063 m³ |
| Poly bag | Not required if the board is fully enclosed; required for the loose hook bag |
| Protection | Four 20 mm EPE corner blocks on the board face; 3 mm greyboard either side of the hook bag; hook bag in a partitioned tray so hooks cannot mark the coating |
| Label | FNSKU on the retail box, not the bag |
| Constraint | **58 cm length exceeds the 45 cm parcel-handling assumption.** Confirm the fee tier with the real packed dimensions before tooling — one step up costs EUR 3.74/unit. |

### 4.2 WS-02 — Magnetic tool holder bar set, 3 pcs 8"/12"/18"

| Item | Specification |
|---|---|
| Retail box | 47 × 13 × 4.5 cm, 300 gsm folding boxboard, matt lamination |
| Net / ship weight | 0.78 kg / 0.93 kg |
| Master carton | 48 × 28 × 24 cm, single-wall B flute, **10 units**, 8.30 kg gross, 0.032 m³ |
| Poly bag | No — the sealed retail box is the shippable unit, with a tamper strip |
| Protection | 10 mm honeycomb pad between bars; moulded pulp or folded corrugate insert so bars cannot slide and chip |
| Label | FNSKU beside or over the retail barcode |
| Constraint | **Keep magnet orientation consistent** in the carton, or the bars attract each other and crack the housings. Confirm magnet material: neodymium changes the air-freight paperwork, not the duty. |

### 4.3 OF-01 — Aluminium laptop stand, 6–10 level adjustable

| Item | Specification |
|---|---|
| Retail box | 27 × 25 × 6 cm, 300 gsm folding boxboard |
| Net / ship weight | 0.90 kg / 1.05 kg |
| Master carton | 55 × 53 × 31 cm, double-wall BC flute, **20 units**, 18.90 kg gross, 0.090 m³ |
| Poly bag | Yes if the box is not sealed — 40 micron LDPE with a German/English/French suffocation warning |
| Protection | One corrugate divider per five units; 0.5 mm PE foam interleaf on anodised surfaces to prevent rub |
| Label | FNSKU on the retail box |
| Constraint | 20 units is the efficient pack and 18.90 kg leaves 4.1 kg of headroom. **Re-weigh if the supplier adds an accessory** — the carton is 4 kg from the 23 kg limit. |

### 4.4 OF-02 — Single gas-spring monitor arm, 17–32"

| Item | Specification |
|---|---|
| Retail box | 44 × 30 × 12 cm, 350 gsm litho-laminated E-flute |
| Net / ship weight | **3.55 kg / 3.70 kg** |
| Master carton | 46 × 32 × 25 cm, double-wall BC flute, **2 units**, 8.10 kg gross, 0.037 m³ |
| Poly bag | Yes — two-part bag with the hardware in a separate compartment |
| Protection | Four 20 mm EPE corner blocks plus a 20 mm foam end-cap at each end of the arm |
| Label | FNSKU on the retail box **and** a second FNSKU on the inner hardware bag |
| Constraint | **Hard: net weight must not exceed 3.55 kg.** At the shortlist's upper estimate of 4.5 kg the unit crosses 3.9 kg gross, leaves the standard parcel tier and the fee rises by an estimated EUR 1.30–3.00. Write a weighing clause into the PO. Ship the gas spring **compressed and locked**, with a cable-tie restraint and a "remove before use" tag. |

### 4.5 BG-01 — Balcony railing planter set, 3 × 60 cm

| Item | Specification |
|---|---|
| Retail box | 62 × 22 × 22 cm, 350 gsm litho-laminated E-flute |
| Net / ship weight | 3.10 kg / 3.25 kg |
| Master carton | **63 × 45 × 24 cm** (not 64), double-wall BC flute, **2 units**, 6.80 kg gross, 0.068 m³ |
| Poly bag | Yes — 50 micron LDPE with suffocation warning; the pots are not sealed units |
| Protection | Four EPE corner caps per pot **on the rim** — the rim is the impact point and the first thing to crack. Nested rim-to-base where the design allows, 5 mm foam interleaf between pots |
| Label | FNSKU on the retail box; fragile label on two adjacent master faces |
| Constraint | **63 cm is a hard Amazon limit, not a preference.** This SKU also carries the heaviest freight and storage burden in the range (0.034 m³/unit). A pack that fits 45 × 35 × 20 cm and about 0.020 m³ is worth roughly **EUR 2.00 of freight and EUR 1.00 of storage per unit** — redesign before the first PO, not after. |

---

## 5. Master carton markings

| Mark | Specification |
|---|---|
| Carton label | **Two** labels on opposite or adjacent faces: FBA shipment ID, carton number, FNSKU, quantity per carton. Place so a scanner reads the carton without rotating it |
| Weight and dimensions | Print gross weight and all three dimensions. A forwarder re-weighs and charges the greater of actual and volumetric — an understated carton becomes a surprise invoice |
| Handling symbols | Fragile (ISO 7000-0621) on **BG-01 and OF-02**; this way up (0623) on all five; keep dry (0626) on **WS-01 and OF-02** — powder coat and gas springs both dislike sustained humidity |
| Stack height | State a maximum: **3 high WS-01, 2 high BG-01, 3 high the rest.** Without it a forwarder stacks to the ceiling and crushes the bottom cartons |
| Sealing | H-pattern tape, both ends, 48 mm. No staples |

---

## 6. Pre-production checklist

Run this before the first purchase order, in this order:

1. **Measure one real unit** of each SKU — length, width, height, net weight — on a calibrated scale with the retail box closed and sealed. Replace the estimates in §1 with the measured values.
2. **Check the fee tier** in Seller Central's fee preview with the measured packed dimensions and weight. Resolve the WS-01 and BG-01 dimension flags here, not after tooling.
3. **Allocate the GTIN** through GS1 Germany and confirm the prefix is 400–440.
4. **Register with LUCID** and obtain the ZSVR number, then contract the dual system.
5. **Appoint the EU responsible person** and confirm the GPSR block wording with them before artwork sign-off.
6. **Artwork sign-off** with all seven marks in §3 placed, barcodes at ≥80% magnification with 3.63 mm quiet zones, and a printed proof scanned with a handheld reader.
7. **Drop test** one master carton of each SKU per ISTA 3A or 1A. A carton that survives the factory but not the FC is a return, not a saving.
8. **Send one prepped carton** to a German address through the candidate forwarder and inspect the labels, the bag, the corner protection and the printed weight (§ Forwarder Selection sheet).
9. **Write the weight and dimension limits into the PO** as pass/fail acceptance criteria — WS-02 ≤ 0.80 kg net, OF-02 ≤ 3.55 kg net, BG-01 carton ≤ 63 cm, every carton ≤ 23 kg.

---

## 7. Storage cost per unit (supplied rates)

Storage is charged on the **retail box volume** as Amazon measures it, not on the master carton.

| SKU | Unit m³ | EUR/unit/month Jan–Sep | EUR/unit/month Oct–Dec | 90-day dwell | As % of contribution |
|---|---|---|---|---|---|
| WS-01 | 0.0104 | 0.288 | 0.545 | 1.06 | 12.4% |
| WS-02 | 0.0028 | 0.076 | 0.144 | 0.28 | 6.1% |
| OF-01 | 0.0041 | 0.112 | 0.211 | 0.41 | 4.3% |
| OF-02 | 0.0158 | 0.436 | 0.827 | 1.60 | 8.5% |
| BG-01 | 0.0300 | 0.826 | 1.567 | 3.03 | 52.8% |

Rates: EUR 27.54/m³/month January–September, EUR 52.20 October–December, standard size, non-dangerous goods. 90-day dwell measured at the blended annual rate of EUR 33.71/m³/month.

**BG-01 is the warning.** Held 180 days it accrues EUR 6.07 in storage against a fully-loaded contribution of about EUR 5.74 — the storage bill exceeds the margin. Cap its cover at 90 days, and treat the pack redesign in §4.5 as the condition for keeping it in the range.

The aged-inventory surcharge starts at **day 271**, escalating at 365+. The answer is not to model it but to make it unreachable: 90-day cover, not 180.

---

## 8. Open items

| Item | Owner | Why it blocks |
|---|---|---|
| Measured unit dimensions and weights | Supplier + 3PL | Fee tier, freight cost and storage all derive from these |
| Fee preview for WS-01 and BG-01 at real dimensions | Seller Central | EUR 3.74/unit exposure on two SKUs |
| BG-01 nest redesign | Design + supplier | EUR 3.00/unit of freight and storage, and it decides whether the SKU is viable |
| OF-02 net-weight cap accepted in writing | Supplier | EUR 1.30–3.00/unit of fee, on a 3.9 kg cliff |
| GPSR responsible-person contract | Legal | Cannot print the label without it |
| LUCID registration + dual-system licence | Compliance | Cannot ship without it |
| GTIN allocation | Brand | Artwork cannot go to print without it |

---

*All dimensions, weights, fees and storage figures are estimates for planning. Fulfilment and storage rates are as supplied for this build (2% fuel surcharge from 2 Nov 2026; peak window 15 Oct–14 Jan). Verify against Amazon Seller Central and a measured sample before committing to tooling or a purchase order.*
