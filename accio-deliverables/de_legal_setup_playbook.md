# German Legal & Tax Setup Playbook
### Launching a 5-SKU non-electrical resale business on Amazon.de · Otto · Kaufland — as a non-EU founder

**Portfolio in scope:** WS-01 modular steel pegboard set · WS-02 magnetic tool bar set · OF-01 aluminium laptop stand · OF-02 gas-spring monitor arm · BG-01 balcony railing planter set.
**Sales channels:** Amazon.de (FBA + FBM), Otto Marktplatz, Kaufland Marktplatz.
**Retail band:** €29.90–69.90 (19% VAT included).
**Document date:** 16 December 2026. All deadlines below are anchored to that date.

> **Status of this document:** operational playbook, not legal or tax advice. Every cost is an **estimate** unless marked otherwise. Have a German Rechtsanwalt review GPSR/product-liability wording and a Steuerberater confirm VAT treatment before your first sale — that is line item 3.2 in the timeline, not an optional extra.

**How to read the labels**

| Label | Meaning |
|---|---|
| **[FACT]** | Legal requirement or published fee/date — durable, verifiable, does not depend on your volumes |
| **[EST]** | Estimate: market rate, typical range, or analyst projection. Confirm with two quotes |
| **[DECISION]** | A choice you must make, with a recommendation |

---

## 0. The three decisions that determine everything else

Everything downstream (VAT cash flow, who signs the LUCID registration, who can be the GPSR responsible person, whether Otto will onboard you) follows from three choices made in week 1–2. Get them wrong and you re-do the registration stack at month 6.

1. **Do you have a German establishment (Sitz/Niederlassung)?** Yes → you can be your own GPSR responsible person, register LUCID yourself, and skip the PPWR authorised representative (~€300–800/yr saved and one counterparty fewer). No → three separate representatives become mandatory: fiscal representative for VAT, packaging authorised representative under PPWR, and an EU responsible person under GPSR.
2. **Do you want limited liability?** For imported goods sold under your own brand, yes. The entity is the cheapest insurance you will buy.
3. **Do you hold stock in the EU or ship direct from China?** Stock in Germany = import declaration, import VAT, EORI, customs agent, and a permanent German VAT registration. Direct shipping = no German stock but IOSS, per-parcel duty handling and a much weaker Amazon/Otto proposition.

---

## 1. Entity choice

### 1.1 Side-by-side

| | **UG (haftungsbeschränkt)** | **GmbH** | **Einzelunternehmen (sole trader)** | **Operating from abroad (no German entity)** |
|---|---|---|---|---|
| **Liability** | Limited to company assets | Limited to company assets | **Unlimited, personal, including product liability** | Depends on foreign structure; German-market exposure unchanged |
| **Minimum capital** | €1 [FACT] | €25,000, ≥€12,500 paid in before registration [FACT] | None | None in Germany |
| **Must retain profit** | 25% of annual surplus until capital reaches €25,000 [FACT] | No | n/a | n/a |
| **Formation route** | Notary + Handelsregister | Notary + Handelsregister | Gewerbeanmeldung only | Foreign company + German VAT/EORI registrations |
| **Formation cost [EST]** | €500–900 | €800–1,500 (+€12,500 capital tied up) | €20–60 | €1,500–3,000 (advisors, reps, registrations) |
| **Formation time [EST]** | 2–4 weeks | 3–6 weeks | 3–10 days | 6–10 weeks |
| **Credibility with Otto / Kaufland** | Accepted | Preferred | Accepted, but reviewed harder | Frequently rejected or deferred at onboarding |
| **Tax** | Körperschaftsteuer 15% + Soli + Gewerbesteuer (~30% total), plus shareholder-level tax on dividends | Same as UG | Income tax up to 42/45% + Gewerbesteuer | German permanent-establishment risk; withholding and rep costs |
| **GPSR responsible person** | **You** (company is EU-established) | **You** | **You** | Must contract an EU RP: €200–500/yr [EST] |
| **LUCID / packaging** | Register yourself, no representative | Same | Same | **Authorised representative mandatory** since 12 Aug 2026 |
| **VAT** | Full German VAT registration, monthly returns | Same | Same | German VAT registration + generally a **fiscal representative** (§22f UStG) |
| **Practical verdict** | **Recommended at launch** | Choose if you have the capital | Only for a test with no import volume | Not viable for this plan |

### 1.2 [DECISION] Recommendation

**Found a UG (haftungsbeschränkt) with a German registered address, and hold stock in Germany.**

Reasoning, in order of weight:

- **PPWR kills the "operate from abroad" option economically.** Since 12 August 2026 (Regulation (EU) 2025/40, implemented in Germany via the new VerpackDG), a producer without a German establishment **must appoint an authorised representative and enter it in LUCID** — no grace period, and it is already in force today. Add an EU responsible person under GPSR and a fiscal representative under §22f UStG, and the abroad route carries three intermediary relationships and ~€2,000–4,000/yr [EST] of pure overhead before you ship a unit.
- **A German establishment makes you the GPSR responsible person and the LUCID registrant yourself.** Zero intermediary cost, and full control of response times when a market-surveillance authority (BAuA / Länder) asks for the technical file.
- **Otto and Kaufland onboard German entities faster.** Both accept foreign sellers in principle; both ask for German VAT, a German return address and product liability insurance, and both take longer with a non-EU counterparty.
- **The UG limits liability for €500–900.** For wall-mounted hardware that can fail under load, unlimited personal liability is the wrong trade for a €600 saving. Upgrade to a GmbH once annual profit exceeds roughly €60k [EST] — the capital requirement is then fundable from retained earnings.

**Non-EU founder mechanics (the part that actually delays people):**

- Notary requires a **valid passport**; if you are not travelling to Germany, formation runs through a representative holding a **notarised and apostilled power of attorney** (add 1–2 weeks and €150–400 [EST]).
- **Residency is not required** to be a shareholder. It is required to *work* in Germany — if you intend to live there, you need a residence title for self-employment (§21 AufenthG). Do not confuse owning a company with having the right to run it from inside Germany.
- **Bank account:** most German banks open remotely with video identification for a UG; budget 1–3 weeks and expect to be asked for the Handelsregister extract, the articles and proof of the registered address.
- **Registered address / bookkeeping address:** a real German address that can receive official mail. A virtual office is acceptable for the register but not for the Gewerbeamt in every municipality — check before you sign a lease.

---

## 2. Registration sequence (the order matters)

Do these in this order. Reversing steps 2 and 3 costs you a second Finanzamt filing; doing 4 before 1 blocks the customs agent mandate.

| # | Step | Authority / counterparty | Cost [EST] | Duration [EST] | Output you keep |
|---|---|---|---|---|---|
| 1 | Name and trademark clearance (before you print anything) | DPMA register, EUIPO eSearch, Google | €0 | 2–3 days | Screenshot log |
| 2 | Notarisation of articles + UG/GmbH formation | Notar | €500–900 | 3–7 days | Notarial deed |
| 3 | **Handelsregister** entry | Amtsgericht | incl. above | 1–3 weeks | HR extract (current, not older than 3 months) |
| 4 | **Gewerbeanmeldung** | Kommunales Gewerbeamt | €20–60 | 1 day, appointment 1–2 weeks | Gewerbeschein |
| 5 | Automatic forwarding to IHK / BGHW (accident insurer) | IHK, BGHW | Membership fee, turnover-based, ~€50–200/yr at launch [EST] | 2–4 weeks | IHK/BGHW letters |
| 6 | **Fragebogen zur steuerlichen Erfassung** (tax registration) | Finanzamt | €0 (Steuerberater €150–350 [EST]) | 2–6 weeks | **Steuernummer** |
| 7 | **USt-IdNr.** application | BZSt | €0 | 1–4 weeks (parallel to 6) | USt-IdNr. certificate |
| 8 | **EORI number** (imports) | Generalzolldirektion | €0 | 1–5 days | EORI confirmation |
| 9 | Customs agent / freight forwarder mandate (ATLAS) | Spediteur | €0–150 setup [EST] | 1 week | Agent mandate |
| 10 | **LUCID registration** (ZSVR) | Zentrale Stelle Verpackungsregister | €0 | 1–5 days | LUCID registration number |
| 11 | **Dual-system packaging licence** | Der Grüne Punkt, Interseroh+, Lizenzero, Reclay, Eko-Punkt | €250–600 yr-1 [EST] | 1–2 weeks | System participation contract |
| 12 | **Product liability insurance** | see §9 | €300–600/yr [EST] | 1–2 weeks | Policy + certificate for Otto/Kaufland |
| 13 | Marketplace onboarding (Amazon, Otto, Kaufland) | Platforms | €0 (Amazon €39/mo professional) | 2–6 weeks | Seller accounts live |

**Sequencing traps**

- The Gewerbeamt will not register you without the Handelsregister extract if you are trading as a UG/GmbH.
- The Finanzamt issues the Steuernummer from the Fragebogen; you cannot file a VAT return without it, and you cannot invoice a business customer correctly without the USt-IdNr.
- Amazon.de **will not list you** without a valid LUCID number that cross-checks against the ZSVR database. Registration is free and takes days — do it in week 2, not week 11.

