# Testing, certification & lab plan — five non-electrical SKUs

**Prepared:** 16 December 2026 · **Scope:** WS-01 steel pegboard, WS-02 magnetic tool bars, OF-01 laptop stand, OF-02 gas-spring monitor arm, BG-01 balcony planter · **Market:** Germany (Amazon.de primary, Otto/Kaufland secondary)

**Companion file:** `de_test_matrix.xlsx` — *Test Matrix · Lab Budget · Certificate Verification · Priority Plan*.

**How to read the numbers.** Every cost and lead time is an **estimate** at 2026 price levels, sized from Chinese labs holding CNAS/ILAC-MRA accreditation and from German DAkkS labs where noted. Expect **±30–40%**. These are budgeting ranges for decisions, not quotations. Everything sourced from the existing workspace files is marked `[WS]`.

---

## 0. The short version

1. **Nothing here needs CE, WEEE or battery registration.** All five SKUs sit outside every CE directive. The obligations that actually bind you are **GPSR + REACH + PPWR** (plus German packaging EPR and product liability). An unjustified CE mark is itself an enforcement trigger — see §1.3.
2. **Only two SKUs can hurt someone if they fail silently: BG-01 and OF-02.** BG-01 fails by embrittlement and bracket failure with wet soil above a balcony; OF-02 fails by gas-spring sag, clamp slip, or a pinch point in the spring housing. That is where the money goes first.
3. **The critical path is BG-01's UV test: 45–55 days.** It is the longest lead time in the plan and it cannot be compressed. Book it in week 0 or it delays the launch, not the other way round.
4. **About half the budget is chemical testing, and chemical testing bundles.** One REACH SVHC submission covering all five SKUs' materials costs less than two separate ones. Mechanical and weathering tests do not bundle — those are per-SKU.
5. **A CNAS/ILAC-MRA report from a global lab's China laboratory is accepted by German buyers.** SGS, TÜV, Intertek, BV and QIMA all run accredited China labs. A German DAkkS lab costs 2–3×. Use China for the routine work; pay for Germany only when a specific buyer or a GS application requires it.
6. **Lean launch budget: €10.0k–19.9k for all five SKUs, or €6.5k–12.9k for the first three.** The compliance-only floor is €2.9k–5.0k; full buyer-ready is €12.5k–25.1k, and €20.0k–38.6k with GS marks. See §6.

---

## 1. Regulatory position per SKU

### 1.1 Master applicability table

| SKU | CE | WEEE / ElektroG | Battery / BattG | GPSR | REACH | RoHS | PPWR | Binding burden |
|---|---|---|---|---|---|---|---|---|
| **WS-01** steel pegboard | Not applicable | Not applicable | Not applicable | **Applies** | **Applies** | Not in scope | **Applies** | GPSR file + REACH SVHC + packaging EPR |
| **WS-02** magnetic bars | Not applicable | Not applicable | Not applicable | **Applies** | **Applies** | Not in scope | **Applies** | GPSR + magnetic-field warning + REACH |
| **OF-01** laptop stand | Not applicable | Not applicable | Not applicable | **Applies** | **Applies** | Not in scope | **Applies** | GPSR + REACH + PAH if GS pursued |
| **OF-02** monitor arm | Not applicable | Not applicable | Not applicable | **Applies** | **Applies** | Not in scope | **Applies** | GPSR + load/pinch evidence + REACH |
| **BG-01** planter | Not applicable | Not applicable | Not applicable | **Applies** | **Applies** | Not in scope | **Applies** | GPSR + REACH + UV evidence + PPWR data |

`[WS]` consistent with `germany_compliance_checklist.md` §5–§6 and `de_gpsr_technical_file_template.md` §B.12.

### 1.2 Why CE does not apply — the paragraph to keep in each technical file

All five are passive, non-electrical consumer articles. No LVD (no 50–1000 V AC range), no EMC (no electrical function), no RED (no radio), no Machinery Directive (no drive system, no guarded moving parts), no PPE, no Toy Safety, no MDR, no CPR (not for permanent incorporation into works), no PED. **GPSR (EU) 2023/988** is the only product-safety regulation in scope, and it is satisfied by documentation, not by a mark.

Two SKUs deserve a written note rather than a tick:

- **OF-02 — gas spring.** It is a pre-charged pressure component, not a pressure vessel on the market in its own right. At the volumes and pressures used in monitor arms, the product of pressure and volume stays below the PED Art. 4(3)/Annex II threshold, so no CE under 2014/68/EU. **Get the spring maker's own declaration of the charged pressure and volume and keep the calculation in the file** — this is the one question a technical-minded buyer will ask.
- **WS-01 — wall fixing.** A pegboard is not a construction product under CPR, but the **anchor** you ship with it is a separate article with its own expectations. If the plug carries an **ETA (European Technical Assessment)**, say so on the pack; German trade buyers treat an ETA-marked plug as a quality signal. If it does not, widen the load margin and write the anchor guidance carefully.

### 1.3 The RoHS point — correct the brief

**RoHS 2011/65/EU is not legally in scope for any of these products**, because RoHS applies to electrical and electronic equipment and none of the five is EEE. A supplier who sends you an "RoHS certificate" for a powder-coated steel panel is answering a question you did not ask.

