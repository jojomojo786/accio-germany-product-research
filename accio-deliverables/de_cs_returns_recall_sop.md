# DE Customer Service, Returns, Warranty & Recall SOP

**Entity:** German UG (haftungsbeschränkt), own brand (working name `HALTWERK`, still a candidate to clear) · **Channels:** Amazon.de (FBA + FBM), Otto Market, Kaufland Marktplatz · **Portfolio:** WS-01 steel pegboard 38-pc · WS-02 magnetic tool bars · OF-01 aluminium laptop stand · BG-01 self-watering balcony planter (3 × 60 cm) · alternatives: OF-02/C gas-spring monitor arm, D 5-bar magnet set, E modular pegboard.

**Labels:** `[LAW]` statutory rule from general legal knowledge; this is not legal advice, so have a German lawyer check the templates once. `[POL]` marketplace policy as generally known; check it in Seller Central, Otto Partner Connect or the Kaufland Seller Portal, because policies change. `[EST]` my estimate or an internal target. No web lookup was run for this document.

---

## 0. Ten rules that matter most

1. **Answer every buyer message within 24 h, 7 days a week** `[POL]`. Amazon counts the hours on weekends too. Use a weekend rota or an inbox tool with an alert.
2. **Safety first.** Any message that mentions injury, fire, a falling object, a magnet swallowed or a pacemaker goes to **Level 3 (§8) on the same day**. Never handle it as a normal return.
3. **Do not argue statutory rights.** Within 24 months, Gewährleistung beats your "policy". Within 14 days, the Widerruf needs no reason.
4. **Get photo evidence before you spend money**, but never make the customer's legal right depend on it.
5. **Refund or replace. Do not do both.** Pick the cheaper remedy that leaves the customer whole (§4.3).
6. **Log every complaint** in the complaint register. GPSR Art. 9(9)/Art. 19 expects you to keep one `[LAW]`, and it is also your early-warning system.
7. **Never offer money for a review change,** and never ask only happy customers for reviews `[POL]`/UWG.
8. **Never push the buyer off the platform** (no direct-payment offers, no outside links in Amazon messages) `[POL]`.
9. **Use one tone:** formal *Sie*, the customer's name, a solution in the first two sentences, no blame.
10. **Every Friday, run a 15-minute CS review:** open tickets, return reasons, metrics (see the checklist workbook).

---

## 1. Roles and service levels

| Role | Who (UG with 1–2 people) | Owns |
|---|---|---|
| **CS Agent** | Founder or VA (German C1) | Inboxes on all 3 channels, templates, returns, A-to-z and chargeback replies |
| **Ops Lead** | Founder | Refund >€50, replacements, 3PL instructions, supplier claims |
| **Safety Officer (PSB)** | Founder (named in the technical file) | Safety incidents, GPSR notifications, recalls, authority contact |
| **External** | Lawyer (IP/UWG), insurer (Produkthaftpflicht), 3PL | Legal letters, claims, stock quarantine |

| Item | SLA (internal target) | Platform expectation |
|---|---|---|
| First response to a buyer message | **< 12 h** on working days, < 24 h on weekends `[EST]` | Amazon: < 24 h, ≥ 90 % `[POL]`; Otto and Kaufland: < 24 h on working days `[POL — verify]` |
| Damaged/missing-part replacement dispatched | ≤ 2 working days `[EST]` | — |
| Return authorised (FBM / Otto / Kaufland) | ≤ 24 h | Amazon FBM: prepaid-return and auto-authorisation rules apply `[POL]` |
| Refund after the return arrives | ≤ 2 working days `[EST]` | **≤ 14 days after the Widerruf** `[LAW]` |
| Warranty decision | ≤ 5 working days `[EST]` | "Angemessene Frist" `[LAW]` |
| A-to-z claim or chargeback reply | < 24 h | Amazon: 72 h before an automatic decision `[POL]` |
| Safety incident triage | **same day** | GPSR: notify "without undue delay" `[LAW]` |
| Review response (Otto/Kaufland public; Amazon only via comment/request rules) | ≤ 48 h | — |

---

## 2. Ticket triage: classify every message in 30 seconds