---

## 3. VAT (Umsatzsteuer)

### 3.1 What applies to you

| Item | Rule | Practical consequence |
|---|---|---|
| Standard rate | **19%** on all five SKUs [FACT] | Prices on all three marketplaces are quoted VAT-inclusive; your net revenue is retail ÷ 1.19 |
| Input VAT | Recoverable on German supplier invoices, marketplace fees, freight, packaging | This is why a VAT-registered entity beats a "small" unregistered structure |
| **Import VAT** (Einfuhrumsatzsteuer) | 19% on customs value (goods + freight + insurance) [FACT] | Recoverable but **paid up front** — a genuine cash-flow item at €15–30k order value |
| Customs duty | ~1.7–6.5% depending on HS heading; **not recoverable** [EST, confirm HS] | Already inside your landed-cost model |
| Return frequency | **Monthly** for the founding year and the following year; quarterly only below €7,500/yr VAT [FACT] | Budget the Steuerberater fee monthly from month 1 |
| Dauerfristverlängerung | One-month filing extension, with a 1/11 advance payment [FACT] | Worth taking once volumes are stable; not in month 1 |
| **Deemed supplier** (marketplace) | Marketplaces are treated as the supplier for B2C distance sales of imported goods ≤€150 and for sales by non-EU-established sellers [FACT] | Once you are a German-established seller shipping from German stock, **these sales are yours, not Amazon's**. Confirm the split in writing with your Steuerberater — this is the single most commonly misread rule in German marketplace VAT |
| OSS / IOSS | OSS only when you sell B2C into other EU states from German stock; IOSS only for direct non-EU dispatch ≤€150 | Domestic-only at launch → neither needed |
| EC Sales List / Intrastat | Only for B2B cross-border and above Intrastat thresholds | Not at launch |

### 3.2 VAT calendar you must actually run

- **Monthly:** Umsatzsteuer-Voranmeldung (via Steuerberater, ELSTER), due the 10th of the following month.
- **Annually:** Umsatzsteuererklärung + Jahresabschluss (UG/GmbH must file and publish accounts — small-company simplifications apply).
- **Ongoing:** reconcile marketplace payout reports (Amazon VAT Transaction Report, Otto, Kaufland) against your own ledger. Do not let the Steuerberater be the only person who has ever opened these reports.

---

## 4. Packaging: LUCID + dual system + authorised representative

This is the obligation that blocks launches most often, and the one whose legal basis changed most recently.

### 4.1 The stack

| # | Obligation | Detail | Cost [EST] | When |
|---|---|---|---|---|
| 4.1 | **LUCID registration** (ZSVR) | Register as producer of packaging; free; you get a registration number marketplaces verify | €0 | Week 2 |
| 4.2 | **System participation (Systembeteiligung)** | Contract with a dual system licensing your packaging volumes by material and weight: retail carton, inner bags, tape, labels, filler | €250–600 yr-1 at 5–8k parcels [EST] | Week 3–4, before first inbound |
| 4.3 | **Volume reporting** | Initial report to ZSVR, then annual; monthly or annual volume reports to the dual system | Included | Ongoing |
| 4.4 | **PPWR authorised representative** | Under Regulation (EU) 2025/40 (applied **12 Aug 2026**) and the German VerpackDG: a producer **without a German establishment must appoint a Bevollmächtigter and enter them in LUCID**. Already in force — not a future deadline | €300–800/yr if needed; **€0 if you have a German establishment** | Before first sale |
| 4.5 | **PPWR declaration of conformity** | Sustainability and labelling requirements for packaging; the declaration is the document you produce on request. Have your packaging supplier issue the material/recycled-content data | €0–300 [EST] | With packaging artwork |
| 4.6 | **Amazon / Kaufland verification** | Enter the LUCID number in Seller Central; both cross-check against ZSVR | €0 | Before listing |
| 4.7 | Vollständigkeitserklärung | Only above material thresholds (>30 t glass, >50 t paper, >80 t other) | n/a at launch | — |

**Licensing discipline.** Licence what the customer throws away, not what you buy. Under-licensing is assessed **per unit shipped** and is auditable retroactively for years. Keep the parcel weight per SKU in a spreadsheet from day one — WS-01 (1.6–2.2 kg), WS-02 (0.6–0.9 kg), OF-01 (0.7–1.0 kg), OF-02 (3.2–4.5 kg), BG-01 (2.8–3.5 kg) already give you a volume estimate.

---

## 5. GPSR: EU responsible person, technical file, 10-year retention

**Regulation (EU) 2023/988 applies since 13 December 2024** and covers all five SKUs.

### 5.1 The uncomfortable structural point