What German buyers and marketplaces actually want when they say "RoHS" is **heavy-metal screening of the coating and plating**. That is a **REACH Annex XVII** question, and the useful artefact is a heavy-metal panel covering:

| Substance | Where it hides in these SKUs | Limit to test against |
|---|---|---|
| Lead (Pb) | Pigments, PVC plugs, brass fittings, recycled PP | REACH Annex XVII entry 63: 0.05% w/w in articles supplied to consumers |
| Cadmium (Cd) | Pigments, plating, stabilisers | Annex XVII entry 23: 0.01% w/w in plastics/coatings |
| Chromium VI (Cr VI) | Passivation on zinc-plated hooks and screws | Annex XVII entry 47: 0.1% w/w in cement/leather — for metal, test as a process control, not a limit |
| Phthalates (DEHP, DBP, BBP, DIBP) | Plasticisers in PVC bags, end caps, grips | Annex XVII entries 51–52: 0.1% w/w in plasticised material |
| PAHs | Rubber/plastic grips and pads (OF-01 silicone, OF-02 covers) | AfPS GS 2019:01 PAK — the German GS criterion, not an EU limit |

Label the output **"heavy metals & restricted substances (RoHS-style)"** so a buyer's procurement form gets the word it expects, and cite REACH as the legal basis. Keep the exact Annex XVII entry numbers and limits as the working reference and **confirm them against the consolidated Annex XVII text at the time of testing** — entries get amended.

### 1.4 PPWR — packaging, applicable since 12 August 2026

**Regulation (EU) 2025/40** applies from 12 August 2026, so it is live for this launch. What bites at launch versus later:

| Obligation | Status for a 2027 launch | What you do |
|---|---|---|
| Heavy metals in packaging — sum of Pb + Cd + Hg + Cr(VI) **≤ 100 mg/kg** | **In force** (carried over from 94/62/EC) | One packaging heavy-metal test per packaging family |
| Packaging minimisation, no unnecessary void space | **In force**; the explicit e-commerce void-space ratio phases in later | Keep the carton to the measured product; fix BG-01's 63 cm carton (see `de_packaging_specs.md` §4.5) |
| Recyclability requirements | Phases in from 2030 | Design for it now — paper-based, no PS loose fill |
| Recycled-content minimums | From 2030 | Ask the converter for recycled-content data now so it is on file |
| Declaration of conformity + EPR registration | In force via national EPR | LUCID + dual-system licence `[WS]` |

Give the packaging supplier a one-page data request: material by weight, recycled content %, heavy-metal declaration, recyclability statement. That single page feeds both the PPWR file and the LUCID volume report.

### 1.5 Forward warning

If any SKU later gains a **USB-C port, an LED, or a battery** — a powered laptop stand, a lit planter, a charging tool bar — **CE (LVD/EMC/RED), RoHS, WEEE/ElektroG and BattG all activate at once**. Budget €500–1,500 and 4–8 weeks for registrations alone. The current portfolio's zero electrical burden is a real advantage; do not give it away with a feature.

---

## 2. What German buyers and marketplaces actually expect

Three different levels of "expected", and they cost very different amounts. Do not confuse them.

| Level | Who asks | What satisfies it | Cost signal |
|---|---|---|---|
| **A — legally required** | Market surveillance (BAuA / Länder), and Amazon's own listing gates | GPSR technical file, EU responsible person, German instructions, REACH SVHC declaration, LUCID number, PPWR packaging data | €0–800 per SKU if you do it yourself |
| **B — routinely requested** | Otto and Kaufland category onboarding, B2B buyers, trade buyers, anyone doing a supplier audit | Dated test reports from an accredited lab for the safety-relevant properties: load, corrosion, UV, gas-spring cycle, PAH | €0.7k–3.5k per SKU |
| **C — differentiator** | Hardware chains, wholesale, and shoppers comparing listings | **GS mark** (TÜV Rheinland, DEKRA, TÜV SÜD, Intertek) or an **LGA/"geprüfte Qualität"** mark; ISO 9001 from the factory | €2k–7k per SKU, 10–16 weeks |

Practical read: **Amazon.de checks the GPSR fields and the LUCID number, not a test report per SKU.** Otto and Kaufland ask for documents during listing approval, and their category managers ask more for load-bearing and office items. A GS mark is not required to list anywhere in this set — it is a conversion and trade-channel asset.

### 2.1 Standards that matter, per SKU

Revisions move; confirm the current edition printed on any report you accept.

