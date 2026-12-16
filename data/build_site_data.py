#!/usr/bin/env python3
"""Generate assets/data.js for the visual research website from SQLite + curated summaries."""
import json, os, sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "germany_research.db")

con = sqlite3.connect(DB); con.row_factory = sqlite3.Row
cur = con.cursor()

def rows(sql):
    return [dict(r) for r in cur.execute(sql).fetchall()]

data = {
  "meta": {
    "title": "Germany Product Research",
    "subtitle": "How to make money selling products in Germany — 26 Accio tasks, verified market data, sourcing, finance, compliance and launch plan.",
    "date": "16 December 2026",
    "repo": "https://github.com/jojomojo786/accio-germany-product-research",
    "artifacts": cur.execute("SELECT COUNT(*) FROM artifacts").fetchone()[0],
    "screenshots": cur.execute("SELECT COUNT(*) FROM screenshots").fetchone()[0],
    "tasks": cur.execute("SELECT COUNT(*) FROM accio_tasks").fetchone()[0],
    "suppliers": cur.execute("SELECT COUNT(*) FROM suppliers").fetchone()[0] + cur.execute("SELECT COUNT(*) FROM deep_suppliers").fetchone()[0]
  },
  "stats": [
    {"value": "€92.3bn", "label": "German online revenue 2025", "sub": "+3.9% YoY · HDE Online-Monitor 2026"},
    {"value": "56.7%", "label": "Marketplace share", "sub": "+5.9% growth — faster than overall market"},
    {"value": "4.4–4.7★", "label": "Median top-12 ratings", "sub": "The \"under 4.2★\" premise is falsified"},
    {"value": "2 SKUs", "label": "Final call: CONDITIONAL GO", "sub": "D 5-bar magnetic set + C 34\"/10 kg monitor arm"}
  ],
  "decision": {
    "verdict": "CONDITIONAL GO",
    "verdictSub": "Two SKUs, MOQ only — €15,000 equity + €10–15k committed-undrawn facility, overhead capped at €450/month.",
    "skus": [
      {
        "code": "D", "name": "HALTWERK 5-bar magnetic tool set", "short": "5-piece magnetic tool bar set (20/30/46 cm)",
        "retail": 27.90, "landed": 3.36, "cm_500": 28.8, "cm_1000": 32.6, "cm_headline": 40.3, "score": 4.60,
        "supplier": "Xiamen Kings Magnet (primary)", "verdict": "GO",
        "why": "Wide margin headroom, simple non-electrical product, 5 bars beats the 3-bar incumbent bundle at the same shelf price.",
        "risks": "N42 certificate & pull-force test; set weight 1.35 kg sits close to the 1.4 kg small-parcel limit."
      },
      {
        "code": "C", "name": "HALTWERK heavy-duty gas-spring monitor arm", "short": "Single arm, re-scoped to 34\"/10 kg, VESA 75/100",
        "retail": 54.90, "landed": 11.61, "cm_500": 18.6, "cm_1000": 21.2, "cm_headline": 32.2, "score": 4.47,
        "supplier": "Ningbo Master Electric (primary)", "verdict": "CONDITIONAL GO",
        "why": "Higher ticket, less crowded than laptop stands; only viable at the 1,000-unit price (~€8% off) or shipped together with D.",
        "risks": "Must name the gas-spring maker + datasheet; 5,000-cycle sag test; weight ≤3.9 kg to stay in the standard-parcel tier."
      }
    ],
    "killed": ["OF-02 monitor arm", "OF-01 laptop stand", "3-bar WS-02", "Dual arm (A)", "360° laptop stand (B)", "4-panel pegboard (E)"],
    "conditions": [
      "Supplier due diligence passes: bank beneficiary matches licence, Trade Assurance accepted, gas-spring maker named.",
      "Samples pass the 80% claim rule: D pull force 10/15/22.5 kg measured for 8/12/18 kg printed; C holds 12.5 kg for 24 h for the 10 kg claim.",
      "Gate 1 (W7–8): signed PI at D ≤ €3.80/unit and C ≤ €12.50/unit (C otherwise drops to a single-SKU launch on D).",
      "Tier B testing budget approved (€2,580–4,960 for D + C) and passed.",
      "Working-capital facility €10–15k arranged and overhead capped at €450/month."
    ],
    "conflicts": [
      {"title": "Capital: €15k vs ~€50k", "body": "Task 6 (accrual) says €15k is enough with a ~€4,300 cash trough. Task 14 (cash-basis inventory) says fixed commitments of €17,600 exceed the €15k cheque before stock; the full commercial plan (4,160 units) needs ~€50k. Task 17 rules Task 14 governs treasury — Task 6 survives only as a profitability statement."},
      {"title": "Advertising curve understated", "body": "The €21,380 contribution figure runs advertising at 70% of plan. At full rates the same 4,160 units contribute €13,431 — below the fixed-cost base. A €7,900 swing (from +€3,800 to −€4,200 EBITDA). Re-run before the capital decision."},
      {"title": "CM basis gap (~11–13 pts)", "body": "Task 18 fully-loaded margins (D 28.8–32.6%, C 18.6–21.2%) are lower than Task 13 headlines (40.3%, 32.2%). The gap equals ~11–13 points of ACOS headroom and must be resolved before the first bid is loaded."}
    ]
  },
  "portfolio": [
    {"id": "WS-01", "name": "Steel pegboard tool board, 38-pc", "type": "Original SKU", "score": 3.40, "verdict": "Conditional", "retail": 44.90, "landed": 9.23, "cm": 31.2, "reason": "Demand −18.9% over 90 days; enters M4–5 on a landed-cost gate."},
    {"id": "WS-02", "name": "Magnetic tool bars, 3-pc", "type": "Original SKU", "score": 3.35, "verdict": "Conditional", "retail": 29.90, "landed": 7.07, "cm": 18.0, "reason": "Margin ~18% at €24.90; competitors sell 5–6 bars for the same price. Replaced by D (5-bar set)."},
    {"id": "OF-01", "name": "Aluminium laptop stand", "type": "Original SKU", "score": 2.35, "verdict": "No-go", "retail": 34.90, "landed": 3.57, "cm": 21.3, "reason": "Price 1.66× the top-10 average (€16.03); 4,051-review moat; niche avg 4.59★."},
    {"id": "OF-02", "name": "Single gas-spring monitor arm 17–32\"", "type": "Original SKU", "score": 0, "verdict": "Kill", "retail": 69.90, "landed": 9.84, "cm": 2.9, "reason": "2.9% CM at €32.90; identical suptek MD01A at €18.63 (4.4★, 1,578 reviews); 11,031-review moat."},
    {"id": "BG-01", "name": "Balcony railing planter set, 3×60 cm", "type": "Original SKU", "score": 2.50, "verdict": "Conditional", "retail": 39.90, "landed": 5.24, "cm": 26.7, "reason": "April peak is 17.5× weakest month; order in November for February launch."},
    {"id": "D", "name": "5-bar magnetic tool set (20/30/46 cm)", "type": "Alternative", "score": 4.60, "verdict": "GO", "retail": 27.90, "landed": 3.36, "cm": 28.8, "reason": "Fully-loaded CM 28.8% @500 / 32.6% @1,000. Top alternative; still ~22% if goods cost doubles."},
    {"id": "C", "name": "Heavy-duty gas-spring arm 34\"/10 kg", "type": "Alternative", "score": 4.47, "verdict": "Conditional GO", "retail": 54.90, "landed": 11.61, "cm": 18.6, "reason": "Fully-loaded CM 18.6% @500 / 21.2% @1,000. Needs 1,000-unit price or bundling with D."},
    {"id": "E", "name": "4-panel modular pegboard/tool wall", "type": "Alternative", "score": 3.20, "verdict": "Thin", "retail": 54.90, "landed": 17.87, "cm": 20.6, "reason": "Landed €17.87 exceeds the €14 ceiling; CM 20.6% — thin."},
    {"id": "A", "name": "Dual gas-spring monitor arm 17–32\"", "type": "Alternative", "score": 3.35, "verdict": "No-go", "retail": 49.90, "landed": 14.96, "cm": 19.0, "reason": "Cheapest credible dual arm lands at €14.96; CM 19.0%; reaching 25% needs €57.11 retail."},
    {"id": "B", "name": "Laptop stand with 360° rotating base", "type": "Alternative", "score": 2.90, "verdict": "Thin", "retail": 29.90, "landed": 7.77, "cm": 23.1, "reason": "€6 landed ceiling unreachable at listed prices (cheapest €5.92 FOB ≈ €7.77 landed); same price gap as OF-01."}
  ],
  "ratings": rows("SELECT niche, search_query, median_rating, results_below_4_2, top_results_checked, min_price_eur, max_price_eur, search_result_count_note FROM amazon_verification ORDER BY median_rating DESC, niche"),
  "priceBands": [
    {"sku": "WS-01", "name": "Steel pegboard 38-pc", "planned": 44.90, "avg": 40.92, "min": 24.35, "max": 85.61, "note": "Avg €40.92 · top-5 clicked at 4.5★ · demand −18.9%/90d"},
    {"sku": "WS-02", "name": "Magnetic tool bars 3-pc", "planned": 29.90, "avg": 26.66, "min": 15.66, "max": 61.22, "note": "Competitors bundle 5–6 bars for €22–31"},
    {"sku": "OF-01", "name": "Aluminium laptop stand", "planned": 34.90, "avg": 16.80, "min": 7.02, "max": 33.81, "note": "Only Lamicall holds €33.81 with 360° rotation"},
    {"sku": "OF-02", "name": "Gas-spring monitor arm", "planned": 69.90, "avg": 23.24, "min": 18.39, "max": 31.09, "note": "Same model as suptek MD01A at €18.63 (4.4★, 1,578 reviews)"},
    {"sku": "BG-01", "name": "Balcony railing planter", "planned": 39.90, "avg": 31.27, "min": 22.87, "max": 38.71, "note": "April peak 17.5× weakest month · 60.6% of volume in 13 weeks"}
  ],
  "correctedPrices": [
    {"sku": "OF-02", "old": 69.90, "new": "€29.90–32.90 or switch product", "why": "3.75× the identical suptek listing at €18.63"},
    {"sku": "OF-01", "old": 34.90, "new": "€24.90–27.90 or add 360° feature", "why": "Above the whole €6.84–33.81 band"},
    {"sku": "WS-02", "old": 29.90, "new": "€24.90 or upgrade to 5 bars", "why": "Competitors give 5–6 bars for €22–31"},
    {"sku": "D (new)", "old": None, "new": "€27.90", "why": "5-bar set, CM 28.8–32.6% fully loaded"},
    {"sku": "C (new)", "old": None, "new": "€54.90", "why": "34\"/10 kg arm, CM 18.6–21.2% fully loaded"}
  ],
  "channels": [
    {"name": "Amazon.de", "visits": 423.4, "fee": "€39/mo Professional", "note": "Launch channel · 70–80% of volume"},
    {"name": "Otto", "visits": 56.4, "fee": "€99.90/mo", "note": "€7.5bn GMV · 12.6m active customers · no own fulfilment"},
    {"name": "Kaufland", "visits": 31.9, "fee": "from €39.95/mo", "note": "GMV +11.9% FY2025 · international +124%"}
  ],
  "finance": {
    "scenarios": [
      {"name": "Downside", "units": 3906, "gross": 132023, "contribution": 22991, "ebitda": 5391, "tax": 1606, "net": 3784},
      {"name": "Base", "units": 5580, "gross": 194463, "contribution": 40608, "ebitda": 23008, "tax": 6856, "net": 16152},
      {"name": "Upside", "units": 6975, "gross": 243079, "contribution": 55720, "ebitda": 38120, "tax": 11360, "net": 26760}
    ],
    "sensitivity": [
      {"shock": "Advertising +8 pts", "impact": -13073, "perUnit": -2.34},
      {"shock": "Price −10%", "impact": -11096, "perUnit": None},
      {"shock": "Unit cost +20%", "impact": -6600, "perUnit": None},
      {"shock": "Returns to 12%", "impact": -5239, "perUnit": None},
      {"shock": "FBA fees +15%", "impact": -4589, "perUnit": None},
      {"shock": "FX ±10%", "impact": 3300, "perUnit": None}
    ],
    "dc": [
      {"sku": "D — Xiamen Kings", "cm500": 28.8, "cm1000": 32.6, "headline": 40.3, "read": "GO — still ~22% if goods cost doubles; risk is N42 grade"},
      {"sku": "D — U Polemag", "cm500": 13.0, "cm1000": 17.4, "headline": 26.2, "read": "Fallback only if price cut ~30%"},
      {"sku": "C — Master Electric", "cm500": 18.6, "cm1000": 21.2, "headline": 32.2, "read": "Conditional GO — 1,000-unit tier, ~8% off, or ship with D"},
      {"sku": "C — Renqiu Micron", "cm500": 16.7, "cm1000": 19.4, "headline": 30.5, "read": "Backup only (listing says 32\")"}
    ],
    "capital": {
      "task6": {"title": "Task 6 — accrual model", "rows": [["Capital assumed", "€15,000"], ["Cash trough", "−€4,300"], ["Lowest balance", "€10,670"], ["Year-1 base units", "5,580"], ["Year-1 base EBITDA", "€23,008"], ["Verdict", "€15k sufficient"]]},
      "task14": {"title": "Task 14 — cash-basis inventory", "rows": [["Fixed commitments", "€17,600 > €15k"], ["Plan A commercial", "4,160 units · €21,380 contribution · lowest cash −€31,035 · needs ~€35k extra"], ["Plan B €15k executable", "720 units sold · 83% unmet demand · €3,134 contribution · lowest cash −€2,202"], ["Capital for €4,300 floor", "~€50,000"], ["Verdict", "Capital is the constraint"]]}
    },
    "growth": {"y2": {"rev": 200000, "cm": 25.9, "ebitda": 22000}, "y3": {"rev": 480000, "cm": 27.9, "ebitda": 62000, "sde": 100000}, "exit": "2.5–4.0× SDE → EV €250–400k; proceeds €280–430k (~15–25× on €15k)"}
  },
  "testing": [
    {"tier": "A — compliance minimum", "low": 2850, "high": 5000, "desc": "REACH SVHC, heavy metals, PPWR, one PSI"},
    {"tier": "B — lean launch (recommended)", "low": 10010, "high": 19860, "desc": "Every test that protects a person · D+C only €2,580–4,960", "recommended": True},
    {"tier": "C — full buyer-ready", "low": 12470, "high": 25130, "desc": "Every phase-1 test"},
    {"tier": "C+ — with GS marks", "low": 19970, "high": 38630, "desc": "+ GS on OF-01 and OF-02"}
  ],
  "compliance": [
    {"area": "Entity", "title": "German UG (haftungsbeschränkt)", "detail": "€500–900 formation; limited liability; is its own GPSR responsible person and avoids the packaging authorised representative."},
    {"area": "Packaging EPR", "title": "LUCID + dual-system licence", "detail": "LUCID free; dual-system €250–600 yr 1. Since 12 Aug 2026 non-German sellers need a German packaging authorised representative (€170–490/yr)."},
    {"area": "GPSR", "title": "EU responsible person + technical file", "detail": "Private label = manufacturer (Art. 13). Risk assessment, German instructions, traceability, recall process, 10-year retention."},
    {"area": "CE / WEEE / Batteries", "title": "Not applicable — do not mark CE", "detail": "None of the SKUs is electrical/electronic or battery-powered. Adding an LED/USB/battery accessory would trigger the regimes."},
    {"area": "Product liability", "title": "Produkthaftpflicht €3–5m cover", "detail": "€300–600/yr; recall-cost extension +€100–250/yr; effectively required by Otto."},
    {"area": "Customs", "title": "EORI + duty + import VAT", "detail": "Duty ~2.7% metal / ~6.5% plastics on customs value; 19% import VAT recoverable; from 1 Jul 2026 EU €3 duty per item on parcels ≤€150."},
    {"area": "Testing", "title": "REACH heavy metals, not RoHS", "detail": "RoHS applies to electrical equipment only. Priority order: BG-01 → OF-02 → WS-01 → OF-01 → WS-02 (UV test 45–55 days)."},
    {"area": "Trademark", "title": "EUIPO EUTM (HALTWERK / KANTRO)", "detail": "€850 for one class; two four-class EUTMs ≈ €2,400. EUIPO does not issue search reports — clearance search is not optional."}
  ],
  "roadmap": [
    {"weeks": "W1–W2", "title": "Set-up & RFQs", "detail": "Handelsregister → Gewerbe → Steuernummer/USt-IdNr.; open Amazon account; send 4 RFQs (D: Kings, U Polemag; C: Master Electric, Micron).", "gate": None},
    {"weeks": "W3–W4", "title": "Due diligence", "detail": "Licence = Alibaba account = bank beneficiary; ISO 9001 register check; recorded video call; factory footage; Trade Assurance; place samples.", "gate": "Supplier scorecard ≥ threshold + 4 hard gates"},
    {"weeks": "W5–W6", "title": "Samples & testing", "detail": "Tier B tests (€2,580–4,960); N42 reference bar from Hangzhou SDM; C: named gas-spring datasheet + 5,000-cycle sag; LUCID, GPSR file, insurance.", "gate": "80% rule passes; certificates dated <24 months"},
    {"weeks": "W7–W8", "title": "Gate 1 — sign PI", "detail": "Negotiate D ≤ €3.80/unit and C ≤ €12.50/unit; 30/70 terms, Trade Assurance, lot marking, GPSR label artwork. If C fails, launch single-SKU on D.", "gate": "Gate 1: signed PI at target price"},
    {"weeks": "W9–W10", "title": "Production & listing", "detail": "Pre-production sample approval; packaging/inserts; A+ content, 7 images + video; German manual; Book PSI (AQL II Critical 0 / Major 2.5 / Minor 4.0).", "gate": "Golden sample signed by both parties"},
    {"weeks": "W11–W12", "title": "Freight & launch prep", "detail": "PSI before balance payment; sea LCL to Hamburg; FC check-in; PPC campaigns loaded; Vine enrolment; cash facility drawn €4,000–5,000.", "gate": "Stock received at Amazon FC"},
    {"weeks": "W13", "title": "Launch & Gate 2", "detail": "Go live at D €27.90 / C €54.90; PPC exact + auto; twice-weekly search-term review; monitor rating and return rate daily.", "gate": "Gate 2: 25+ reviews at ≥ 4.3★"}
  ],
  "findings": [
    {"tag": "Verification", "title": "The “under 4.2★” premise is false", "body": "Live Amazon.de top-12 results in all 10 niches have median ratings 4.4–4.7; only draught-proofing (4.4) comes close. Compete on price, bundle and a differentiated feature — not on an assumed quality gap."},
    {"tag": "Pricing", "title": "OF-02 was priced 3.75× the identical product", "body": "The supplier's MD01A model is on Amazon.de as suptek at €18.63, 4.4★, 1,578 reviews. Planned €69.90 could never rank; at €32.90 it still only makes 2.9% CM."},
    {"tag": "Sourcing", "title": "Two alternatives survive full costing", "body": "D (5-bar magnetic set) at 28.8–32.6% CM is a clear GO. C (34\"/10 kg arm) at 18.6–21.2% is conditional on the 1,000-unit price or bundling with D."},
    {"tag": "Logistics", "title": "BG-01 fails on storage, not price", "body": "Held 180 days it accrues €6.07 storage against €5.74 contribution. Redesigning the pack to 45×35×20 cm (~0.020 m³) recovers ~€3/unit."},
    {"tag": "Legal", "title": "A German UG beats operating from abroad", "body": "Since 12 Aug 2026 a foreign producer needs a German packaging authorised representative; plus GPSR RP and fiscal rep = ~€2,000–4,000/yr overhead. The UG is its own responsible person."},
    {"tag": "Finance", "title": "Capital is the unresolved conflict", "body": "Task 6 (accrual) says €15k is enough; Task 14 (cash-basis) says fixed commitments alone are €17,600 and the full plan needs ~€50k. The investment memo adopts the cash-basis view."}
  ],
  "screenshots": rows("SELECT filename, path, url, title, description, captured_at FROM screenshots ORDER BY CASE WHEN filename LIKE 'amazon-%' THEN 1 ELSE 0 END, filename"),
  "artifacts": rows("SELECT filename, path, category, description, source, bytes FROM artifacts ORDER BY CASE WHEN category LIKE 'Accio deliverable%' THEN 0 ELSE 1 END, filename")
}

os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
out = os.path.join(ROOT, "assets", "data.js")
with open(out, "w", encoding="utf-8") as f:
    f.write("window.RESEARCH_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n")
print("wrote", out, os.path.getsize(out), "bytes")