Because you sell **under your own brand** (private label), GPSR treats you as the **manufacturer** — not merely the importer. The factory's obligations do not replace yours; they stack on top. That means the risk assessment, the technical documentation, the 10-year retention and the recall capability are yours even though you did not design the product.

### 5.2 Obligations

| # | Obligation | Detail | Cost [EST] |
|---|---|---|---|
| 5.2.1 | **EU responsible person** | Natural or legal person established in the EU, named on the product or its packaging with postal and electronic address. **You, as a German UG** | €0 (self) / €200–500 yr (service) |
| 5.2.2 | **Manufacturer identification** | Name, registered trade name, postal address, electronic contact on product or packaging | Inside packaging cost |
| 5.2.3 | **Technical documentation** | Description, risk assessment, test reports, supplier declarations, traceability, CE reasoning. Retain **10 years** after the last unit is placed on the market | DIY; €300–800 to have it templated once |
| 5.2.4 | **Risk assessment per SKU** | Written: hazard → exposure → mitigation → residual risk. WS-01 sheet-metal edges and anchor pull-out; OF-02 gas-spring failure and clamp slip; BG-01 railing wind load | DIY, do it properly |
| 5.2.5 | **Traceability / lot marking** | Batch code on product or packaging so a single unit can be traced and a recall bounded | Ask supplier; usually €0–0.10/unit |
| 5.2.6 | **German-language instructions and safety information** | Mandatory for the German market, enforced | €150–400 per SKU translation/proofread [EST] |
| 5.2.7 | **Incident and recall process** | Documented: who decides, who notifies (BAuA / Safety Gate), how consumers are reached, how stock is quarantined | DIY |
| 5.2.8 | **Online listing information (Art. 19)** | Seller name, postal and electronic address, product images, type/identification, warnings — in the listing itself | €0, but mandatory field completion |
| 5.2.9 | **Market surveillance cooperation** | Produce the file within the authority's deadline; a missing file can end in a market withdrawal order | — |

Deliverable 2 of this set (`de_gpsr_technical_file_template.md`) is the fillable structure for 5.2.3–5.2.7.

---

## 6. CE marking — non-applicability reasoning for the five SKUs

**CE marking is not required for any of the five SKUs.** CE is not a general safety mark; it exists only where a product falls inside the scope of a specific EU harmonisation act.

**Directives/regulations assessed and excluded:** Low Voltage 2014/35/EU · EMC 2014/30/EU · Radio Equipment 2014/53/EU · Machinery 2006/42/EC · PPE 2016/425 · Toy Safety 2009/48/EC · Medical Devices 2017/745 · Construction Products 305/2011 · Pressure Equipment 2014/68/EU.

| SKU | Product | CE? | Reasoning to write into the technical file |
|---|---|---|---|
| WS-01 | Steel pegboard set with hooks | **No** | Passive wall-mounted storage hardware, no electrical function, no moving powered parts, not a machine, not construction product. Outside every CE act's scope |
| WS-02 | Magnetic tool holder bars | **No** | Passive permanent magnets and steel strip; no supply of energy, no radio transmission, no measuring function |
| OF-01 | Aluminium laptop stand | **No** | Passive support article; no power source, no data interface, no moving mechanism requiring guarding |
| OF-02 | Gas-spring monitor arm | **No** | Passive mechanical mounting arm. The gas spring stores energy but the article is not machinery within 2006/42/EC's scope (no driven assembly, no consumer-machinery annex entry), is not electrical, and holds no radio or measuring function |
| BG-01 | Plastic balcony railing planter | **No** | Plastic garden/household article; not a construction product (no structural use in a building), no electrical parts |

**Write it, do not assume it.** One paragraph per SKU stating (a) which acts were assessed, (b) why each is out of scope, (c) what you did instead (GPSR risk assessment + test reports). That paragraph is the first thing a market-surveillance officer asks for and the first thing a competitor uses if you have marked the product without justification.

**Do not apply a CE mark.** An unjustified CE mark is itself a violation and a self-inflicted enforcement trigger.

**Optional commercial upgrade:** a voluntary GS mark or TÜV/DEKRA test report costs roughly €1,500–4,000 per SKU [EST]. It converts better in German tools and office categories. Consider it for WS-01 and OF-02 in year 2, not at launch.

---

## 7. WEEE and battery law — non-applicability