| SKU | Test area | Standard / method | Why a German buyer cares |
|---|---|---|---|
| **WS-01** | Corrosion | **ISO 9227** NSS, 96 h (240 h if you claim outdoor/workshop) | A workshop board that blooms rust in one unheated winter is the top 2-star theme `[WS]` |
| | Coating adhesion | **ISO 2409** cross-cut, Gt0–Gt1, flat **and** hole edge | Flaking at hook contact points |
| | Coating thickness | **ISO 2808** / **ISO 2178** (magnetic), 60–120 µm | Predicts corrosion life |
| | Impact / deformation | **ISO 6272-1** falling-weight, or own drop protocol | Panel denting in transit |
| | Steel substrate | **EN 10346** / **EN 10130** + **EN 10204 3.1** mill certificate | Proves the 0.8 mm is a declared grade, not scrap |
| | Anchors | **ETA** for the plug; pull-out to **EAD/ETAG 001** principles in masonry and 12.5 mm plasterboard | Falling-object risk; German buyers ask for pull-out data |
| | Load | Own protocol: 3× rated load, 24 h, permanent set ≤1.0 mm | No ISO exists for wall boards — a reproducible own protocol is defensible |
| | Furniture analogy | **DIN EN 16121** (non-domestic storage — strength/stability) as a reference frame | Lets a lab write a report a buyer recognises |
| **WS-02** | Holding force | **Own protocol** — spring/gauge pull on a 50×50 mm plate, 3–5 positions, per bar per side | No ISO standard exists; the protocol must be written down and repeatable |
| | Magnet grade | Comparative test vs a known **N42** reference + **IEC 60404-8-1** material class + gauss/flux measurement | "Neodymium" that behaves like ferrite `[WS]` |
| | Corrosion | **ISO 9227** 96 h | Housing rust in an unheated garage |
| | Coating adhesion | **ISO 2409** | Paint chipping at magnet edges |
| | Nickel release | **EN 1811** — only if the bar is worn or held for long periods (usually not) | Skin sensitisation; keep it out unless needed |
| | Magnetic field / medical devices | Own stray-field measurement + **pacemaker warning in German** | GPSR warning duty; GS bodies ask for the label text |
| | Air freight | **IATA magnetized-material (UN 2807) threshold check** | A pallet of 18″ neodymium bars can exceed the field limit and needs a shipper's declaration |
| **OF-01** | Strength / durability | **EN 527-2** (office work tables — strength) | The closest recognised benchmark for a load-bearing desk-top surface |
| | Stability | **EN 527-3** (or **EN 12521** for domestic tables) | Tip-over with a 16″ laptop |
| | Wobble | Own protocol: 5 N lateral at top edge, 2.5 kg load, deflection ≤2.0 mm | The number one complaint in the category `[WS]` |
| | Hinge life | Own protocol: 5,000 cycles, torque retention ≥60% | Hinge goes floppy in weeks |
| | Anodising | **ISO 2128** thickness, **ISO 3210** seal quality, **ISO 7599** specification | Anodising quality is what a German buyer inspects first |
| | Corrosion | **ISO 9227** 48–96 h on anodised coupon | Edge corrosion and white bloom |
| | PAH | **AfPS GS 2019:01 PAK** (silicone pads, rubber feet) | Mandatory input for a GS application; buyers ask anyway |
| **OF-02** | Interface | **VESA FDMI MIS-D** (75×75 / 100×100), hole centres ±0.5 mm, ≥5 full threads | VESA plate not lining up `[WS]` |
| | Load / stability analogue | **EN 527-2 / EN 527-3** principles + own static protocol (rated +10%, 1 h) | No dedicated standard for monitor arms; labs write to EN 527 logic |
| | Gas-spring life | Own protocol: 5,000 cycles at rated load, then 24 h and 7-day sag | The defining failure of the category `[WS]` |
| | Risk / pinch points | **EN ISO 12100** as an assessment method (not as a machinery claim) | Finger access to the spring housing is an injury and a liability item |
| | Coating | **ISO 9227** 96 h | Paint chipping at pivot joints |
| | PAH | **AfPS GS 2019:01 PAK** | GS input |
| | Materials | **EN 10204 3.1** for steel; spring maker's datasheet with pressure/volume | Proves the 9 kg rating has a spring behind it |
| **BG-01** | UV — colour | **ISO 4892-2** xenon-arc (or **ISO 4892-3** UVA-340), 1,000 h; ΔE per **ISO 105-J03**; chalking per **ISO 4628-6** | Fades to grey in one season `[WS]` |
| | UV — mechanical | **ISO 179-1** Charpy or **ISO 6603-2** puncture, before vs after ageing; **ISO 4582** for property change | Crumbles in year two |
| | Frost | Own protocol: −10 °C / 24 h + 500 g drop at 30 cm | Winter cracking on a German balcony |
| | Bracket / wind | Own protocol: 10 kg static, 15 kg horizontal pull at the rim on a 60 mm rail | Falling object from height — the worst-case scenario in the set |
| | Material identity | **FTIR / DSC** + HALS declaration + regrind ratio | Regrind-filled resin is the hidden cause of early UV failure |
| | Packaging | PPWR heavy metals + composition; **ISTA 1A** | Breakage and licensing data |
| | Weathering mark | **LGA** (now part of TÜV Rheinland) or TÜV "geprüft" | The mark garden buyers recognise |

**Cross-SKU, every PO:** **ISO 2859-1** AQL sampling, General Inspection Level II, **Critical 0 / Major 2.5 / Minor 4.0** `[WS]`; **ISTA 1A** transit drop (ISTA 3A for OF-02 if you ship it as a parcel over 3 kg with a clamp casting).

---

## 3. Test plan per SKU