| Code | Trigger words (DE/EN) | Route | Template |
|---|---|---|---|
| **T1 Delay** | *wo bleibt, noch nicht angekommen, Sendungsverfolgung* / where is | CS Agent | §3.1 |
| **T2 Damaged** | *beschädigt, verbogen, gerissen, Delle* / damaged, cracked | CS Agent | §3.2 |
| **T3 Missing parts** | *fehlt, unvollständig, Schrauben, Dübel* / missing | CS Agent | §3.3 |
| **T4 Return** | *zurückschicken, Widerruf, gefällt nicht* / return | CS Agent | §3.4 |
| **T5 Warranty / defect** | *defekt, hält nicht, kaputt nach Wochen, Magnet schwach, undicht* | CS Agent → Ops | §3.5 |
| **T6 SAFETY** | *verletzt, Schnitt, heruntergefallen, Kind, verschluckt, Herzschrittmacher, eingeklemmt* / injury, fell | **Safety Officer, same day** | §3.6 + §6 |
| **T7 Legal / IP / authority** | *Abmahnung, Anwalt, Behörde, Marktüberwachung* | Safety Officer + lawyer | none; do not reply before review |
| **T8 Pre-sale question** | *passt das, Maße, Belastbarkeit* | CS Agent | answer from listing specs only |

**SKU-specific red flags `[EST]` (from the risk analysis in `de_product_specs_qc.xlsx` / `de_gpsr_technical_file_template.md`):**

| SKU | Treat as T6 (safety) if… | Likely T5 (quality) |
|---|---|---|
| WS-01 pegboard | Board or hooks came off the wall; cut on an edge | Hooks bend, paint chips, anchors missing |
| WS-02 magnet bars | A tool fell from the bar; a pinch injury; a question about a medical implant; a child swallowed a loose magnet | Holding force below the claim, a loose end cap |
| OF-01 laptop stand | Stand collapsed with a laptop on it; tipped over | Wobble, silicone pad came off, hinge stiff |
| BG-01 planter | Box fell from the railing (a falling object over a public pavement is a third-party risk) | Leaks, cracks after frost, UV fading |
| OF-02 / alt. C monitor arm | The gas spring released suddenly, a finger was trapped, the arm fell | Arm drifts and does not hold its position |

---

## 3. Customer-service templates (DE first, EN second)

Placeholders: `{Name}`, `{Bestellnr}`, `{SKU}`, `{Datum}`. Sign every message as **"Ihr HALTWERK-Kundenservice"**. On Amazon, use **no links, no logos, no marketing** in buyer messages `[POL]`.

### 3.1 Order delay / Lieferverzögerung
**DE**
> Guten Tag {Name},
> vielen Dank für Ihre Nachricht zu Bestellung {Bestellnr}. Ihr Paket ist laut Sendungsverfolgung bei {Versanddienstleister} unterwegs; die voraussichtliche Zustellung ist am {Datum}.
> Sollte das Paket bis {Datum + 2 Werktage} nicht bei Ihnen sein, melden Sie sich bitte kurz – wir senden Ihnen dann umgehend Ersatz oder erstatten den vollen Kaufpreis, ganz wie Sie möchten.
> Wir entschuldigen uns für die Wartezeit.
> Freundliche Grüße – Ihr HALTWERK-Kundenservice

**EN**
> Hello {Name}, thank you for your message about order {Order no.}. Tracking shows your parcel with {carrier}, expected on {date}. If it has not arrived by {date + 2 working days}, just let us know and we will send a replacement or refund in full, whichever you prefer. Sorry for the wait. Kind regards, HALTWERK Customer Service

*FBA:* Amazon owns delivery. Tell the buyer to use "Bestellung verfolgen" and point them to Amazon customer service if the parcel is lost. Do not refund out of your own pocket.

### 3.2 Damaged item / Transportschaden
**DE**
> Guten Tag {Name},
> es tut uns leid, dass Ihr {Produkt} beschädigt angekommen ist – das sollte nicht passieren.
> Damit wir sofort helfen und den Schaden beim Versanddienstleister melden können, senden Sie uns bitte ein bis zwei Fotos von Artikel und Verpackung. Danach schicken wir Ihnen **innerhalb von 2 Werktagen kostenfrei Ersatz** – den beschädigten Artikel müssen Sie nicht zurücksenden, sofern wir nichts anderes mitteilen.
> Alternativ erstatten wir Ihnen gern den vollen Kaufpreis.
> Freundliche Grüße – Ihr HALTWERK-Kundenservice

**EN**
> Hello {Name}, we're sorry your {product} arrived damaged. Please send one or two photos of the item and the box so we can file the carrier claim. We will then ship a free replacement within 2 working days; you don't need to return the damaged item unless we tell you otherwise. A full refund is also fine if you prefer. Kind regards, …

*Rule `[EST]`:* "keep it, no return needed" if the return label plus handling would cost more than 40 % of the COGS. That applies to all four SKUs.