| # | Regime | Applies? | Why / what would trigger it |
|---|---|---|---|
| 7.1 | **ElektroG / WEEE registration (ear)** | **No** | None of the five SKUs is electrical or electronic equipment — no supply of energy for a function. No WEEE registration number, no take-back obligation, no marketplace WEEE field to satisfy |
| 7.2 | **BattG / battery registration + take-back** | **No** | No batteries supplied with, inside, or required by the products |
| 7.3 | **Einwegkunststofffondsgesetz (single-use plastics fund)** | **No** | SKUs are durable multi-use articles, not listed single-use plastic products |
| 7.4 | **LkSG (supply-chain due diligence)** | **No** | Threshold is 3,000 employees in Germany; not applicable to a launch-stage UG |
| 7.5 | **Watch-out** | — | Bundling an LED worklight, a USB hub, a rechargeable version of OF-01, or a battery-powered planter irrigation pump activates **ElektroG + BattG immediately**: budget €500–1,500 and 4–8 weeks [EST]. Keep the portfolio non-electrical — it is a real competitive advantage against adjacent tool/office listings |

---

## 8. Product liability

| # | Item | Detail | Cost [EST] |
|---|---|---|---|
| 8.1 | **ProdHaftG** (strict liability) | Liability for personal injury/property damage from a defective product, no fault required, no registration. Exists from the first sale | Exposure, not a fee |
| 8.2 | **§823 BGB** (negligence) | Broader than ProdHaftG; a missing risk assessment or missing German instructions is itself evidence of negligence | Exposure |
| 8.3 | **Produkthaftpflicht insurance** | **Effectively mandatory.** Otto asks for it; Kaufland and Amazon ask when a claim arises | €300–600/yr for €3–5m cover [EST] |
| 8.4 | **Recall-cost extension (Rückrufkosten)** | Covers getting product back and communicating. Worth it for OF-02 and WS-01 | +€100–250/yr |
| 8.5 | **Supplier indemnity** | Written indemnity + product liability insurance certificate from the factory. Enforceability across borders is limited — treat as a bonus, not a control | €0 |

**What to demand in the quote:** extended product liability (erweiterte Produkthaftpflicht) covering own products and imported goods; €3–5m lump sum; recall costs included; worldwide cover **with US/Canada either included or explicitly noted as excluded** (a US exclusion is common and easy to miss); no "assembly/installation" exclusion that would void cover for a wall-mounted product; and confirmation that private-label products count as your own.

---

## 9. Insurance and service providers to quote (shortlist, not a recommendation)

| Category | Providers to request quotes from |
|---|---|
| Product liability / recall (German insurers) | Allianz, AXA, HDI, Zurich, Gothaer, Hiscox, R+V, Nürnberger [EST — all active in German Produkthaftpflicht] |
| E-commerce-specialist brokers | exali, and one independent Versicherungsmakler with marketplace-seller clients [EST] |
| Dual system (packaging) | Der Grüne Punkt, Interseroh+, Lizenzero (Landbell), Reclay, Eko-Punkt [EST] |
| Fiscal representative (only if no German entity) | Any Steuerberater/Kanzlei offering Fiskalvertretung; expect €1,500–3,000/yr [EST] |
| GPSR EU responsible person (only if no German entity) | Product compliance service providers; €200–500/yr [EST] |

Always get **two** quotes per line. Premiums for the same cover vary by more than 100% for small importers.

---

## 10. EUIPO trademark

**Route:** EU trade mark (EUTM), filed directly at EUIPO. One filing covers all 27 member states, which matters because Kaufland and Otto ship cross-border.

**Official fees (e-filing) [FACT]:** €850 for the first class, +€50 for the second, +€150 for each class from the third onward. Three classes = **€1,050**; five classes = **€1,350**. Term 10 years, renewable.

**Recommended classes for this portfolio**

| Class | Covers | Needed for |
|---|---|---|
| **6** | Common metals, hardware, metal mountings and fittings | WS-01 steel pegboard, WS-02 magnetic bars |
| **20** | Furniture, racks, non-metallic mountings, plastic goods | WS-01, OF-01, OF-02 housings, BG-01 if plastic furniture framing |
| **21** | Household/garden containers, planters, flower pots | BG-01 |
| **9** | Computer accessories, supports for computers | OF-01, OF-02 (defensive — this is where competitors file) |
| **35** | Retail and online retail services, marketplace sales | Protects the shop name as a service mark |

**Practical notes**

- File **3 classes (6, 20, 21) at €1,050** if budget is tight, and add 9 and 35 at €300 more — the marginal class cost is low relative to a refiling.
- Class 9 is included defensively, not because the products are electrical: office-hardware competitors routinely register there and use it in takedowns.
- Fees do not include an attorney. A German/EU trademark attorney charges €400–900 per filing [EST]; self-filing is realistic for a word mark with no figurative element.
- Run the clearance search **before** packaging artwork is printed (week 1). A rebrand after 3,000 printed cartons costs more than every registration in this document combined.
- Consider a **DPMA national mark** (€300 for up to 3 classes [FACT]) only if Germany is the sole market long term. For a three-marketplace, cross-border EU business, the EUTM is the correct instrument.