**Sample quantity logic:** labs destroy specimens. The count below is *lab specimens + golden reference*, separate from the 2-unit paid sample you keep for the bench inspection in `de_sample_inspection_checklists.md`. Ship them together — one freight, one customs entry.

**Cost note:** the REACH SVHC, salt-spray, coating heavy-metal and PPWR packaging lines below are **allocated shares of one bundled booking**, not per-SKU invoices. Booked separately they cost 1.3–2× more; §6.1 in the workbook shows both the standalone and the bundled figure for each. Landed cost and CM figures come from two revisions of the workspace model (`de_product_shortlist.csv` vs `de_product_specs_qc.xlsx`) — use the spec-sheet revision for pricing decisions.

### 3.1 WS-01 — steel pegboard, 38-piece set
*Retail €44.90 · landed €8.95 · CM 31.2% `[WS]`. Highest revenue, wall-mounted, falling-object exposure.*

**Lab samples: 6 panels + 4 hardware sets + 6 coated coupons.**

| # | Test | Method | Type | Est. cost | Lead time |
|---|---|---|---|---|---|
| 1 | Coating adhesion | ISO 2409, flat + hole edge | Lab | €90–180 | 7–10 d |
| 2 | Corrosion | ISO 9227 NSS 96 h, scribed | Lab (shared batch) | €150–300 | 10–14 d |
| 3 | Static load | Hook 10 kg/24 h + joint at 3× rated | Lab, witnessed | €250–500 | 5–7 d |
| 4 | Anchor pull-out | Masonry + 12.5 mm plasterboard | Lab | €350–700 | 10–14 d |
| 5 | REACH SVHC screening | 250+ list, coating/plug/bag/hook plating | Lab | €350–700 | 7–10 d |
| 6 | Heavy metals (RoHS-style) | Pb, Cd, Cr(VI) in coating | Lab | €150–300 | 5–7 d |
| 7 | Coating thickness | ISO 2808, 5 points/face | In-house, lab confirms | €40–90 | 1 d |
| 8 | Transit drop | ISTA 1A, 10 drops @76 cm | Lab | €250–450 | 3–5 d |
| 9 | Pre-shipment inspection | ISO 2859-1, GII, C0/M2.5/m4.0 | Inspection body | €250–400/day | 3–5 d |
| 10 | Claim audit | Printed load ≤80% of measured minimum | Desk check | €0 | same day |

**Phase 1 total: €1,690–3,155. Lean subset €1,440–2,705** — the lean plan defers only the transit drop. Also deferred: GS mark (not a natural category for wall boards; €2.5k–5k if a trade buyer demands it).

### 3.2 WS-02 — magnetic tool bar set
*Retail €24.90 (5-bar hero) · CM ~17.8% `[WS]`. Thinnest margin — test the claims, not the marketing.*

**Lab samples: 8 sets + 3 sectioned bars + 6 coupons.**

| # | Test | Method | Type | Est. cost | Lead time |
|---|---|---|---|---|---|
| 1 | Holding force | Own protocol, per bar per side, 3–5 positions | In-house screen → lab confirm | €200–450 | 5–7 d |
| 2 | Magnet grade | Comparative vs N42 reference + flux measurement | Lab | €150–350 | 5–7 d |
| 3 | Corrosion | ISO 9227 96 h | Lab (shared batch) | €150–300 | 10–14 d |
| 4 | Coating adhesion | ISO 2409 | Lab | €90–180 | 7–10 d |
| 5 | REACH SVHC + Ni in plating | 250+ list | Lab | €350–650 | 7–10 d |
| 6 | End-cap drop | 1 m onto concrete, 5× per end | In-house | €0 | 1 d |
| 7 | Material / wall thickness | Micrometer + XRF alloy ID | In-house + XRF | €80–200 | 5 d |
| 8 | Stray field + warning text | Own measurement + German label review | In-house/lab | €100–250 | 3 d |
| 9 | Air-freight magnet check | UN 2807 threshold, forwarder declaration | Forwarder | €0–150 | 2 d |
| 10 | Transit drop | ISTA 1A | Lab | €200–400 | 3–5 d |
| 11 | Pre-shipment inspection | ISO 2859-1 AQL | Inspection body | €250–400/day | 3–5 d |

**Phase 1 total: €1,420–3,005. Lean subset €1,140–2,255** — defers XRF alloy ID, the air-freight magnet check, ISTA (single-wall B flute, low risk) and PAH (no skin-contact plastic). **GS is not expected for this category — do not buy one.**

### 3.3 OF-01 — aluminium laptop stand
*Retail €27.90 · landed €3.57 · strong CM `[WS]`. High volume, cheap tests, high return on testing.*

**Lab samples: 5 units + 6 anodised coupons + 3 silicone pad sets.**