### 3.3 Missing parts / Fehlende Teile
**DE**
> Guten Tag {Name},
> vielen Dank für Ihren Hinweis und Entschuldigung für die Unannehmlichkeit. Bitte nennen Sie uns kurz, welche Teile fehlen (am einfachsten mit der Teilenummer aus der Anleitung, Seite {x}, oder einem Foto des Inhalts).
> Wir senden die fehlenden Teile **innerhalb von 2 Werktagen kostenfrei** per Brief/Päckchen an Ihre Lieferadresse. Möchten Sie lieber ein komplett neues Set oder eine Rückerstattung, ist das selbstverständlich auch möglich.
> Freundliche Grüße – Ihr HALTWERK-Kundenservice

**EN**
> Hello {Name}, thanks for letting us know, and sorry for the trouble. Please tell us which parts are missing (part number from page {x} of the manual, or a photo). We'll post them free of charge within 2 working days. If you'd prefer a complete new set or a refund, that's absolutely fine too. Kind regards, …

*Ops:* keep a **spare-parts kit per SKU** at the 3PL (hooks, anchors, screws, end caps, silicone pads, clamp bolts). Each kit costs about €0.50–1.50 `[EST]` and saves a full replacement worth €8–15. Log every case against a supplier claim: **3 or more cases of the same missing part per 100 units = a packing-line defect → raise it with the supplier.**