---

## 11. EORI, customs, import VAT deferral

| # | Item | Detail | Cost [EST] |
|---|---|---|---|
| 11.1 | **EORI number** | German EORI from the Generalzolldirektion, free, issued in days. Required for every import declaration; your customs agent cannot file without it | €0 |
| 11.2 | **Customs agent / forwarder** | Files ATLAS declarations, handles duty and import VAT. Use one agent for sea freight + clearance to keep one throat to choke | €0–150 setup, then per-declaration |
| 11.3 | **HS classification** | Indicative headings only, **confirm before your first shipment**: WS-01 → Ch. 83 (base-metal mountings) or 7326; WS-02 → 8505 (permanent magnets) or 8205; OF-01 → 7616 (other aluminium articles); OF-02 → 8302 or 7616; BG-01 → 3924/3926 (plastic household articles). A **binding tariff information (vZTA)** from the Zoll removes the argument permanently and is free | €0 (vZTA) |
| 11.4 | **Duty rates** | ~1.7% on aluminium articles, ~3.7% on steel articles, ~6.5% on plastics [EST — heading-dependent] | Inside landed cost |
| 11.5 | **Import VAT** | 19% on customs value, paid at clearance | Cash-flow item |
| 11.6 | **Import VAT deferral** | Two routes: (a) pay at clearance and reclaim in the next VAT return (cash out for 2–8 weeks [EST]); (b) apply for deferral under **Art. 23 Zollbefreiungsverordnung** so import VAT is declared in the VAT return instead of at the border. Route (b) needs a **security/guarantee** (bank guarantee or cash deposit), commonly €5,000–25,000 depending on volume [EST] | Guarantee cost ~1–2%/yr of the secured amount [EST] |
| 11.7 | **Product compliance at the border** | Customs checks CE/label/EU address on consumer goods; a missing EU address is a hold-and-inspect trigger | — |
| 11.8 | **Anti-dumping** | None of these headings sits under a measure affecting China-origin goods at the time of writing — **re-check at each order**, the list changes | — |

**Recommendation:** at launch, take route (a) and model the import VAT as working capital (19% of a €20k shipment ≈ €3.8k tied up for 4–6 weeks). Move to Art. 23 deferral once you have two shipping cycles of predictable volume, because the guarantee is only cheap when the volume is known.

---

## 12. Record-keeping

| # | Record | Retention | Basis |
|---|---|---|---|
| 12.1 | Books, invoices, VAT workings, annual accounts | **10 years** | §147 AO |
| 12.2 | Commercial correspondence, contracts, POs | 6 years | §257 HGB / §147 AO |
| 12.3 | GPSR technical file per SKU (description, risk assessment, tests, CE reasoning) | **10 years after last unit placed on market** | GPSR |
| 12.4 | Traceability / lot records and distribution lists (who received which batch) | 10 years | GPSR |
| 12.5 | Packaging volume reports to ZSVR and the dual system | Keep for the audit window — 5 years minimum [EST] | VerpackDG / PPWR |
| 12.6 | Supplier declarations, test reports, REACH/SVHC statements | 10 years, filed inside the technical file | GPSR |
| 12.7 | Insurance policies and certificates | Term + 5 years | Commercial practice |
| 12.8 | Incident/complaint log, recall records | 10 years | GPSR |

**Format:** GoBD-compliant, immutable, exportable; cloud storage is fine if the data is unalterable and retrievable within the authority's deadline. One folder per SKU, one index file at the root, everything retrievable within 24 hours — that is the operating standard, not a nice-to-have.

---

## 13. 12-week timeline

Assumes a start in **week 1 = week of 11 January 2027** [EST anchor], a non-EU founder, a German UG, stock in a German 3PL, and all three marketplaces.