| # | Test | Method | Type | Est. cost | Lead time |
|---|---|---|---|---|---|
| 1 | Strength / durability | EN 527-2 | Lab | €700–1,400 | 15–20 d |
| 2 | Stability | EN 527-3 / EN 12521 | Lab | €350–700 | 10–15 d |
| 3 | Hinge cycle + torque retention | 5,000 cycles, own protocol | Lab | €600–1,200 | 15–25 d |
| 4 | Wobble at max height | Own protocol, 5 N lateral, 2.5 kg | Lab/in-house | €120–280 | 3–5 d |
| 5 | Anodising | ISO 2128 thickness + ISO 3210 seal | Lab | €180–350 | 10–14 d |
| 6 | Corrosion | ISO 9227 96 h (anodised) | Lab (shared batch) | €150–300 | 10–14 d |
| 7 | PAH | AfPS GS 2019:01 PAK on pads/feet | Lab | €180–350 | 7–10 d |
| 8 | REACH SVHC | 250+ list, alloy/anodising/pads | Lab | €350–650 | 7–10 d |
| 9 | Pad hardness + adhesion | Shore A + 24 h load at 35 °C | In-house | €0–120 | 2 d |
| 10 | Transit drop | ISTA 1A | Lab | €200–400 | 3–5 d |
| 11 | Pre-shipment inspection | ISO 2859-1 AQL | Inspection body | €250–400/day | 3–5 d |

**Phase 1 total: €2,930–5,825. Lean subset €2,380–4,725** — defers EN 527-3, ISTA and the pad durometer, since the own wobble protocol covers stability in practice. Phase 2 option: **GS mark, €3,500–6,500, 10–14 weeks** — the best GS candidate in the set (office/ergonomics category, visible mark, conversion-sensitive).

### 3.4 OF-02 — gas-spring monitor arm
*Retail €32.90 at ~6% CM, needs ≥€39.90 `[WS]`. Highest technical uncertainty, highest injury consequence, weakest margin.*

**Lab samples: 4 units + 6 coupons + 3 plastic parts for PAH.**

| # | Test | Method | Type | Est. cost | Lead time |
|---|---|---|---|---|---|
| 1 | Gas-spring sag | 90% load, 24 h and 7 d, mid-height | Lab | €250–450 | 10 d |
| 2 | Gas-spring cycle life | 5,000 cycles @ rated load, then re-test sag | Lab rig | €900–2,000 | 20–25 d |
| 3 | Static load + clamp slip | Rated +10% for 1 h; 20 N at full extension | Lab | €300–600 | 7–10 d |
| 4 | Pinch / sharp-edge assessment | EN ISO 12100 method | Lab/consultant | €250–600 | 5–7 d |
| 5 | Clamp range + jaw deformation | 10/40/90 mm timber, spec torque | In-house + lab | €100–250 | 3 d |
| 6 | VESA fit | VESA FDMI MIS-D, gauge plates, thread engagement | In-house | €0–120 | 1 d |
| 7 | Tilt/swivel retention | 100 cycles, torque ≥80% | Lab/in-house | €150–350 | 7 d |
| 8 | Corrosion | ISO 9227 96 h | Lab (shared batch) | €150–300 | 10–14 d |
| 9 | PAH | AfPS GS 2019:01 PAK on covers/pads | Lab | €180–350 | 7–10 d |
| 10 | REACH SVHC | 250+ list | Lab | €350–650 | 7–10 d |
| 11 | Transit drop | ISTA 3A (heavier, casting) | Lab | €600–1,200 | 5–7 d |
| 12 | Pre-shipment inspection | ISO 2859-1 AQL | Inspection body | €250–400/day | 3–5 d |

**Phase 1 total: €3,330–6,945. Lean subset €2,450–5,025** — defers PAH, the clamp-range bench work, VESA gauge plates and ISTA 3A. Phase 2 option: **GS/TÜV tested, €4,000–7,000, 12–16 weeks** — valuable for a load-bearing desk mount, but at a 6% CM it is a year-2 decision, not a launch one.

### 3.5 BG-01 — balcony railing planter set
*Retail €39.90 · landed €5.24 · CM 26.7% `[WS]`. Healthiest margin, worst failure mode, longest lead time.*

**Lab samples: 7 planters (2 UV-aged to destruction, 2 frost, 2 chemical, 1 golden) + 12 UV coupons.**

| # | Test | Method | Type | Est. cost | Lead time |
|---|---|---|---|---|---|
| 1 | **UV — colour** | ISO 4892-2 xenon, 1,000 h; ΔE per ISO 105-J03 | Lab | €1,200–2,400 | **45–55 d** |
| 2 | UV — impact retention | ISO 179-1 / ISO 6603-2 before vs after | Lab (same run) | €300–600 | with #1 |
| 3 | Frost / cold impact | −10 °C/24 h + 500 g drop | Lab or in-house | €150–350 | 5–7 d |
| 4 | Bracket + wind | 10 kg static, 15 kg pull on 60 mm rail | Lab | €250–500 | 5–7 d |
| 5 | Reservoir / drain / leak | Own protocol, 24 h | In-house | €0 | 2 d |
| 6 | REACH SVHC + heavy metals | Pigments and stabilisers | Lab | €400–750 | 7–10 d |
| 7 | Resin identity | FTIR/DSC + HALS and regrind declaration | Lab | €250–500 | 7–10 d |
| 8 | PPWR packaging | Composition + Pb/Cd/Hg/Cr(VI) ≤100 mg/kg | Lab | €200–450 | 7–10 d |
| 9 | Colour match | ΔE ≤1.5 vs master, D65 | In-house | €0–100 | 1 d |
| 10 | Transit drop | ISTA 1A, nested sets | Lab | €250–450 | 3–5 d |
| 11 | Pre-shipment inspection | ISO 2859-1 AQL | Inspection body | €250–400/day | 3–5 d |