### 3.4 Return request / Widerruf / Rückgabe
**DE**
> Guten Tag {Name},
> selbstverständlich können Sie Ihre Bestellung {Bestellnr} zurückgeben. {Amazon: Bitte starten Sie die Rücksendung über „Meine Bestellungen" – das Etikett wird automatisch erstellt. | Otto/Kaufland: Das Rücksendeetikett finden Sie anbei / im Kundenkonto.}
> Bitte senden Sie den Artikel möglichst vollständig und gut verpackt zurück. Sobald die Rücksendung bei uns eingegangen ist, erstatten wir den Kaufpreis innerhalb von 2 Werktagen über die ursprüngliche Zahlungsart.
> Dürfen wir fragen, was nicht gepasst hat? Ihr Hinweis hilft uns, das Produkt zu verbessern.
> Freundliche Grüße – Ihr HALTWERK-Kundenservice

**EN**
> Hello {Name}, of course you can return order {Order no.}. {Start the return via "Your Orders" / the label is attached.} Please send the item back complete and well packed. We'll refund within 2 working days of receiving it, to your original payment method. May we ask what didn't work for you? It helps us improve the product. Kind regards, …

### 3.5 Warranty claim / Gewährleistung (defect after use)
**DE**
> Guten Tag {Name},
> vielen Dank für Ihre Nachricht und entschuldigen Sie bitte den Ärger mit Ihrem {Produkt}.
> Damit wir den Mangel schnell beheben können, senden Sie uns bitte: (1) die Bestellnummer, (2) ein Foto bzw. kurzes Video des Mangels, (3) eine kurze Beschreibung, wie und wo das Produkt montiert/genutzt wurde.
> Ihre gesetzlichen Gewährleistungsrechte bleiben davon selbstverständlich unberührt. Nach Prüfung bieten wir Ihnen **kostenfreien Ersatz** an; ist das nicht möglich, erstatten wir den Kaufpreis.
> Freundliche Grüße – Ihr HALTWERK-Kundenservice

**EN**
> Hello {Name}, thank you for your message, and sorry for the trouble with your {product}. To fix this quickly, please send (1) the order number, (2) a photo or short video of the defect, (3) a short note on how and where it was installed/used. Your statutory warranty rights are of course unaffected. After review we'll send a free replacement or, if that isn't possible, refund the purchase price. Kind regards, …

### 3.6 Safety incident / Sicherheitsvorfall (first reply, same day)
**DE**
> Guten Tag {Name},
> vielen Dank, dass Sie uns sofort informiert haben. Zunächst: Wir hoffen, dass es Ihnen gut geht. **Bitte verwenden Sie das Produkt bis auf Weiteres nicht mehr** und bewahren Sie es – einschließlich Verpackung, Befestigungsmaterial und Anleitung – auf.
> Damit wir den Vorfall sorgfältig prüfen können, bitten wir Sie um folgende Angaben:
> 1. Was genau ist passiert (Datum, Ablauf)? 2. Wurde jemand verletzt? Falls ja, wie? 3. Fotos des Produkts und der Montagestelle (Wandart, Dübel, Geländer). 4. Charge/Lot-Nummer vom Etikett (falls vorhanden).
> Wir erstatten Ihnen den Kaufpreis unabhängig vom Ergebnis der Prüfung umgehend und holen das Produkt kostenfrei bei Ihnen ab. Ihr persönlicher Ansprechpartner ist {Name, Telefon/E-Mail}.
> Freundliche Grüße – {Name}, Produktsicherheit HALTWERK

**EN**
> Hello {Name}, thank you for telling us right away. First of all, we hope you are okay. Please stop using the product for now and keep it, including packaging, fixings and manual. To investigate properly, please tell us: 1. what happened (date, sequence); 2. whether anyone was injured and how; 3. photos of the product and the mounting point (wall type, anchors, railing); 4. the batch/lot number from the label, if present. We'll refund you right away regardless of the outcome and collect the product free of charge. Your personal contact is {name, phone/email}. Kind regards, {Name}, Product Safety HALTWERK

**Never write in a safety reply:** "Montagefehler", "Ihre Schuld", "Das ist noch nie passiert", "Wir übernehmen die volle Haftung", or any figure for compensation. **Do not admit liability.** Pass the case to the insurer (§6.4).

---

## 4. Returns workflow and cost control

### 4.1 Legal and policy frame

| Topic | Rule | Source |
|---|---|---|
| Right of withdrawal (B2C) | **14 days from receipt**, no reason needed; extends by up to 12 months if the Widerrufsbelehrung is missing or wrong | `[LAW]` §§ 312g, 355, 356 BGB |
| Refund timing | Within 14 days of the withdrawal notice, including **standard** outbound shipping; you may withhold it until the goods are back or proof of dispatch is provided | `[LAW]` § 357 BGB |
| Return shipping cost | Consumer pays **only if informed in advance**; marketplaces often override this with free returns | `[LAW]` § 357(5) BGB |
| Loss of value (Wertersatz) | You can deduct for use beyond testing, e.g. a pegboard drilled and mounted, or a planter used with soil. Document it with photos; partial refund only | `[LAW]` § 357a BGB |
| B2B buyers | No withdrawal right; Gewährleistung can be limited in the B2B terms | `[LAW]` |
| **Amazon.de** | 30-day return window (extended at Christmas); prepaid return labels; FBA returns are handled by Amazon | `[POL]` |
| **Otto Market** | Otto sets the customer-facing return terms, usually **30 days and free return shipping**, and expects a German return address | `[POL — verify contract]` |
| **Kaufland** | Statutory 14 days minimum; the seller sets the terms and German return address in the Seller Portal | `[POL — verify]` |

### 4.2 Workflow: return receipt → decision (3PL + CS)

```
Return created → 3PL receives → grade within 48 h → CS refunds within 2 WD → disposition → log reason code → weekly review
```

| Grade | Definition | Disposition | Recovery `[EST]` |
|---|---|---|---|
| **A – Unopened / like new** | Seal intact or complete and unused | Restock as new | ~100 % |
| **B – Opened, complete, no marks** | Packaging damaged, product fine | Repack (spare box) → sell as new if the law allows, otherwise "Amazon Warehouse"/B-Ware at -20–30 % | 70–80 % |
| **C – Used / incomplete / marked** | Mounting holes, soil, scratches | Refurbish from the spare-parts kit → B-Ware; else harvest parts | 20–40 % |
| **D – Defective / safety-relevant** | Matches a T5/T6 failure mode | **Quarantine** (do not resell), photo, keep for supplier claim/investigation, then recycle | 0 % (claim against supplier) |

**FBA:** turn on **automatic removals** of "unfulfillable" stock to the 3PL each month. Spot-check whatever Amazon marks "sellable" (customer-damaged units do get restocked) and claim FBA reimbursements for returns that never arrived within 45 days `[POL — verify window]`.

### 4.3 Cost-control rules `[EST]`

| Rule | Trigger | Action |
|---|---|---|
| **Returnless refund** | Returning costs (label + handling + regrading) > ~40 % of COGS, or the item is grade C/D anyway | Refund/replace and let the customer keep or dispose of the item. Good candidates: BG-01, WS-02, OF-01 |
| **Parts not products** | Missing or broken accessory | Post the part (~€1.80 Warensendung/Brief) rather than a full set |
| **Partial refund offer** | Cosmetic issue, product works | Offer 15–25 % *first* as an option, **never as the only option** (statutory rights stay intact) |
| **Return-reason pareto** | Weekly | Top 2 reasons per SKU → fix the listing (dimensions, compatibility, rail diameter) or the product |
| **Return-rate ceilings** | From the testing plan: model rate × 1.25. Delist trigger > 15 % | 2 weeks above the ceiling → root cause; supplier claim if it is a defect |
| **Supplier claim** | Defect rate > AQL tolerance in the PO terms | Debit note under the PO quality clause (`de_po_terms_checklist.xlsx`) |

**Target return rates `[EST]`** (home/hardware benchmark, calibrate after 90 days): WS-01 ≤ 5 %, WS-02 ≤ 4 %, OF-01 ≤ 6 % (fit and wobble complaints), BG-01 ≤ 6 % (rail-fit complaints), monitor arm ≤ 8 %.

### 4.4 Return reason codes (use them on all channels)
`R1` no longer needed · `R2` does not fit (rail/wall/laptop size) · `R3` not as described · `R4` damaged in transit · `R5` missing parts · `R6` defect/quality · `R7` safety concern → T6 · `R8` wrong item sent · `R9` other.

---

## 5. Warranty & statutory rights (Gewährleistung vs. Garantie)

| Point | Rule `[LAW]` | What it means for us |
|---|---|---|
| **Duration** | **24 months** from delivery for new goods sold to consumers (§ 438 BGB). Cannot be shortened B2C | Every listing, insert and the T&Cs must say "gesetzliche Gewährleistung" |
| **Burden of proof** | For **12 months** after delivery the defect is presumed to have existed at delivery (§ 477 BGB) | Months 1–12: assume it is our defect. Months 13–24: we may ask for evidence, but be pragmatic below €30 |
| **Remedy order** | The customer chooses repair **or** replacement (Nacherfüllung, § 439). Price reduction/withdrawal only if that fails or is refused | For low-value SKUs, replacement is nearly always cheapest. Refund if out of stock |
| **Costs** | Seller bears shipping, labour and material for the remedy; in some cases also removal/installation costs (§ 439(3)) | Relevant for WS-01/BG-01 mounting. Prefer replacement + spare parts over a technician |
| **Who is liable** | The **seller** (you), not Amazon/Otto/Kaufland, and not the factory | Recover from the supplier under the PO quality clause (Rückgriff, § 445a BGB, applies within the EU; the CN supplier relationship depends on the contract) |
| **Guarantee (Garantie)** | Voluntary, *in addition*; must state the content, duration, territory, guarantor name/address, and that statutory rights are unaffected (§ 479 BGB) | Optional: a "5 Jahre HALTWERK-Garantie" on WS-01/WS-02 is cheap marketing, but only if the defect rate is proven < 2 % `[EST]` |
| **Product liability** | ProdHaftG: strict liability for personal injury/property damage, 10-year long-stop; the importer/own-brander is the manufacturer | Covered by Produkthaftpflicht (see `de_legal_setup_playbook.md` §8.3) |

**Warranty decision tree:**
1. Is it within 24 months? If no, use goodwill only (≤ €10 part or 20 % voucher `[EST]`).
2. Does it involve injury or damage to property/third parties? If yes → **§6, stop the warranty flow.**
3. Within 12 months → replacement without debate. Months 13–24 → ask for a photo or video; if it is plausibly a manufacturing defect → replace; if it is clearly misuse (overload, wrong anchors against the manual) → explain politely and offer goodwill.
4. Out of stock → full refund.
5. Log the case in the complaint register. Same failure mode ≥ 3 times per 100 units sold → CAPA with the supplier.

---

## 6. Product safety incident & recall process (GPSR)

**Legal frame `[LAW]`:** Regulation (EU) 2023/988 (GPSR), applicable since 13 Dec 2024. Germany's ProdSG gives the enforcement framework. Market surveillance is run by the *Länder* authorities (Gewerbeaufsicht/Arbeitsschutz). BAuA is the federal coordinator and contact point. As the own-brand importer, **the UG is the manufacturer and the responsible economic operator** (Art. 3(8), Art. 16).

Key duties:
- **Art. 9(8)/(9) & Art. 19:** run accessible communication channels, investigate complaints, keep an internal register of complaints, recalls and corrective actions, and inform distributors.
- **Art. 9(8) / Art. 20:** if a product is or may be dangerous → take corrective action immediately and **notify the market-surveillance authorities via Safety Business Gateway**. For **accidents** (serious health damage or death), notify **without undue delay**.
- **Art. 35–36:** a recall must use direct notice to identifiable customers, plus a **recall notice** with the mandatory content (heading "Produktrückruf", product description with picture, hazard, what to do, remedy, contact). No words that understate the risk ("freiwillig", "vorsorglich", "geringes Risiko", "in seltenen Fällen", "kein Grund zur Sorge"…).
- **Art. 37:** the remedy offered must be at least **one of: repair, replacement, or refund of at least the purchase price**. It must be free of charge, and the consumer must not bear unreasonable inconvenience.
- **Art. 22(12):** online marketplaces must cooperate and pass recall notices to buyers. Expect Amazon, Otto and Kaufland to contact you and to suppress listings.

### 6.1 Severity classes `[EST — internal]`

| Class | Example | Response time | Notify authority? | Listing |
|---|---|---|---|---|
| **S0 – No hazard** | Cosmetic defect | Normal T5 | No | Live |
| **S1 – Isolated, minor** | Single bent hook, no injury, misuse likely | 48 h investigation | No; log only | Live |
| **S2 – Potential hazard** | ≥ 2 similar reports of the board coming off the wall, the stand collapsing or the planter detaching; no injury yet | **24 h**: stop sales on that lot/SKU, start the root-cause analysis | **Likely yes** if a risk is confirmed. Decide within 3 working days, with lawyer/insurer | **Pause** (set stock 0 / deactivate) |
| **S3 – Injury / serious risk** | Any injury; an object fell over a public space; a child swallowed a magnet; gas spring failure | **Same day** | **Yes**, without undue delay, through Safety Business Gateway | **Stop immediately**, all channels |

### 6.2 Incident workflow

| Step | Time | Action | Owner |
|---|---|---|---|
| 1 | 0–4 h | Send the T6 reply (§3.6), open the incident record (ID `INC-YYYY-NN`), secure evidence, refund the customer | CS → Safety Officer |
| 2 | ≤ 24 h | Classify (S0–S3). Pull the complaint register: same SKU/lot/failure mode? Check sales volume and units in the field per lot | Safety Officer |
| 3 | ≤ 24 h (S2/S3) | **Stop sales:** FBA → set the listing inactive / create a removal order for that lot; Otto/Kaufland → stock 0; 3PL → quarantine the lot | Ops Lead |
| 4 | ≤ 48 h | **Inform the insurer** (Produkthaftpflicht; check the notification clause) and, for S3, the lawyer. Inform the supplier and request their production and QC records | Safety Officer |
| 5 | ≤ 72 h | Risk assessment using the EU Safety Gate RAG method (hazard × probability → severity). Re-test retained samples (load, pull-out, holding force) | Safety Officer + test lab |
| 6 | S3: without delay; S2: after risk confirmation | **Authority notification** via the EU **Safety Business Gateway**, which reaches the competent German authority. Use the template in §6.5 | Safety Officer |
| 7 | Decision | Corrective action: (a) a safety notice/instruction update, (b) a field fix (e.g. ship heavier-duty anchors), (c) withdrawal from the supply chain, or (d) **recall** from consumers | Safety Officer + lawyer |
| 8 | Recall launch | Direct notice to all identifiable buyers (Amazon Buyer–Seller Messaging, Otto/Kaufland order messages); recall notice on the brand website; inform the marketplaces through their product-safety contact channel | CS + Ops |
| 9 | Running | Track the response rate (target ≥ 50 % of units in the field `[EST]`); send a reminder after 2 weeks; report progress to the authority on request | Ops |
| 10 | Close | CAPA with the supplier, update the technical file (risk analysis, instructions, test reports), lessons learned. **Keep records for 10 years** (technical file) | Safety Officer |

**Traceability prerequisite:** print a **lot/batch number** (e.g. `L2701-WS01` = 2027, PO 01) on every product or inner label. Without it, a recall has to cover *every unit ever sold*.

### 6.3 Customer recall notice: GPSR Art. 36 structure (DE)

> **PRODUKTRÜCKRUF – Sicherheitsrisiko: {Gefahr, z. B. „Absturzgefahr"}**
>
> **Produkt:** HALTWERK {Produktname}, {Modell/SKU}, Chargen {L…–L…}, verkauft von {Zeitraum} über Amazon.de, OTTO und Kaufland. *[Produktfoto]* – Die Chargennummer finden Sie {Fundort, z. B. auf dem Etikett an der Rückseite}.
>
> **Gefahr:** {Konkrete Beschreibung, z. B. „Die Halterung kann sich bei Belastung vom Geländer lösen. Der Balkonkasten kann herabfallen und Personen verletzen."}
>
> **Was Sie tun sollten:** Bitte verwenden Sie das Produkt **sofort nicht mehr**, {z. B. „nehmen Sie es vom Geländer ab"} und bewahren Sie es sicher auf.
>
> **Abhilfe:** Sie erhalten **kostenlos** {Ersatz / Reparaturset / Erstattung des vollen Kaufpreises}. Eine Rücksendung ist {kostenfrei / nicht erforderlich}.
>
> **Kontakt:** {Telefon, kostenfrei}, {E-Mail}, {Web-URL} – Mo–Fr 9–18 Uhr.
> {Firma UG (haftungsbeschränkt), Adresse}
>
> Wir entschuldigen uns für die Unannehmlichkeiten.

**EN (for the English-language Amazon notice)**
> **PRODUCT RECALL – Safety risk: {hazard}.** Product: HALTWERK {name}, {model}, batches {…}, sold {period} on Amazon.de, OTTO and Kaufland. Hazard: {…}. What to do: stop using the product immediately and {…}. Remedy: free {replacement / repair kit / full refund}; return is {free / not needed}. Contact: {…}.

### 6.4 Insurer first-notice email (DE)
> Betreff: Schadenmeldung / Vorsorgliche Meldung – Police {Nr.} – {Produkt}, Vorfall vom {Datum}
> Sehr geehrte Damen und Herren, wir melden vorsorglich einen möglichen Produkthaftpflichtfall. Produkt: {…}; Vorfall: {Kurzbeschreibung, ohne Schuldanerkenntnis}; Personen-/Sachschaden: {ja/nein, Art}; ergriffene Maßnahmen: {Verkaufsstopp, Erstattung}; Anspruchsteller: {Name, falls bekannt}. Bitte teilen Sie uns mit, ob Sie einen Ansprechpartner/Gutachter benennen. Mit freundlichen Grüßen …

### 6.5 Authority notification: content checklist (Safety Business Gateway)
Business Gateway forms are structured. Have these ready:
- [ ] Notifier: UG name, address, HRB, contact person, role (manufacturer/importer per Art. 3)
- [ ] Product: name, brand, model/SKU, **EAN/GTIN**, lot numbers, photos, description, customs tariff number
- [ ] Origin: CN, manufacturer (factory) name and address from the technical file
- [ ] Units: imported, sold per country (DE, plus any cross-border shipments via Amazon EU), still in stock
- [ ] Distribution: Amazon.de, Otto, Kaufland; marketplace sale period
- [ ] Hazard type (injury / falling object / entrapment / magnet ingestion), accident description, injury severity
- [ ] Risk assessment (RAG method) and test results
- [ ] Corrective measures taken / planned, with dates; recall notice draft; remedy
- [ ] Contact for authority follow-ups (respond to authority requests within their deadline, typically days)

**Authority covering letter (DE, if the authority asks for documents):**
> Sehr geehrte Damen und Herren, bezugnehmend auf unsere Meldung vom {Datum} im Safety Business Gateway (Ref. {…}) übersenden wir Ihnen anbei: technische Dokumentation (Risikoanalyse, Prüfberichte {…}), EU-/Konformitätsunterlagen soweit anwendbar, Verkaufs- und Bestandsdaten je Charge, Entwurf der Rückrufmitteilung sowie den Maßnahmenplan. Für Rückfragen steht Ihnen {Name, Tel.} zur Verfügung. Mit freundlichen Grüßen …

### 6.6 Recall cost estimate `[EST]` (for insurer and budget)

| Scenario (one SKU, one lot of 500 units, ~60 % sold) | Low | High |
|---|---|---|
| Customer remedy (refund at ~€25–45 ASP × 300 × response 50–80 %) | €3.8k | €10.8k |
| Logistics (collection labels, disposal) | €0.5k | €2k |
| Testing, lawyer, translation | €1.5k | €5k |
| Lost stock (quarantined 200 units × landed cost) | €1k | €3k |
| **Total** | **~€7k** | **~€21k** |

→ Check that the Produkthaftpflicht policy **includes recall costs** (Rückrufkostenversicherung). The standard policy often excludes them.

---

## 7. Complaints, reviews and review responses (German)

**Rules `[POL]/[LAW]`:** respond factually; no personal data; no incentive or deletion request in exchange for anything; on Amazon, use only **"Request a Review"** or the compliant Buyer–Seller template (no sentiment filtering). Otto and Kaufland show public seller replies, so respond to every ≤ 3★ review within 48 h. If a review is about the **carrier or the marketplace** and not the product, report it for removal via the channel tools rather than arguing.

| Situation | Reply template (DE) |
|---|---|
| **1–2★ defect** | „Guten Tag, vielen Dank für Ihre ehrliche Bewertung – das entspricht nicht unserem Anspruch. Bitte melden Sie sich über die Bestellübersicht bei uns; wir senden Ihnen umgehend kostenfreien Ersatz oder erstatten den Kaufpreis. Ihr HALTWERK-Team" |
| **Damaged in transit** | „Das tut uns leid – der Artikel wurde offenbar beim Transport beschädigt. Wir haben die Verpackung inzwischen verstärkt. Bitte kontaktieren Sie uns über Ihre Bestellung, wir kümmern uns sofort um Ersatz. Ihr HALTWERK-Team" |
| **Does not fit (rail/wall/laptop)** | „Danke für den Hinweis. Der {Produkt} passt für {Geländer 40–80 mm / Notebooks 11–16 Zoll}; wir haben die Maßangaben im Angebot deutlicher hervorgehoben. Eine Rückgabe ist selbstverständlich kostenfrei möglich. Ihr HALTWERK-Team" |
| **Installation/misuse** | „Danke für Ihre Rückmeldung. Für Trockenbau empfehlen wir die beiliegenden Hohlraumdübel (Anleitung S. {x}); die angegebene Traglast gilt nur bei korrekter Montage. Gerne helfen wir Ihnen persönlich weiter – schreiben Sie uns über Ihre Bestellung. Ihr HALTWERK-Team" |
| **Mentions injury / danger** | Short public reply: „Das tut uns sehr leid. Bitte kontaktieren Sie uns umgehend über Ihre Bestellung, damit wir den Vorfall prüfen können." **Then T6 internally.** Never discuss details publicly |
| **Positive 4–5★** | „Vielen Dank für die tolle Bewertung – viel Freude mit Ihrer neuen {Werkzeugwand}! Ihr HALTWERK-Team" (Otto/Kaufland only; keep it short and vary the wording) |
| **Suspected fake/competitor review** | No public reply. Report it via the channel's abuse form with evidence (no order match, identical wording) |

**Formal complaint letter (not a review):** acknowledge within 24 h, give a solution within 5 working days, and log it in the register. Where legally required, mention the EU ODR platform / VSBG statement on the website imprint `[LAW — verify current status; ODR platform being discontinued 2025]`.

---

## 8. Escalation matrix

| Level | Trigger | Owner | Max time | Action |
|---|---|---|---|---|
| **L1** | Standard T1–T4, T8 | CS Agent | 24 h | Template + resolve |
| **L2** | Refund > €50 · 2nd contact on the same issue · negative-feedback threat · A-to-z / Otto/Kaufland claim · warranty month 13–24 dispute | Ops Lead | 24 h | Approve a goodwill remedy; respond to the claim with evidence |
| **L3** | **Any T6 safety report** · same defect ≥ 3 / 100 units · ODR > 0.7 % · Account Health "At Risk" · policy warning | Safety Officer / Founder | **Same day** | §6 incident workflow; account health action plan |
| **L4** | Injury, authority letter, recall decision, Abmahnung, IP complaint, account suspension | Founder + lawyer + insurer | **Same day**; respond to the authority or court within its deadline | Legal review, notification, Plan of Action |

**Contact sheet (fill in):** lawyer {…} · insurer claims line {…} · 3PL account manager {…} · supplier QC contact {…} · test lab {…} · Amazon SPS/Account Health {…} · Otto Partner Support {…} · Kaufland Seller Support {…}.

---

## 9. Complaint & incident register: minimum fields (GPSR Art. 9/19)
`Case ID · date received · channel · order no. · SKU · lot · category (T1–T7) · reason code (R1–R9) · description · injury Y/N · severity (S0–S3) · photos link · remedy · cost € · root cause · supplier claim ref · closed date · CAPA ref`. Review it weekly; sum it monthly per SKU/lot. **Keep records for 10 years `[EST — align with the technical file retention]`.**

---

## 10. Setup checklist (before the first sale)
- [ ] Template library loaded on all 3 channels (DE + EN); signatures set
- [ ] 24 h weekend coverage (rota or VA) + phone alert for keywords *verletzt / gefährlich / Unfall*
- [ ] German return address (3PL) registered on Otto and Kaufland; Amazon FBM return settings
- [ ] Widerrufsbelehrung + Muster-Widerrufsformular + warranty text in the T&Cs/imprint (lawyer-checked)
- [ ] Lot numbers on products/labels; lot ↔ order mapping at the 3PL
- [ ] Spare-parts kits per SKU at the 3PL
- [ ] Complaint/incident register (sheet) created
- [ ] Safety Business Gateway account / login prepared, and the Safety Officer named in the technical file
- [ ] Produkthaftpflicht **with recall cost cover** confirmed in writing
- [ ] Brand-site page `/produktsicherheit` ready for recall notices (can stay unpublished until needed)

*Companion file: `de_account_health_checklist.xlsx` (metrics, warnings, listing-suppression triggers, appeal documents, monthly audit).*