| Week | Legal / entity | Tax | Product compliance | Commercial |
|---|---|---|---|---|
| **1** | Trademark clearance search; engage notary; passport/apostille prep | Shortlist 2 Steuerberater, request quotes | Buy samples; request test reports + SVHC declarations from suppliers | Finalise 5-SKU list and retail prices |
| **2** | Notarisation; HR filing submitted | Select Steuerberater; agree scope and fee | **LUCID registration** (free, do it now) | Amazon seller account application |
| **3** | Gewerbeanmeldung appointment booked | Fragebogen prepared | Dual-system quotes (2 providers) | Packaging artwork draft with manufacturer + EU address block |
| **4** | **HR extract received**; Gewerbeanmeldung filed | Fragebogen filed; USt-IdNr. applied (BZSt) | Sign dual-system contract; report initial volumes | Otto + Kaufland applications |
| **5** | IHK / BGHW letters received | — | **EORI applied**; customs agent mandate; HS headings confirmed (vZTA if unsure) | Insurance quotes (2–3) |
| **6** | Bank account live; accounting handover | **Steuernummer received** — VAT filing rhythm starts | GPSR technical file drafted for WS-01 + OF-02 (the two risk-critical SKUs) | **Trademark filed** (classes 6/20/21) |
| **7** | — | Deemed-supplier split confirmed **in writing** | Technical file for WS-02, OF-01, BG-01; risk assessments signed | Listing copy + German instructions finalised |
| **8** | — | First VAT return dry-run with Steuerberater | German instruction proofread; label artwork approved; lot marking agreed with factory | Insurance bound (€3–5m + recall) |
| **9** | — | Import VAT funding arranged | **Production order placed**; pre-shipment inspection booked | Listings built in Seller Central with LUCID + GPSR fields |
| **10** | — | — | Inspection executed; **technical file complete and indexed** for 5 SKUs | Otto/Kaufland listing drafts submitted |
| **11** | — | — | Freight booked; import declaration prepared with agent | Photography and A+ content finalised |
| **12** | — | — | **Customs clearance and inbound to 3PL**; import VAT paid | **Go-live** on Amazon.de; Otto/Kaufland in review |

**Critical path:** Handelsregister → Gewerbe → Steuernummer/USt-IdNr. → marketplace verification. Anything that slips the HR entry slips everything by the same number of days.

**Parallel-path risks:** supplier lead time (4–6 weeks) and marketplace account verification (2–6 weeks) are the two items that most often blow a 12-week plan. Start both in week 1–2, before the entity is complete, where the platform allows a provisional application.

---

## 14. Go / no-go checklist

Do not place the production order until every line is ticked. Each line is a binary: yes with evidence, or not ready.

**Entity and tax**
- [ ] Handelsregister extract in hand (not older than 3 months)
- [ ] Gewerbeschein received
- [ ] Steuernummer issued
- [ ] **USt-IdNr. certificate** received
- [ ] Steuerberater engaged, monthly fee agreed, ELSTER access delegated
- [ ] Deemed-supplier VAT treatment confirmed **in writing** for each marketplace
- [ ] Import VAT funding (or Art. 23 deferral + guarantee) in place

**Packaging**
- [ ] LUCID number issued and entered in Seller Central / Kaufland
- [ ] Dual-system contract signed, volumes estimated per SKU
- [ ] PPWR status confirmed: German establishment → no authorised representative needed; **if no German establishment → representative appointed and entered in LUCID**
- [ ] PPWR declaration of conformity / packaging material data obtained from supplier

**Product compliance**
- [ ] EU responsible person confirmed: name, postal address, email — on the label
- [ ] Manufacturer identification block on artwork (your company, not the factory)
- [ ] German instructions and safety information proofread
- [ ] Risk assessment written and signed for all 5 SKUs
- [ ] Technical file complete, indexed, retrievable in 24h
- [ ] CE non-applicability paragraph written per SKU, directives listed
- [ ] Test reports read (correct SKU, correct factory, dated, accredited lab)
- [ ] Lot/batch marking agreed with the factory
- [ ] Incident and recall process documented, one named owner
- [ ] GPSR Art. 19 listing fields populated on all three platforms

**WEEE / battery / other**
- [ ] Confirmed non-electrical: no WEEE registration, no battery scheme
- [ ] Any bundle/add-on re-checked — a light, hub or pump re-triggers ElektroG/BattG

**Insurance and IP**
- [ ] Product liability bound, €3–5m, recall costs included, US/Canada position clear
- [ ] Certificate sent to Otto / Kaufland if requested
- [ ] Trademark filed; clearance search clean for the chosen name in classes 6/20/21

**Customs**
- [ ] EORI issued
- [ ] Customs agent mandated, ATLAS tested
- [ ] HS headings confirmed per SKU (vZTA if any doubt)
- [ ] Duty + import VAT in the landed-cost model

**Operating**
- [ ] 3PL contract with lot-level inbound records
- [ ] Bookkeeping routine live (marketplace reports → ledger, monthly)
- [ ] 10-year archive structure created (one folder per SKU + index)

---

## 15. Cost summary

Same figures as `de_setup_timeline.xlsx` (which computes them from the task list by workstream). Two totals, because they answer different questions.

### 15.1 Registration and compliance core — "what being legal costs"