**Phase 1 total: €3,100–6,200. Lean subset €2,600–5,150** — defers resin ID, ISTA and colour matching. The UV test alone is 40–45% of it and takes seven weeks. **Run UV before the production PO, not after** — a fail here means changing resin and colour, which invalidates everything downstream.

### 3.6 Run-order note

Book in this sequence so lead times overlap instead of stacking:

1. **Week 0** — BG-01 UV (7 weeks). Everything else fits inside its shadow.
2. **Week 0** — one combined REACH SVHC + heavy-metal submission for all five SKUs' materials (single booking, single report set).
3. **Week 1** — shared ISO 9227 batch: 6 coupons covering WS-01, WS-02, OF-02 plus anodised OF-01.
4. **Week 1–2** — OF-02 gas-spring cycle (3 weeks) and OF-01 hinge cycle (3 weeks) in parallel.
5. **Week 2–3** — load/anchor/static tests; in-house bench work runs concurrently.
6. **Week 3–4** — ISTA drops per carton family.
7. **Before shipment** — PSI at origin, never at the port.

---

## 4. Verifying supplier certificates

Suppliers send PDFs. Most are real documents applied to the wrong product. This sequence catches that in about twenty minutes per SKU.

### 4.1 The seven checks

| # | Check | How to do it | Fails if |
|---|---|---|---|
| 1 | **Classify the document** | Test report? Certificate? Self-declaration? Only an **accredited-lab test report** is evidence. A "certificate of compliance" from a consultancy or a trading company is a letter, not data | The word "certificate" appears with no test data |
| 2 | **Scope match — product** | Report's product description, model, material, colour and dimensions vs your PO spec. **A colour or resin change invalidates a UV report; a different factory invalidates everything** | Description is generic ("plastic planter") or the model differs |
| 3 | **Scope match — standard** | Standard number **and revision**, plus the test conditions (hours, cycles, load, concentration). "Salt spray tested" with no hours is not a result | No hours, no cycles, no load, no concentration |
| 4 | **Accreditation** | CNAS / DAkkS / UKAS certificate number on the report; **check the accreditation scope covers that specific standard**. ILAC-MRA mark means it travels to the EU; CMA alone is a domestic Chinese mark and weaker for this purpose | No accreditation number, or a number that does not list the standard |
| 5 | **Report number, date, pagination** | Number, issue date, page x of y, signature and stamp. Reports older than 24 months need a written no-change declaration | Missing pages, or "page 1" only |
| 6 | **Verify with the lab, not the supplier** | Email the lab's published customer-service address: "Did you issue report <no.> for <company>, on <product>, and does your accreditation cover <standard>?" Most majors also run an online report-authenticity lookup. One email resolves most doubts | Supplier discourages you from contacting the lab |
| 7 | **Sample provenance** | Reports should state sample source and receipt date. "Sample supplied by client" means the report proves what *that* sample did — it does not prove production | No sample description, no photos, no receipt date |

### 4.2 Red flags, and what each usually means

| Red flag | What it usually means | Action |
|---|---|---|
| CE mark or CE "certificate" on a non-CE product | Decorative document, or the supplier does not know the rules | **Stop.** Treat all their documents as unverified |
| Report named for your product but photographed as a different one | Copy-pasted from another customer | Reject, request the correct report |
| Lab address = factory address, or lab is the factory's affiliate | In-house test presented as third-party | Accept only as internal QC, not as buyer evidence |
| Accreditation number absent, or scope excludes UV/cycle tests | Common for UV and gas-spring work | Re-test at an accredited lab |
| Same report number across several SKUs | Report laundering | Reject all of them |
| Results say "Pass" with no numeric data | No test was actually reported | Request the full data table |
| Conclusion page present, data pages missing | Selectively edited PDF | Request the complete file; check PDF metadata/author |
| Report date before the tooling or the colour change | Testing predates the product you are buying | Re-test on current production |
| "GS certificate" with no factory inspection and no annual surveillance | GS requires ongoing factory control — a one-off certificate is not GS | Verify the certificate number with the issuing body |
| ISO 9001 offered as product evidence | Management system ≠ product test | Accept as a factory signal only |
| Supplier refuses lab contact, or rushes you | The report is not theirs to show | Walk away from the SKU |
| GS/CE logos used in listing images without a valid document | Platform takedown and UWG exposure | Remove from artwork |

**Acceptance rule:** right product **and** right standard **and** right lab. If any one is missing, you have no report — regardless of how official the PDF looks.

---

## 5. Test report checklist

Tick every line before a report enters the technical file. Anything unticked is a gap you must either close or write a compensating control for.

