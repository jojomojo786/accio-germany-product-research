#!/usr/bin/env python3
"""Build the structured research SQLite DB + flat CSV extracts for the Germany product research project."""
import csv, hashlib, os, sqlite3, sys
from datetime import datetime, timezone
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "data", "germany_research.db")
NOW = "2026-12-16T05:00:00Z"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.executescript("""
    CREATE TABLE artifacts (
      id INTEGER PRIMARY KEY, filename TEXT, path TEXT, category TEXT, description TEXT,
      source TEXT, bytes INTEGER, sha256 TEXT, created_at TEXT
    );
    CREATE TABLE screenshots (
      id INTEGER PRIMARY KEY, filename TEXT, path TEXT, url TEXT, title TEXT, description TEXT, captured_at TEXT, bytes INTEGER
    );
    CREATE TABLE suppliers (
      id INTEGER PRIMARY KEY, sku TEXT, niche TEXT, product TEXT, supplier TEXT, location TEXT, type TEXT,
      years INTEGER, verified TEXT, supplier_product_title TEXT, price_low_usd REAL, price_high_usd REAL,
      moq INTEGER, moq_unit TEXT, supplier_rating REAL, lead_time TEXT, landed_cost_eur REAL,
      suggested_retail_eur REAL, contribution_eur REAL, cm_net REAL, product_url TEXT, analyst_note TEXT
    );
    CREATE TABLE skus (
      sku TEXT PRIMARY KEY, niche TEXT, product TEXT, weight TEXT, carton TEXT,
      unit_cost_usd REAL, landed_cost_eur REAL, retail_eur REAL, net_revenue_eur REAL,
      contribution_eur REAL, cm_net REAL, cm_retail REAL
    );
    CREATE TABLE amazon_verification (
      id INTEGER PRIMARY KEY, niche TEXT, search_query TEXT, top_results_checked INTEGER, rated_results INTEGER,
      median_rating REAL, min_rating REAL, max_rating REAL, results_below_4_2 INTEGER,
      min_price_eur REAL, max_price_eur REAL, results_with_bought_badge INTEGER,
      search_result_count_note TEXT
    );
    CREATE TABLE sources (
      id INTEGER PRIMARY KEY, title TEXT, url TEXT, accessed_at TEXT, used_for TEXT, notes TEXT
    );
    CREATE TABLE compliance_tasks (
      id INTEGER PRIMARY KEY, area TEXT, task TEXT, detail TEXT, cost_estimate TEXT, timing TEXT, status TEXT
    );
    CREATE TABLE findings (
      id INTEGER PRIMARY KEY, topic TEXT, finding TEXT, evidence TEXT, confidence TEXT, implication TEXT
    );
    CREATE TABLE accio_tasks (
      id INTEGER PRIMARY KEY, task_name TEXT, model TEXT, prompt_summary TEXT, status TEXT,
      started_at TEXT, finished_at TEXT, artifacts TEXT, credits_note TEXT
    );
    CREATE TABLE deep_suppliers (
      id INTEGER PRIMARY KEY, sku TEXT, tier TEXT, supplier TEXT, supplier_type TEXT, location TEXT,
      years_trading INTEGER, verified_gold TEXT, supplier_rating REAL, product_title TEXT, product_url TEXT,
      price_low_eur REAL, price_high_eur REAL, currency TEXT, moq INTEGER, moq_unit TEXT, lead_time TEXT,
      material_spec TEXT, customization TEXT, certifications TEXT, red_flag TEXT, data_confidence TEXT
    );
    CREATE TABLE supplier_top2 (
      id INTEGER PRIMARY KEY, sku TEXT, rank INTEGER, supplier TEXT, source TEXT, quoted_unit_price TEXT,
      negotiation_target TEXT, target_rationale TEXT, why_this_rank TEXT, landed_cost_eur REAL,
      suggested_retail_eur REAL, contribution_eur REAL, cm_net REAL, main_risk TEXT
    );
    """)

    # --- artifacts ---
    artifacts = [
      ("germany-niche-screen-10-products.md", "accio-deliverables/germany-niche-screen-10-products.md", "Accio deliverable", "Phase 1: screening of 10 German product niches (Amazon.de/Otto/Kaufland), €25-80 retail, margins and complaints", "Accio Work app (Claude Opus 5.5), task 'German market: 10 rising Amazon niches'"),
      ("germany_market_entry_plan.md", "accio-deliverables/germany_market_entry_plan.md", "Accio deliverable", "Phase 2: go-to-market plan, 5 launch SKUs, supplier strategy, unit economics, 12-month roadmap, risks", "Accio Work app (Claude Opus 5.5), task 'German market: 10 rising Amazon niches (1)'"),
      ("germany_compliance_checklist.md", "accio-deliverables/germany_compliance_checklist.md", "Accio deliverable", "German compliance checklist: entity, VAT, LUCID/VerpackG, GPSR, CE, WEEE, liability, costs, go/no-go", "Accio Work app (Claude Opus 5.5), same task"),
      ("de_product_shortlist.xlsx", "accio-deliverables/de_product_shortlist.xlsx", "Accio deliverable", "20 live Alibaba supplier options across 5 SKUs + hero SKU summary (2 sheets)", "Accio Work app (Claude Opus 5.5), same task"),
      ("de_unit_economics.xlsx", "accio-deliverables/de_unit_economics.xlsx", "Accio deliverable", "Live unit-economics model: Inputs, Unit Economics, Launch Budget, Ramp & Breakeven", "Accio Work app (Claude Opus 5.5), same task"),
      ("de_product_shortlist.csv", "accio-deliverables/de_product_shortlist.csv", "Accio deliverable", "Flat CSV export of the supplier shortlist (import-ready)", "Accio Work app (Claude Opus 5.5), same task"),
      ("fba-rate-card-2026-EN.pdf", "sources/fba-rate-card-2026-EN.pdf", "Primary source", "Amazon Europe FBA Rate Card, effective 2 Nov 2026 (DE/CEP fees, peak fees, storage, low-price FBA)", "https://m.media-amazon.com/images/G/02/sell/images/261014-FBA-Rate-Card-EN.pdf"),
      ("amazon-de-verification-summary.csv", "data/amazon-de-verification-summary.csv", "Own research data", "Live Amazon.de top-12 organic results rating/price check for all 10 niches (16 Dec 2026)", "Amazon.de search, captured via browse extension"),
      ("de_supplier_deep_dive.xlsx", "accio-deliverables/de_supplier_deep_dive.xlsx", "Accio deliverable (Task 3)", "30 new live suppliers (6 per SKU), top-2 ranking per SKU, not-captured fields, method legend", "Accio Work app (Claude Opus 5.5), task 'German market: 10 rising Amazon niches (2)'"),
      ("de_rfq_templates.md", "accio-deliverables/de_rfq_templates.md", "Accio deliverable (Task 3)", "10 ready-to-send RFQ messages (top 2 suppliers per SKU) with 11 question blocks each", "Accio Work app (Claude Opus 5.5), same task"),
      ("de_sample_inspection_checklists.md", "accio-deliverables/de_sample_inspection_checklists.md", "Accio deliverable (Task 3)", "69 measurable sample/PSI checkpoints across the 5 SKUs with accept/reject criteria", "Accio Work app (Claude Opus 5.5), same task"),
    ]
    for fn, rel, cat, desc, src in artifacts:
        p = os.path.join(ROOT, rel)
        cur.execute("INSERT INTO artifacts(filename,path,category,description,source,bytes,sha256,created_at) VALUES (?,?,?,?,?,?,?,?)",
                    (fn, rel, cat, desc, src, os.path.getsize(p), sha256(p), NOW))

    # --- screenshots ---
    screens = [
      ("accio-artifacts-final.png", "https://www.accio.com/work/app", "Accio Work - final answer & artifacts", "Final Accio response with the 5 deliverable artifacts and download buttons"),
      ("accio-final-summary.png", "https://www.accio.com/work/app", "Accio Work - recommendation summary", "Top of the final Accio answer: private-label recommendation, startup capital, profit, break-even"),
      ("amazon-de-laptopstaender.png", "https://www.amazon.de/s?k=laptopst%C3%A4nder", "Amazon.de - laptop stands (laptopständer)", "Top organic search results with prices/ratings; evidence for verification"),
      ("amazon-de-monitorhalterung.png", "https://www.amazon.de/s?k=monitorhalterung+gasfeder", "Amazon.de - monitor arms (monitorhalterung gasfeder)", "Top organic search results with prices/ratings"),
      ("amazon-de-hochbeet-balkon.png", "https://www.amazon.de/s?k=hochbeet+balkon", "Amazon.de - balcony raised beds (hochbeet balkon)", "Top organic search results with prices/ratings"),
      ("amazon-de-werkzeugtasche.png", "https://www.amazon.de/s?k=werkzeugtasche", "Amazon.de - tool bags (werkzeugtasche)", "Top organic search results with prices/ratings"),
      ("amazon-de-pegboard.png", "https://www.amazon.de/s?k=pegboard+werkzeug+wand", "Amazon.de - pegboard tool walls", "Top organic search results with prices/ratings"),
      ("amazon-de-magnetleiste.png", "https://www.amazon.de/s?k=magnetleiste+werkzeug", "Amazon.de - magnetic tool rails (magnetleiste werkzeug)", "Top organic search results with prices/ratings"),
      ("accio-task3-deliverables.png", "https://www.accio.com/work/app", "Accio Task 3 - supplier deep-dive deliverables", "Final response and artifact list for the supplier deep-dive/RFQ/sample inspection task"),
    ]
    for fn, url, title, desc in screens:
        rel = "screenshots/" + fn
        p = os.path.join(ROOT, rel)
        cur.execute("INSERT INTO screenshots(filename,path,url,title,description,captured_at,bytes) VALUES (?,?,?,?,?,?,?)",
                    (fn, rel, url, title, desc, NOW, os.path.getsize(p)))

    # --- suppliers + skus from Accio xlsx ---
    wb = openpyxl.load_workbook(os.path.join(ROOT, "accio-deliverables", "de_product_shortlist.xlsx"), data_only=True)
    ws = wb["Supplier Shortlist"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(h) for h in rows[4]]
    for r in rows[5:]:
        if not r or not r[0]:
            continue
        d = dict(zip(hdr, r))
        cur.execute("""INSERT INTO suppliers(sku,niche,product,supplier,location,type,years,verified,supplier_product_title,
            price_low_usd,price_high_usd,moq,moq_unit,supplier_rating,lead_time,landed_cost_eur,suggested_retail_eur,
            contribution_eur,cm_net,product_url,analyst_note) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (d.get("SKU"), d.get("Niche"), d.get("Product"), d.get("Supplier"), d.get("Location"), d.get("Type"),
             d.get("Yrs"), d.get("Verified"), d.get("Supplier product title"), d.get("Unit price low (USD)"),
             d.get("Unit price high (USD)"), d.get("MOQ"), d.get("MOQ unit"), d.get("Supplier rating"),
             d.get("Lead time"), d.get("Landed cost/unit (EUR)"), d.get("Suggested retail (EUR)"),
             d.get("Contribution/unit (EUR)"), d.get("CM % of net revenue"), d.get("Product URL"), d.get("Analyst note")))
    ws2 = wb["Hero SKUs"]
    rows2 = list(ws2.iter_rows(values_only=True))
    for r in rows2[4:]:
        if not r or not r[0]:
            continue
        cur.execute("""INSERT INTO skus(sku,niche,product,weight,carton,unit_cost_usd,landed_cost_eur,retail_eur,
            net_revenue_eur,contribution_eur,cm_net,cm_retail) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11]))

    # --- deep dive suppliers (Task 3) ---
    dd_path = os.path.join(ROOT, "accio-deliverables", "de_supplier_deep_dive.xlsx")
    if os.path.exists(dd_path):
        wb3 = openpyxl.load_workbook(dd_path, data_only=True)
        ws3 = wb3["New Suppliers (30)"]
        rows3 = list(ws3.iter_rows(values_only=True))
        hdr3 = [str(h) for h in rows3[0]]
        for r in rows3[1:]:
            if not r or not r[0]:
                continue
            d = dict(zip(hdr3, r))
            cur.execute("""INSERT INTO deep_suppliers(sku,tier,supplier,supplier_type,location,years_trading,verified_gold,
                supplier_rating,product_title,product_url,price_low_eur,price_high_eur,currency,moq,moq_unit,lead_time,
                material_spec,customization,certifications,red_flag,data_confidence) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (d.get("SKU"), d.get("Tier"), d.get("Supplier"), d.get("Supplier type"), d.get("Location"),
                 d.get("Years trading"), d.get("Verified / Gold"), d.get("Supplier rating"), d.get("Product title"),
                 d.get("Product URL"), d.get("Unit price low (EUR)"), d.get("Unit price high (EUR)"), d.get("Currency"),
                 d.get("MOQ"), d.get("MOQ unit"), d.get("Lead time (as listed)"), d.get("Material / key spec (as titled)"),
                 d.get("Customization options"), d.get("Certifications / test reports"), d.get("Red flag (analyst call)"),
                 d.get("Data confidence")))
        ws4 = wb3["Top-2 Ranking"]
        rows4 = list(ws4.iter_rows(values_only=True))
        hdr4 = [str(h) for h in rows4[0]]
        for r in rows4[1:]:
            if not r or not r[0]:
                continue
            d = dict(zip(hdr4, r))
            cur.execute("""INSERT INTO supplier_top2(sku,rank,supplier,source,quoted_unit_price,negotiation_target,
                target_rationale,why_this_rank,landed_cost_eur,suggested_retail_eur,contribution_eur,cm_net,main_risk)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (d.get("SKU"), d.get("Rank"), d.get("Supplier"), d.get("Source"), d.get("Quoted unit price"),
                 d.get("Negotiation target"), d.get("Target rationale"), d.get("Why this rank"),
                 d.get("Est. landed cost/unit (EUR)"), d.get("Suggested retail (EUR)"),
                 d.get("Est. contribution/unit (EUR)"), d.get("Est. CM % of net revenue"), d.get("Main risk to manage")))

    # --- amazon verification ---
    with open(os.path.join(ROOT, "data", "amazon-de-verification-summary.csv"), newline="", encoding="utf-8") as f:
        for d in csv.DictReader(f):
            cur.execute("""INSERT INTO amazon_verification(niche,search_query,top_results_checked,rated_results,median_rating,
                min_rating,max_rating,results_below_4_2,min_price_eur,max_price_eur,results_with_bought_badge,search_result_count_note)
                VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                (d["niche"], d["search_query_amazon_de"], d["top_results_checked"], d["rated_results"], d["median_rating"],
                 d["min_rating"], d["max_rating"], d["results_below_4_2"], d["min_price_eur"], d["max_price_eur"],
                 d["results_with_bought_badge"], d.get("search_result_count_note", "")))

    # --- sources ---
    sources = [
      ("Accio Work app", "https://www.accio.com/work/app", "Accio AI agent tasks and deliverables", "AI agent used for niche screen, product/supplier search, plan and spreadsheets"),
      ("Amazon.de - Sell on Amazon pricing & referral fees", "https://sell.amazon.de/en/preisgestaltung", "Referral fee schedule, selling plans, FBA storage fees, New Seller Incentives", "Accessed 2026-12-16. Professional plan €39/mo excl. VAT; Individual €0.99/item; DIY & Tools 13%; Computers 7%; Computer Accessories 15% up to €100; Lawn & Garden 15%."),
      ("Amazon Europe FBA Rate Card (effective 2 Nov 2026)", "https://m.media-amazon.com/images/G/02/sell/images/261014-FBA-Rate-Card-EN.pdf", "FBA fulfilment fees DE/CEP, peak fees, storage, low-price FBA", "Saved locally as sources/fba-rate-card-2026-EN.pdf. Peak fees 15 Oct 2026-14 Jan 2027; 2% fuel/logistics surcharge from 2 Nov 2026."),
      ("Amazon Seller Central - EPR packaging requirements Germany", "https://sellercentral-europe.amazon.com/help/hub/reference/external/G6SQMSCSKWJQEPJQ", "LUCID number requirement for Amazon.de sellers", "Amazon blocks listings without LUCID; sellers upload LUCID in Account Health."),
      ("AVASK - Selling on Amazon Europe: 2026 VAT, EPR & Customs Checklist", "https://avask.com/blog/selling-on-amazon-europe/", "2026 changes: foreign seller packaging authorised rep from 12 Aug 2026; €3 customs duty from 1 Jul 2026", "PPWR/VerpackDG requires non-established producers to appoint local EPR authorised representative."),
      ("Vaytax - LUCID and VerpackG for Foreign Online Sellers (2026)", "https://vaytax.com/blog/lucid-verpackg-foreign-sellers", "LUCID free; dual-system licence paid; German authorised rep since 12 Aug 2026", "German VAT registration + filings via Vaytax €1,299/yr all-in; €99/mo if already registered."),
      ("rep-germany.de - Authorised representative for packaging", "https://rep-germany.de/en/", "Packaging authorised representative cost benchmark", "€170/year representation + Noventiz dual system licence (€35/yr base + material fees); example 20 kg paper = €209.04 total."),
      ("EU Shield - GPSR Responsible Person Cost 2026", "https://eushield.eu/gpsr-responsible-person-cost/", "GPSR EU responsible person cost benchmark", "From about €190-500/year for a small catalogue (Dec 2026)."),
      ("European Commission - €3 customs duty for low-value parcels", "https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en", "EU customs reform effective 1 July 2026", "Temporary €3 customs duty per item (per tariff heading) on parcels ≤€150 from outside EU, until 1 Jul 2028 (Council Regulation (EU) 2026/382)."),
      ("HDE Online-Monitor 2026 via byrd", "https://blog.getbyrd.com/online-marktplatze-deutschland", "German online market size, marketplace share, platform fees/visits 2026", "€92.3bn online revenue 2025 (+3.9%); marketplaces 56.7% share, +5.9%; Amazon.de 423.4m visits Aug 2026; Otto 56.4m; Kaufland 31.9m; Otto €99.90/mo; Kaufland from €39.95/mo."),
      ("EHI - Onlinehandel in Deutschland legt wieder zu", "https://www.ehi.org/presse/onlinehandel-in-deutschland-legt-wieder-zu/", "Top German online shops and marketplace growth", "amazon.de €15.0bn, otto.de €4.4bn; otto.de GMV +9.0%."),
      ("Kaufland press - Marktplatz wächst weiter: Start in den Niederlanden", "https://unternehmen.kaufland.de/presse/newsroom/2026/september/kaufland-marktplatz-waechst-weiter-start-in-den-niederlanden", "Kaufland marketplace GMV growth and international expansion", "GMV +11.9% in FY2025; international +124%; Netherlands launch Sept 2026."),
      ("Otto Group - financial year 2025/26 results (via byrd)", "https://www.ottogroup.com/en/medien/newsroom/meldungen/successful-financial-year-2025-26-the-otto-group-posts-significant-progress-across-all-profit-levels.php", "Otto GMV, active customers, seller countries", "Platform GMV €7.5bn; 12.6m active customers; open to sellers from DE, NL, PL, AT, FR, ES in 2026; no own fulfilment."),
      ("Amazon.de search results - verification queries", "https://www.amazon.de/s?k=laptopst%C3%A4nder", "Live top-12 organic result ratings/prices for all 10 niches", "Queries: laptopständer, monitorhalterung gasfeder, schubladenauszug küche, hochbeet balkon, balkonsichtschutz, wäscheständer wand, duschablage ohne bohren, orthopädisches hundebett, fahrradhalter wand, zugluftstopper, gärkorb brot, werkzeugtasche, pegboard werkzeug wand, magnetleiste werkzeug. Captured 2026-12-16."),
      ("Alibaba.com search results (via Accio ProductSearch)", "https://www.alibaba.com/", "Live supplier listings: prices, MOQ, ratings, URLs", "20 supplier records captured in de_product_shortlist.xlsx; verify before ordering."),
    ]
    for t, u, used, notes in sources:
        cur.execute("INSERT INTO sources(title,url,accessed_at,used_for,notes) VALUES (?,?,?,?,?)", (t, u, "2026-12-16", used, notes))

    # --- compliance tasks ---
    tasks = [
      ("Entity", "Register business entity (Gewerbe or UG/GmbH)", "Gewerbeanmeldung €20-60 sole trader; UG €500-900 incl. notary/register. UG recommended to limit product liability exposure.", "€20-900 one-off", "Before trading", "open"),
      ("Tax", "Tax registration (Fragebogen zur steuerlichen Erfassung) + USt-IdNr.", "Free; 2-4 weeks; needed before first sale. Engage Steuerberater for monthly VAT returns.", "Free + €150-350/month advisor", "Month 0", "open"),
      ("VAT", "Confirm marketplace deemed-supplier VAT treatment in writing", "Since 1 Jul 2021 Amazon is deemed supplier for certain B2C distance sales of imported goods ≤€150 and for non-EU sellers; verify which sales are Amazon-deemed.", "Included", "Before launch", "open"),
      ("Packaging EPR", "LUCID registration (ZSVR)", "Free; register as packaging producer before selling; enter LUCID number in Amazon Seller Central (listing gate).", "Free", "Month 0", "open"),
      ("Packaging EPR", "Dual-system packaging licence + volume reporting", "Contract with dual system (e.g. Noventiz, Der Grüne Punkt, Lizenzero); licence by material/weight; report volumes to ZSVR and dual system.", "€250-600 year 1 (e.g. €209 for 20kg paper)", "Before first shipment", "open"),
      ("Packaging EPR", "German authorised representative for packaging (if seller not established in Germany)", "Since 12 Aug 2026 under VerpackDG/PPWR a seller without German branch must appoint a German authorised rep before first sale and name it in LUCID. A German UG/GmbH is itself established and does not need one.", "€170-490/year", "Month 0 (if non-German entity)", "open"),
      ("GPSR", "EU responsible person named on product/packaging", "A natural/legal person established in EU with postal + electronic address. If established in Germany you can be RP yourself; otherwise service €190-500/year.", "€0 self / €190-500 per year", "Before first sale", "open"),
      ("GPSR", "Technical file, risk assessment, traceability, recall process", "Product description, risk assessment, test reports, supplier declarations, batch traceability; retain 10 years. German-language instructions and safety info.", "€300-800 consultant (or DIY)", "Month 1", "open"),
      ("GPSR", "Product label artwork with manufacturer name, EU address, electronic contact", "Put manufacturer name, registered trade name, postal address and electronic contact on product or packaging; fill Amazon 'Herstellerinformationen' field.", "Included in packaging", "Before production", "open"),
      ("CE marking", "Document CE non-applicability reasoning per SKU", "None of the 5 SKUs (pegboard, magnetic bars, laptop stand, monitor arm, planters) is electrical/electronic or in a CE directive. Do NOT apply CE mark.", "Included in technical file", "Month 1", "open"),
      ("WEEE / Batteries", "Confirm WEEE (ElektroG) and battery law (BattG) do not apply", "No electrical/electronic equipment or batteries in the 5 launch SKUs; would activate if bundling LED worklight, USB hub or battery product.", "€0", "At launch; recheck on new SKUs", "open"),
      ("Product liability", "Product liability insurance (Produkthaftpflicht)", "€3-5m cover; strongly recommended and effectively required by Otto. Optional recall cost extension +€100-250/year.", "€300-600 per year", "Month 0-1", "open"),
      ("Market surveillance", "Prepare market-surveillance response folder", "MÜG (replaced ProdSG); BAuA central authority; technical file retrievable within 24 hours; German instructions.", "DIY", "Month 1", "open"),
      ("Customs", "EORI + customs broker + import duty/VAT handling", "Duty ~2.7% metal hardware / ~6.5% plastics on customs value; import VAT 19% recoverable; consider import VAT deferral. From 1 Jul 2026 €3 duty per item applies to low-value parcels ≤€150 (direct-to-consumer imports).", "Duty 2.7-6.5%; VAT recoverable", "Before first import", "open"),
      ("Trademark", "EUIPO trademark (1 class) for brand + Amazon Brand Registry", "Unlocks A+ content, Sponsored Brands, Vine; 10-year term.", "€850", "Month 1", "open"),
      ("IP", "Freedom-to-operate search for WS-01 pegboard geometry (DE/EU)", "Pegboard slot geometry and modular rail systems can be patented (e.g. Wall Control, Templot).", "~€400", "Before ordering WS-01", "open"),
    ]
    for area, task, detail, cost, timing, status in tasks:
        cur.execute("INSERT INTO compliance_tasks(area,task,detail,cost_estimate,timing,status) VALUES (?,?,?,?,?,?)", (area, task, detail, cost, timing, status))

    # --- findings ---
    findings = [
      ("Competition / ratings", "Live Amazon.de top-12 organic results across the 10 screened niches show median ratings of 4.4-4.7. No niche had a median below 4.2; only draught-proofing (4.4 median, 4/12 below 4.2) came close. The 'top sellers average under 4.2 stars' premise used in the phase-1 screen is NOT supported by live search data.", "data/amazon-de-verification-summary.csv; screenshots/amazon-de-*.png", "High", "The opportunity is not an obvious quality gap in top sellers. Enter with a differentiated spec/bundle and validate 1-3 star review themes on specific ASINs before ordering."),
      ("Ergonomic office - laptop stands", "Laptop stand top-12: prices €8.39-56.99, ratings 4.6-4.7, median 4.7; 6/12 show bought badges incl. 500+ bought in past month. Amazon Basics, UGREEN, Babacom, Lamicall, BONTEC dominate. Strong demand but brand- and price-dominated.", "Amazon.de search 'laptopständer', 16 Dec 2026", "High", "OF-01 at €34.90 must clearly beat €18-23 incumbents on a specific feature (e.g. stability, 360 rotation, fit for 17in) rather than price."),
      ("Workshop - tool bags vs pegboards vs magnetic rails", "Tool bags are dominated by Stanley/Bosch/WORKPRO/AmazonBasics at 4.4-4.8 (median 4.7). Pegboard tool walls are less brand-concentrated (Keepo, Arebos, tectake, Amazon Basics), median 4.4 with 1/11 below 4.2. Magnetic rails median 4.6 with DEUBA, DURATECH, S&R.", "Amazon.de searches 'werkzeugtasche', 'pegboard werkzeug wand', 'magnetleiste werkzeug', 16 Dec 2026", "High", "Pegboard/WS-01 is the more credible first workshop SKU; tool bags are a harder head-on fight."),
      ("Balcony gardening", "Hochbeet Balkon top-12: median 4.4, 3/12 below 4.2; a metal raised bed with trellis at €59.99 scored 3.4 stars, a 5-tier wooden bed at €82.56 scored 3.8. Prices €22.99-109.80. Privacy screens median 4.45 (2/12 below 4.2).", "Amazon.de searches 'hochbeet balkon', 'balkonsichtschutz', 16 Dec 2026", "High", "Trellis/planter combinations with low ratings are a genuine quality-gap sub-segment, but bulky freight and seasonality remain constraints."),
      ("Market size", "HDE Online-Monitor 2026: German online revenue €92.3bn in 2025 (+3.9%); marketplaces 56.7% share and grew +5.9%. Amazon.de 423.4m visits Aug 2026; Otto 56.4m; Kaufland 31.9m. Accio's €83.1bn figure is a narrower goods-only scope.", "HDE 2026 via byrd; EHI press release", "High", "Marketplaces are the growth channel; Amazon.de first, Otto/Kaufland as expansion."),
      ("Referral fees", "Amazon.de 2026 referral schedule: DIY & Tools 13%; Computers 7%; Computer Accessories 15% up to €100 then 8%; Lawn & Garden 15%; Furniture Accessories 13%; Household Essentials 8% up to €20 then 15%. Accio's model applies a flat 15%, which overstates fees for workshop SKUs (13%) by ~€0.50-0.75/unit.", "https://sell.amazon.de/en/preisgestaltung", "High", "Re-run the model per actual browse node; WS-01/WS-02 margins improve slightly at 13%."),
      ("FBA fees", "Amazon Europe FBA Rate Card effective 2 Nov 2026 (DE/CEP, €): small parcel ≤1.4kg €3.15, ≤3.9kg €4.28; standard parcel ≤1.9kg €3.69, ≤3.9kg €4.83, ≤5.9kg €4.96; peak fees (15 Oct-14 Jan) higher; 2% fuel/logistics surcharge on FBA fees from 2 Nov 2026. Accio's FBA assumptions (€3.60-8.50) are plausible/conservative.", "sources/fba-rate-card-2026-EN.pdf pages 5-7", "High", "Model is conservative on FBA; remember peak-season uplift and 2% surcharge."),
      ("Compliance - packaging 2026", "Since 12 Aug 2026 (VerpackDG/PPWR) a seller without a German branch must appoint a German authorised representative for packaging before first sale and name it in LUCID. A German UG/GmbH avoids this. Packaging rep services €170-490/yr; dual system licence from €35/yr base + material fees.", "rep-germany.de; Vaytax; AVASK", "High", "Accio's checklist assumed a German entity (valid). If operating from abroad, add €170-490/yr and the LUCID representative field."),
      ("Compliance - GPSR / EU RP", "GPSR EU responsible person costs ~€190-500/yr for a small catalogue if outsourced; a German-established entity can be its own RP. Technical file, risk assessment, German instructions, traceability and recall process are required.", "EU Shield; Amazon Seller Central", "High", "Budget €0-500/yr for RP; do not skip technical file."),
      ("Customs 2026", "From 1 Jul 2026 the EU applies a temporary €3 customs duty per item/tariff heading on low-value parcels ≤€150 imported from outside the EU (until 1 Jul 2028). Import VAT 19% still applies/recoverable. Bulk FBA imports pay normal duty (~2.7% metal / 6.5% plastics) on customs value.", "European Commission; Council Regulation (EU) 2026/382", "High", "Dropshipping from China got more expensive; bulk private-label FBA is relatively favoured."),
      ("Amazon plans & incentives", "Professional plan €39/mo excl. VAT; Individual €0.99/item. New Seller Incentives: 10% rebate on first €45,000 eligible branded sales (up to €47,250 total), €90 shipping credit, up to €850 Sponsored Products credit, free storage/removal for eligible new FBA ASINs.", "https://sell.amazon.de/en/preisgestaltung", "High", "Brand Registry (EU trademark ~€850) unlocks the 10% rebate, A+ content and Vine; likely pays for itself."),
      ("Platform expansion", "Otto: platform GMV €7.5bn, 12.6m active customers, open to sellers from DE/NL/PL/AT/FR/ES in 2026, no own fulfilment, €99.90/mo base fee. Kaufland: 31.9m visits Aug 2026, from €39.95/mo, GMV +11.9% FY2025, international +124%, NL launch Sept 2026.", "byrd; Otto Group; Kaufland press", "Medium-High", "Kaufland is the cheaper second channel; Otto later once 4.4★+ and liability insurance are in place."),
      ("Competition - listing density", "Amazon.de search result counts (16 Dec 2026): pegboard werkzeug wand 232 results, magnetleiste werkzeug 296, monitorhalterung gasfeder 367, laptopständer 1,000+, hochbeet balkon 1,000+, werkzeugtasche 4,000+. Pegboards and magnetic rails are the least crowded of the shortlisted searches, supporting WS-01/WS-02 as the launch pair; tool bags are highly crowded.", "Amazon.de search pages, 16 Dec 2026", "High", "Prioritise pegboard/magnetic rails over tool bags; monitor arms less crowded than laptop stands but higher return risk."),
      ("Supplier & margin reality", "20 live Alibaba suppliers across 5 SKUs were identified (prices/MOQ/ratings/URLs in DB). Base-case landed costs €3.57-9.84; retail €29.90-69.90; contribution €6.62-20.85/unit; CM 26.3-38.5% of net. Every margin is a model estimate, not a supplier quote.", "accio-deliverables/de_product_shortlist.xlsx; de_unit_economics.xlsx", "Medium", "Order samples from 2-3 suppliers per SKU before committing; verify specs and certifications; use Trade Assurance."),
    ]
    for topic, finding, evidence, confidence, implication in findings:
        cur.execute("INSERT INTO findings(topic,finding,evidence,confidence,implication) VALUES (?,?,?,?,?)", (topic, finding, evidence, confidence, implication))

    # --- accio tasks log (append new tasks as they complete) ---
    accio_tasks = [
      ("Task 1 - German market: 10 rising Amazon niches", "Claude Opus 5.5", "Screen 10 product niches on Amazon.de/Otto/Kaufland, €25-80, ratings <4.2, moderate competition, exclude battery/food/cosmetics/toys", "completed", "2026-12-15T09:00:31Z", "2026-12-15T09:02:28Z", "germany-niche-screen-10-products.md", "Pre-existing task in the user's Accio account"),
      ("Task 2 - Market-entry plan & 20 suppliers (new task 'German market: 10 rising Amazon niches (1)')", "Claude Opus 5.5", "Go-to-market plan, 5 launch SKUs, live Alibaba suppliers, unit economics, compliance checklist, financial model", "completed", "2026-12-16T04:31:06Z", "2026-12-16T04:46:00Z", "germany_market_entry_plan.md; germany_compliance_checklist.md; de_product_shortlist.xlsx; de_unit_economics.xlsx; de_product_shortlist.csv", "Credits: 4,668 -> 4,527 (~141 used)"),
      ("Task 3 - Supplier deep-dive, RFQ pack, sample inspection plan (new task '(2)')", "Claude Opus 5.5", "Find 5+ additional live suppliers per SKU, rank top 2 per SKU, draft RFQ messages, per-SKU sample inspection checklist", "completed", "2026-12-16T05:07:04Z", "2026-12-16T05:19:30Z", "de_supplier_deep_dive.xlsx; de_rfq_templates.md; de_sample_inspection_checklists.md", "Subagent hit missing Accio browser extension; redirected to use live ProductSearch data only"),
    ]
    for tname, model, prompt, status, started, finished, arts, credits in accio_tasks:
        cur.execute("INSERT INTO accio_tasks(task_name,model,prompt_summary,status,started_at,finished_at,artifacts,credits_note) VALUES (?,?,?,?,?,?,?,?)",
                    (tname, model, prompt, status, started, finished, arts, credits))

    con.commit()
    # CSV extracts for convenience
    def dump(table, path):
        cur.execute(f"SELECT * FROM {table}")
        cols = [d[0] for d in cur.description]
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(cur.fetchall())
    dump("suppliers", os.path.join(ROOT, "data", "suppliers.csv"))
    dump("skus", os.path.join(ROOT, "data", "skus.csv"))
    dump("compliance_tasks", os.path.join(ROOT, "data", "compliance_tasks.csv"))
    dump("findings", os.path.join(ROOT, "data", "findings.csv"))
    dump("sources", os.path.join(ROOT, "data", "sources.csv"))
    dump("artifacts", os.path.join(ROOT, "data", "artifacts.csv"))
    dump("screenshots", os.path.join(ROOT, "data", "screenshots.csv"))
    dump("accio_tasks", os.path.join(ROOT, "data", "accio_tasks.csv"))
    dump("deep_suppliers", os.path.join(ROOT, "data", "deep_suppliers.csv"))
    dump("supplier_top2", os.path.join(ROOT, "data", "supplier_top2.csv"))

    print("DB built:", DB_PATH)
    for t in ["artifacts","screenshots","suppliers","skus","deep_suppliers","supplier_top2","amazon_verification","sources","compliance_tasks","findings","accio_tasks"]:
        cur.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"  {t}: {cur.fetchone()[0]}")
    con.close()

if __name__ == "__main__":
    main()