| Item | One-off [EST] | Recurring [EST] |
|---|---|---|
| UG formation (notary + HR + apostille/POA) | €650–1,300 | — |
| Gewerbeanmeldung | €20–60 | — |
| IHK / BGHW membership | — | €50–200/yr |
| Steuerberater (setup) | €150–350 | — |
| Steuerberater retainer (12 months) | — | €1,800–4,200/yr |
| Deemed-supplier VAT position paper | €100–200 | — |
| LUCID registration | €0 | €0 |
| Dual-system packaging licence | — | €250–600/yr (yr 1) |
| PPWR authorised representative (only if no German establishment) | — | €0–800/yr |
| PPWR declaration of conformity / packaging data | €0–300 | — |
| GPSR technical file (templating + assembly) | €300–800 | — |
| German instructions translation + proofread (5 SKUs) | €750–2,000 | — |
| Product liability + recall insurance | — | €400–850/yr |
| EUTM (3 classes, no attorney) | €1,050 | — (10-year term) |
| EORI / vZTA / customs agent setup | €0–150 | per declaration |
| Business bank | — | €0–200/yr |
| Amazon professional plan | — | €468/yr |
| **Compliance core** | **≈ €3,000–6,200** | **≈ €3,000–7,300/yr** |

### 15.2 Full launch one-off — "what the 12-week plan costs, end to end"

Adds the commercial execution items the compliance core excludes:

| Item | One-off [EST] |
|---|---|
| Samples + supplier test reports | €200–400 |
| Label artwork + lot marking setup | €0–150 |
| Pre-shipment inspection | €250–450 |
| Photography + A+ content | €400–900 |
| 3PL contract setup / inbound SOP | €0–500 |
| EUTM with attorney (instead of self-filing) | +€0–900 |
| **Full launch total (all one-off lines in the tracker)** | **≈ €3,900–9,700** |

The upper end is the "quote everything at the top of the range" case, not the expected case. Mid-point of every range ≈ **€6,800** [EST] — that is the number to put in a cash plan.

**Not in either total — plan for it as working capital:**
- Stock and freight at first order (order value + 19% import VAT, recoverable in 2–8 weeks).
- Duty (~1.7–6.5%, inside the landed-cost model, not recoverable).
- Platform referral fees (~15% on Amazon.de), PPC at 8–12% of net revenue.
- €12,500 paid-in capital if you choose a GmbH over the UG.
- Voluntary GS/TÜV testing, €1,500–4,000 per SKU, year-2 option.
- The guarantee behind an Art. 23 import-VAT deferral (~1–2%/yr of the secured amount).

---

## 16. Ten mistakes that cost the most

1. **Listing before LUCID.** Automatic de-listing, no appeal, no grace period.
2. **Putting the Chinese factory on the label with no EU address.** A GPSR breach on its own, independent of product safety.
3. **Registering LUCID as a foreign producer with no German establishment and no authorised representative.** Since 12 August 2026 that registration is defective on its face.
4. **Assuming "non-EU seller → Amazon handles my VAT".** True only for the deemed-supplier slice; once you are German-established and selling from German stock, the VAT is yours.
5. **Sticking a CE mark on a product outside CE scope.** Invents a violation where none existed.
6. **Under-licensing packaging volumes.** Fines per unit, auditable for years back.
7. **Skipping German instructions.** Grounds for removal, and evidence of negligence after an injury.
8. **Relying on the supplier's test report without reading it.** Frequently for a different SKU, a different factory, or undated.
9. **Choosing a sole trader structure to save €700.** Unlimited personal liability on wall-mounted hardware is the wrong trade.
10. **Skipping product liability insurance.** One claim exceeds the entire launch budget; the premium is a rounding error against PPC spend.

---

## 17. Source basis

- Legal requirements and dates: PPWR Regulation (EU) 2025/40 (applied 12 August 2026) and the German VerpackDG implementation; GPSR Regulation (EU) 2023/988 (applied 13 December 2024); VerpackG/LUCID (ZSVR); UStG §18/§22f; AO §147; ProdHaftG; HGB. Confirmed against ZSVR's own guidance on the authorised-representative obligation for producers without a German establishment as of 12 Aug 2026.
- Official fee schedules: EUIPO EUTM fees (€850 / +€50 / +€150 per class); DPMA; ZSVR (registration free).
- **[EST] figures** — notary and formation costs, Steuerberater fees, dual-system licence cost, insurance premiums, translation, consulting, guarantee cost — are market ranges for a launch-stage business and must be replaced with two written quotes each.
- HS headings are **indicative**. Confirm with a customs agent or obtain binding tariff information before the first shipment.

*Not legal or tax advice. Have a German lawyer review the GPSR/liability wording and a Steuerberater confirm the VAT position before your first sale.*