| Field | What to confirm |
|---|---|
| Laboratory | Legal name, address, country; accreditation body + number |
| Accreditation scope | The specific standard is listed in the scope, not just the lab's general competence |
| Report number | Present on every page, consistent, resolvable with the lab |
| Issue date | Within 24 months, or a signed no-change declaration attached |
| Applicant / client | The factory or your entity — not an unrelated trading company |
| Sample description | Product, model, material, colour, dimensions, batch/lot, photos |
| Sample receipt date | Present; must fit the production timeline |
| Standard + revision | Number and year; state if a superseded revision was used and why it is still valid |
| Test conditions | Temperature, humidity, NaCl concentration, pH, hours, cycles, load, pull angle |
| Specimen count | Stated; consistent with the claimed statistical basis |
| Results | Numeric values per specimen, not only a verdict |
| Pass/fail criteria | Stated **before** the results, ideally the buyer's or a published limit |
| Deviations / remarks | Any departure from the standard must be declared |
| Photographs | Before/after, failure modes, measurement in frame |
| Signature + stamp | Named signatory, lab stamp, page x of y |
| Traceability back to your PO | Report number written into the PO and the technical file annex `[WS]` |

**Report-level red flags:** no test conditions · no specimen count · criteria invented after the fact · "representative sample" with no factory named · results table replaced by a photo of a screen · a report that answers a different question than the one you asked (an RoHS report when you needed REACH SVHC) · a lab that will not confirm its own report.

**One rule that saves everything:** the report number goes into the purchase order and the technical-file annex the day you receive it. Six months later, that line is the difference between a defensible file and a folder of orphaned PDFs.

---

## 6. Budget summary and priority order for a lean launch

### 6.1 Three spending tiers

All figures **estimates**, €, 2026, Chinese accredited labs; add 2–3× for German DAkkS labs.

| Tier | What it buys | WS-01 | WS-02 | OF-01 | OF-02 | BG-01 | **Total** |
|---|---|---|---|---|---|---|---|
| **A — Compliance minimum** | REACH SVHC, heavy metals, PPWR packaging, one PSI. No mechanical, no UV | 650–1,150 | 500–850 | 500–850 | 500–850 | 700–1,300 | **€2,850–5,000** |
| **B — Lean launch (recommended)** | Tier A + every safety-critical mechanical test + BG-01 UV + the shared salt-spray batch | 1,440–2,705 | 1,140–2,255 | 2,380–4,725 | 2,450–5,025 | 2,600–5,150 | **€10,010–19,860** |
| **C — Full buyer-ready** | Every phase-1 test in §3 | 1,690–3,155 | 1,420–3,005 | 2,930–5,825 | 3,330–6,945 | 3,100–6,200 | **€12,470–25,130** |
| **C+ — with GS marks** | Tier C + GS on OF-01 (€3.5–6.5k) + GS on OF-02 (€4–7k) | — | — | — | — | — | **€19,970–38,630** |

**Tier B is the recommendation.** It buys every test that protects a person, and defers the marks that only protect conversion.

### 6.2 Lean-launch subset — first three SKUs

If the launch is staged, run **BG-01 + WS-01 + OF-02** first: **€6,490–12,880** (mid ≈ €9.7k) — the two SKUs that can hurt someone plus the revenue anchor. Add OF-01 and WS-02 when the first sell-through numbers land.

### 6.3 Test cost per unit at planned launch volume

Testing is a fixed cost; the per-unit number is what tells you whether the SKU can carry it.

| SKU | Planned year-1 units | Tier B midpoint | **Test cost / unit** | % of landed cost | Read |
|---|---|---|---|---|---|
| WS-01 | 500 | €2,072 | **€4.14** | 46% | Acceptable — and only because the spend amortises over years 2–3 |
| WS-02 | 500 | €1,697 | **€3.39** | 150% | The clearest case for bundling and for keeping this SKU small |
| OF-01 | 800 | €3,552 | **€4.44** | 124% | Best absolute ROI — the tests are cheap for the category, so volume fixes the ratio |
| OF-02 | 300 | €3,737 | **€12.46** | 137% | Testing alone argues for holding or re-pricing this SKU |
| BG-01 | 600 | €3,875 | **€6.46** | 123% | UV is unavoidable on a balcony product, so volume is the only fix |

**Read this honestly: at 300–800 units, testing costs roughly 0.5–1.5× the landed cost of a unit.** That is not a reason to skip it — it is a reason to (a) bundle the chemical work, (b) run the tests once and amortise over 2–3 years, and (c) not launch five SKUs at 300 units each. At 2,000 units the same spend is €1–2 per unit.

### 6.4 Priority order — and why

| Rank | SKU | Why this position | Phase-1 spend | Hard gate before PO |
|---|---|---|---|---|
| **1** | **BG-01** | 45–55 day UV lead time makes it the critical path. Healthiest margin (26.7%). Worst consequence: embrittled bracket + wet soil above a balcony = falling object | €2,600–5,150 | UV ΔE ≤3.0 **and** ≥70% impact retention. Fail = change resin, restart the clock |
| **2** | **OF-02** | Highest injury consequence (monitor drop, clamp slip, pinch in the spring housing) and the least verifiable claim (a 9 kg rating with no named spring). Weakest margin — which is exactly why a cheap fail is valuable | €2,450–5,025 | 5,000 cycles then sag ≤5 mm at 24 h; named spring maker with a datasheet. Fail = drop the SKU, not the test |
| **3** | **WS-01** | Biggest revenue and a wall-mounted falling hazard, but the tests are cheap and the failure modes are well understood. Best credibility per euro | €1,440–2,705 | Anchor pull-out data + ISO 9227 pass + zero critical AQL defects |
| **4** | **OF-01** | High volume, low unit cost, cheap tests, and the hinge result decides the whole spec. Low urgency, high return | €2,380–4,725 | Hinge ≥60% torque at 5,000 cycles; EN 527-2 pass |
| **5** | **WS-02** | Lowest margin; failure modes are mostly commercial (claim accuracy) rather than physical. The 80% claim rule does most of the work | €1,140–2,255 | Measured pull force ≥ design target so the printed claim sits at ≤80%; otherwise reprint the box |

### 6.5 What to skip at launch, deliberately

| Skip | Why it is defensible | Revisit when |
|---|---|---|
| GS mark on any SKU | €2k–7k per SKU, 10–16 weeks, not required to list anywhere in this set | A trade buyer, hardware chain, or Otto onboarding asks — or OF-01 sells consistently |
| LGA / TÜV weather mark on BG-01 | The ISO 4892 report already answers the buyer's question | A garden-centre channel opens |
| ISO 4892 at 2,000 h | 1,000 h matches the German selling season and the buyer's expectation | A 3-season durability claim is made |
| 5,000-cycle testing on WS-02 / WS-01 hooks | No cycle claim is made in the listing | A "10,000× tested" claim appears |
| German DAkkS lab for routine chemical work | CNAS + ILAC-MRA is accepted; identical method, one-third the price | A specific buyer contract names a German lab |
| Full 250+ SVHC list per material per SKU | One bundled submission covers all five SKUs' materials | A material or supplier changes |

### 6.6 The one-page launch test calendar

| When | Action | Output |
|---|---|---|
| Week 0 | Book BG-01 UV (1,000 h) + bundled REACH SVHC package for all 5 SKUs | 2 lab POs |
| Week 0 | Send the packaging data request to the carton supplier | PPWR + LUCID inputs |
| Week 1 | Book shared ISO 9227 batch (6 coupons); ship all lab samples in one consignment | 1 lab PO |
| Week 1 | Book OF-02 gas-spring cycle and OF-01 hinge cycle | 2 lab POs |
| Week 2 | In-house bench: pull force, wobble, thickness, drain/leak, end-cap drops | Signed bench sheets |
| Week 4 | ISO 2859-1 PSI booked for the production date | Inspection PO |
| Week 6 | UV report lands → go/no-go on BG-01 resin and colour | Decision memo |
| Week 7 | All lab reports in → technical file annex updated per SKU | 5 files closed |
| Before shipment | PSI at origin; report numbers written into the PO | Release note |

---

## Appendix A — what to send the lab

Ship one consignment, labelled per SKU, with a covering sheet. Labs charge for ambiguity in re-test fees.

- **Chemical:** 20–50 g per homogeneous material, in a sealed bag labelled with material and colour. Coatings: send a coated panel, not scraped powder. Plastics: one full part.
- **Corrosion / adhesion:** flat coupons **with the same coating process as production**, plus one production part with edges and holes intact. A polished coupon proves nothing.
- **UV:** 12 specimens minimum at production colour and resin, plus 3 unaged controls from the same batch. **State the colour code and the resin batch** — this is where reports get invalidated later.
- **Mechanical:** production units, not hand-built samples. Include the hardware that ships with them.
- **Paperwork:** PO number, SKU, colour code, resin/steel grade, intended claim (so the lab writes criteria you can actually print), and the German market as the destination.

## Appendix B — estimate basis

- Cost ranges: Chinese CNAS/ILAC-MRA labs (SGS, TÜV, Intertek, BV, QIMA, CTI-class) at 2026 price levels, cross-checked against German DAkkS labs at 2–3× for the same scope.
- Lead times: calendar days including report issue, excluding sample freight (5–8 days China→lab door) and excluding queue at peak season (Chinese New Year adds 2–3 weeks).
- UV: 1,000 h = 42 days of continuous rig time plus setup and reporting.
- Excluded from every figure: sample purchase cost, freight, customs, re-test fees after a fail, and your own time.
- MOQ and price context: `de_product_shortlist.csv` and `de_product_specs_qc.xlsx` `[WS]`.

## Appendix C — workspace sources used

| File | What it contributed |
|---|---|
| `de_product_specs_qc.xlsx` | Purchase specs, accept/reject gates, printable claims, retail/landed/CM per SKU |
| `de_sample_inspection_checklists.md` | Bench protocols, sample quantities, AQL scheme, destructive tests |
| `de_gpsr_technical_file_template.md` | Per-SKU hazard focus, CE non-applicability reasoning, evidence register |
| `germany_compliance_checklist.md` | CE/WEEE/BattG applicability, LUCID, liability, market surveillance (MÜG) |
| `de_packaging_specs.md` | Carton dimensions, FBA limits, GPSR/LUCID label fields |
| `de_product_shortlist.csv` | Landed cost, retail, MOQ per SKU |

*Working document, not legal advice. Have a German lawyer confirm the risk-assessment wording and the CE non-applicability paragraph once, then reuse the reviewed structure across all five SKUs.*
