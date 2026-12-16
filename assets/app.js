/* Germany Product Research — visual dashboard */
(function () {
  const D = window.RESEARCH_DATA;
  if (!D) return;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const eur = (n, d = 0) => '€' + Number(n).toLocaleString('en-IE', { minimumFractionDigits: d, maximumFractionDigits: d });
  const eur2 = (n) => '€' + Number(n).toLocaleString('en-IE', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const int = (n) => Number(n).toLocaleString('en-IE');
  const signed = (n) => (n > 0 ? '+' : '−') + '€' + Math.abs(n).toLocaleString('en-IE');

  /* ---------- Hero stats ---------- */
  $('#stats-strip').innerHTML = D.stats.map(s => `
    <div class="stat"><b>${esc(s.value)}</b><span>${esc(s.label)}</span><small>${esc(s.sub)}</small></div>
  `).join('');

  /* ---------- Decision ---------- */
  const dec = D.decision;
  $('#verdict-title').textContent = 'Fund D + C only — MOQ-level launch';
  $('#verdict-sub').textContent = dec.verdictSub;
  $('#killed-chips').innerHTML = dec.killed.map(k => `<span class="chip">✕ ${esc(k)}</span>`).join('');
  $('#decision-skus').innerHTML = dec.skus.map(s => `
    <article class="sku-card">
      <div class="sku-top">
        <div class="sku-head"><span class="sku-code">${esc(s.code)}</span><div><div class="sku-name">${esc(s.name)}</div><div class="sku-short">${esc(s.short)}</div></div></div>
        <span class="pill ${s.verdict === 'GO' ? 'pill-green' : 'pill-amber'}">${esc(s.verdict)}</span>
      </div>
      <p class="sku-why">${esc(s.why)}</p>
      <div class="sku-risks"><b>Watch:</b> ${esc(s.risks)}</div>
      <div class="sku-metrics">
        <div><b>${eur2(s.retail)}</b><span>Retail</span></div>
        <div><b>${eur2(s.landed)}</b><span>Landed</span><small>Task 13 est.</small></div>
        <div><b>${s.cm_500}–${s.cm_1000}%</b><span>CM net</span><small>500 / 1,000 units</small></div>
        <div><b>${s.score.toFixed(2)}</b><span>Score / 5</span><small>Supplier: ${esc(s.supplier.split(' (')[0])}</small></div>
      </div>
    </article>
  `).join('');
  $('#conditions').innerHTML = dec.conditions.map(c => `<li>${esc(c)}</li>`).join('');
  $('#conflicts').innerHTML = dec.conflicts.map(c => `<div class="conflict"><b>${esc(c.title)}</b><span>${esc(c.body)}</span></div>`).join('');

  /* ---------- Portfolio ---------- */
  const verdictClass = v => {
    if (/^GO$|Conditional GO/.test(v)) return 'pill-green';
    if (/Conditional|Thin/.test(v)) return 'pill-amber';
    return 'pill-red';
  };
  const pFilters = [
    { id: 'all', label: 'All 10' },
    { id: 'go', label: 'GO / Conditional GO' },
    { id: 'cond', label: 'Conditional / Thin' },
    { id: 'nogo', label: 'No-go / Kill' },
    { id: 'orig', label: 'Original SKUs' },
    { id: 'alt', label: 'Alternatives' }
  ];
  function pMatch(p, f) {
    if (f === 'all') return true;
    if (f === 'go') return p.verdict === 'GO' || p.verdict === 'Conditional GO';
    if (f === 'cond') return p.verdict === 'Conditional' || p.verdict === 'Thin';
    if (f === 'nogo') return p.verdict === 'No-go' || p.verdict === 'Kill';
    if (f === 'orig') return p.type === 'Original SKU';
    if (f === 'alt') return p.type === 'Alternative';
    return true;
  }
  function renderPortfolio(f) {
    const list = D.portfolio.filter(p => pMatch(p, f));
    $('#portfolio-grid').innerHTML = list.map(p => `
      <article class="pcard">
        <div class="pcard-top"><span class="pcard-id">${esc(p.id)} · ${esc(p.type)}</span><span class="score">${p.score ? p.score.toFixed(2) : '—'} / 5</span></div>
        <h4>${esc(p.name)}</h4>
        <div><span class="pill ${verdictClass(p.verdict)}">${esc(p.verdict)}</span></div>
        <p class="pcard-reason">${esc(p.reason)}</p>
        <div class="pcard-metrics">
          <div><b>${eur2(p.retail)}</b>Retail</div>
          <div><b>${eur2(p.landed)}</b>Landed</div>
          <div><b>${p.cm}%</b>CM net</div>
        </div>
      </article>
    `).join('');
  }
  $('#portfolio-filters').innerHTML = pFilters.map((f, i) => `<button class="filter-btn${i === 0 ? ' active' : ''}" data-f="${f.id}">${f.label}</button>`).join('');
  $$('#portfolio-filters .filter-btn').forEach(b => b.addEventListener('click', () => {
    $$('#portfolio-filters .filter-btn').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    renderPortfolio(b.dataset.f);
  }));
  renderPortfolio('all');

  /* ---------- Price band chart (SVG) ---------- */
  function priceChart() {
    const rows = D.priceBands;
    const W = 560, left = 118, right = 24, top = 14, rowH = 62, bottom = 28;
    const H = top + rows.length * rowH + bottom;
    const maxVal = Math.max(...rows.map(r => Math.max(r.max, r.planned))) * 1.06;
    const x = v => left + (v / maxVal) * (W - left - right);
    let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Observed price band versus planned retail price">`;
    // grid lines
    for (let v = 0; v <= maxVal; v += 20) {
      const gx = x(v);
      s += `<line x1="${gx}" y1="${top - 4}" x2="${gx}" y2="${H - bottom + 4}" stroke="rgba(148,163,184,.12)" stroke-width="1"/>`;
      s += `<text x="${gx}" y="${H - 8}" fill="#6b7a93" font-size="10" text-anchor="middle">€${v}</text>`;
    }
    rows.forEach((r, i) => {
      const cy = top + i * rowH + rowH / 2 - 6;
      s += `<text x="0" y="${cy - 2}" fill="#e6ecf7" font-size="12.5" font-weight="700" font-family="Space Grotesk,Inter,sans-serif">${esc(r.sku)}</text>`;
      s += `<text x="0" y="${cy + 12}" fill="#93a1b8" font-size="10.5">${esc(r.name)}</text>`;
      // band
      s += `<rect x="${x(r.min)}" y="${cy - 7}" width="${Math.max(3, x(r.max) - x(r.min))}" height="14" rx="7" fill="rgba(96,165,250,.28)" stroke="rgba(96,165,250,.45)"/>`;
      // avg dot
      s += `<circle cx="${x(r.avg)}" cy="${cy}" r="5" fill="#60a5fa" stroke="#0b1220" stroke-width="1.5"/>`;
      // planned diamond
      const px = x(r.planned);
      s += `<path d="M ${px} ${cy - 8} L ${px + 8} ${cy} L ${px} ${cy + 8} L ${px - 8} ${cy} Z" fill="#34d399" stroke="#04120c" stroke-width="1.2"/>`;
      const over = r.planned > r.max;
      s += `<text x="${px + (over ? -11 : 11)}" y="${cy - 11}" fill="${over ? '#f87171' : '#34d399'}" font-size="10.5" font-weight="700" text-anchor="${over ? 'end' : 'start'}">${over ? 'planned €' + r.planned.toFixed(2) + ' ↑' : '€' + r.planned.toFixed(2)}</text>`;
      s += `<text x="${W - right}" y="${cy + 21}" fill="#6b7a93" font-size="9.5" text-anchor="end">${esc(r.note)}</text>`;
    });
    s += '</svg>';
    $('#price-chart').innerHTML = s;
  }
  priceChart();

  $('#corrected-prices').innerHTML = D.correctedPrices.map(p => `
    <div class="price-row">
      <span class="price-sku">${esc(p.sku)}</span>
      <div>${p.old ? `<span class="old">${eur2(p.old)}</span>` : ''}<span class="new">${esc(p.new)}</span><span style="display:block">${esc(p.why)}</span></div>
    </div>
  `).join('');

  /* ---------- Ratings chart ---------- */
  function shortNiche(n) {
    return n.replace('Ergonomic office - ', 'Office: ').replace('Balcony gardening - ', 'Balcony: ').replace('Workshop - ', 'Workshop: ').replace(' - ', ': ');
  }
  $('#ratings-chart').innerHTML = D.ratings.map(r => {
    const pct = Math.max(4, (r.median_rating / 5) * 100);
    const warn = r.median_rating < 4.3;
    return `<div class="rrow" title="${esc(r.niche)} — median ${r.median_rating}★ (${r.results_below_4_2} of ${r.top_results_checked} below 4.2)">
      <span class="rlabel">${esc(shortNiche(r.niche))}</span>
      <span class="rtrack"><span class="rbar${warn ? ' warn' : ''}" style="width:${pct}%"></span><span class="rthr" style="left:84%"></span></span>
      <span class="rval">${r.median_rating.toFixed(2)}★</span>
    </div>`;
  }).join('');

  /* ---------- Market ---------- */
  function visitsChart() {
    const rows = D.channels;
    const W = 520, left = 92, right = 70, top = 12, rowH = 54, bottom = 22;
    const H = top + rows.length * rowH + bottom;
    const maxVal = 423.4;
    const x = v => left + (v / maxVal) * (W - left - right);
    let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Monthly visits by marketplace">`;
    rows.forEach((r, i) => {
      const cy = top + i * rowH + rowH / 2;
      s += `<text x="0" y="${cy + 4}" fill="#e6ecf7" font-size="12.5" font-weight="700" font-family="Space Grotesk,Inter,sans-serif">${esc(r.name)}</text>`;
      s += `<rect x="${left}" y="${cy - 11}" width="${W - left - right}" height="22" rx="11" fill="rgba(148,163,184,.1)"/>`;
      s += `<rect x="${left}" y="${cy - 11}" width="${Math.max(6, x(r.visits) - left)}" height="22" rx="11" fill="url(#visitGrad)"/>`;
      s += `<text x="${W - 2}" y="${cy + 4}" fill="#34d399" font-size="12" font-weight="700" text-anchor="end">${r.visits.toFixed(1)}m</text>`;
    });
    s += `<defs><linearGradient id="visitGrad" x1="0" x2="1"><stop offset="0" stop-color="#34d399"/><stop offset="1" stop-color="#60a5fa"/></linearGradient></defs></svg>`;
    $('#visits-chart').innerHTML = s;
  }
  visitsChart();
  $('#channel-cards').innerHTML = D.channels.map(c => `
    <div class="channel-item"><b>${esc(c.name)}</b><span class="fee">${esc(c.fee)}</span><span>${esc(c.note)}</span></div>
  `).join('');
  $('#market-facts').innerHTML = [
    { b: '€92.3bn', s: 'German online revenue 2025, +3.9% YoY — marketplaces grew +5.9%' },
    { b: '56.7%', s: 'Share of online revenue going through marketplaces (HDE Online-Monitor 2026)' },
    { b: '€7.5bn', s: 'Otto platform GMV · 12.6m active customers · open to 6 EU seller countries in 2026' }
  ].map(f => `<div class="fact-card"><b>${f.b}</b><span>${f.s}</span></div>`).join('');

  /* ---------- Finance ---------- */
  function dcChart() {
    const rows = D.finance.dc;
    const W = 540, left = 118, right = 18, top = 16, rowH = 60, bottom = 30;
    const H = top + rows.length * rowH + bottom;
    const maxVal = 45;
    const x = v => left + (v / maxVal) * (W - left - right);
    let s = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Fully loaded contribution margin D and C">`;
    // 20% floor line
    const fx = x(20);
    s += `<line x1="${fx}" y1="${top - 6}" x2="${fx}" y2="${H - bottom + 2}" stroke="#f87171" stroke-width="1.5" stroke-dasharray="4 4"/>`;
    s += `<text x="${fx + 4}" y="${top - 7}" fill="#f87171" font-size="9.5" font-weight="700">20% floor</text>`;
    rows.forEach((r, i) => {
      const cy = top + i * rowH + rowH / 2;
      s += `<text x="0" y="${cy - 2}" fill="#e6ecf7" font-size="11.5" font-weight="700" font-family="Space Grotesk,Inter,sans-serif">${esc(r.sku.split(' — ')[0] + ' · ' + r.sku.split(' — ')[1])}</text>`;
      s += `<text x="0" y="${cy + 12}" fill="#6b7a93" font-size="9">${esc(r.read.slice(0, 44))}</text>`;
      // bars
      const y1 = cy - 10, y2 = cy + 2;
      s += `<rect x="${left}" y="${y1}" width="${Math.max(3, x(r.cm500) - left)}" height="10" rx="5" fill="rgba(96,165,250,.65)"/>`;
      s += `<rect x="${left}" y="${y2}" width="${Math.max(3, x(r.cm1000) - left)}" height="10" rx="5" fill="#34d399"/>`;
      s += `<text x="${x(r.cm500) + 5}" y="${y1 + 9}" fill="#93c5fd" font-size="9.5" font-weight="700">${r.cm500}%</text>`;
      s += `<text x="${x(r.cm1000) + 5}" y="${y2 + 9}" fill="#34d399" font-size="9.5" font-weight="700">${r.cm1000}%</text>`;
    });
    // axis ticks
    for (let v = 0; v <= 40; v += 10) {
      s += `<line x1="${x(v)}" y1="${top}" x2="${x(v)}" y2="${H - bottom + 2}" stroke="rgba(148,163,184,.1)"/>`;
      s += `<text x="${x(v)}" y="${H - 10}" fill="#6b7a93" font-size="9.5" text-anchor="middle">${v}%</text>`;
    }
    s += '</svg>';
    $('#dc-chart').innerHTML = s;
  }
  dcChart();

  const sc = D.finance.scenarios;
  $('#scenario-table').innerHTML = `
    <thead><tr><th>Scenario</th><th>Units</th><th>Gross</th><th>Contribution</th><th>EBITDA</th><th>Tax 29.8%</th><th>Net</th></tr></thead>
    <tbody>${sc.map(s => `<tr class="${s.name === 'Base' ? 'hl' : ''}"><td>${esc(s.name)}</td><td>${int(s.units)}</td><td>${eur(s.gross)}</td><td>${eur(s.contribution)}</td><td>${eur(s.ebitda)}</td><td>${eur(s.tax)}</td><td>${eur(s.net)}</td></tr>`).join('')}</tbody>`;
  const maxS = Math.max(...D.finance.sensitivity.map(s => Math.abs(s.impact)));
  $('#sensitivity').innerHTML = D.finance.sensitivity.map(s => `
    <div class="sens-row">
      <span class="sens-label">${esc(s.shock)}</span>
      <span class="sens-track"><span class="sens-bar" style="width:${(Math.abs(s.impact) / maxS * 100).toFixed(1)}%"></span></span>
      <span class="sens-val">−€${int(Math.abs(s.impact))}</span>
    </div>`).join('') + `<p class="chart-note">Worst shock: advertising +8 pts (−€2.34/unit, −€13,073). Combined stress (−€6.45/unit) never breaks even inside 12 months.</p>`;
  const cap = D.finance.capital;
  const kv = rows => rows.map(r => `<div class="kv"><span>${esc(r[0])}</span><span>${esc(r[1])}</span></div>`).join('');
  $('#capital-conflict').innerHTML = `
    <div class="cap-box">${'<h4>' + esc(cap.task6.title) + '</h4>' + kv(cap.task6.rows)}</div>
    <div class="cap-box warn"><h4>${esc(cap.task14.title)}</h4>${kv(cap.task14.rows)}</div>
    <div class="cap-note"><b>Task 17 ruling:</b> Task 14 governs treasury — suppliers are paid two months before sale, Task 6 double-counts the same €15,000, and fixed commitments exceed the cheque before a unit is bought. Task 6 survives only as a profitability statement. A two-SKU MOQ launch loses €6,275–9,875 in year 1 — approve as validation spend, not as a P&amp;L.</div>`;
  const g = D.finance.growth;
  $('#growth-card').innerHTML = `
    <div class="growth-box"><span>YEAR 2 · M13–24</span><b>${eur(g.y2.rev)}</b><span>net revenue</span><small>${g.y2.cm}% contribution · ${eur(g.y2.ebitda)} EBITDA</small></div>
    <div class="growth-box"><span>YEAR 3 · M25–36</span><b>${eur(g.y3.rev)}</b><span>net revenue</span><small>${g.y3.cm}% contribution · ${eur(g.y3.ebitda)} EBITDA · SDE ${eur(g.y3.sde)}</small></div>
    <div class="growth-box"><span>EXIT OPTIONS</span><b>${eur(250000)}–${eur(400000)}</b><span>enterprise value</span><small>${esc(g.exit)}</small></div>`;

  /* ---------- Compliance ---------- */
  $('#compliance-grid').innerHTML = D.compliance.map(c => `
    <div class="comp-card"><div class="area">${esc(c.area)}</div><b>${esc(c.title)}</b><span>${esc(c.detail)}</span></div>
  `).join('');
  const maxT = Math.max(...D.testing.map(t => t.high));
  $('#testing-chart').innerHTML = D.testing.map(t => {
    const lo = (t.low / maxT) * 100, hi = (t.high / maxT) * 100;
    return `<div class="tier-row" style="margin-bottom:14px">
      <div style="display:flex;justify-content:space-between;gap:10px;font-size:12.5px;margin-bottom:5px"><b>${esc(t.tier)}${t.recommended ? ' <span class="pill pill-green" style="margin-left:6px">Recommended</span>' : ''}</b><span style="color:var(--green);font-weight:700">${eur(t.low)}–${eur(t.high)}</span></div>
      <div style="height:12px;border-radius:999px;background:rgba(148,163,184,.12);position:relative"><div style="position:absolute;left:${lo}%;width:${hi - lo}%;height:100%;border-radius:999px;background:${t.recommended ? 'linear-gradient(90deg,#34d399,#60a5fa)' : 'rgba(96,165,250,.45)'}"></div></div>
      <div style="font-size:11.5px;color:var(--muted);margin-top:4px">${esc(t.desc)}</div>
    </div>`;
  }).join('');

  /* ---------- Roadmap ---------- */
  $('#roadmap').innerHTML = D.roadmap.map(r => `
    <div class="road-step">
      <div class="road-week">${esc(r.weeks)}</div>
      <h4>${esc(r.title)}</h4>
      <p>${esc(r.detail)}</p>
      ${r.gate ? `<div class="road-gate"><b>Gate</b>${esc(r.gate)}</div>` : ''}
    </div>
  `).join('');

  /* ---------- Gallery ---------- */
  const galleryItems = D.screenshots.map(s => ({
    ...s,
    isAmazon: s.filename.startsWith('amazon-'),
    tag: s.filename.startsWith('amazon-') ? 'Amazon.de evidence' : 'Accio output'
  }));
  const gFilters = [
    { id: 'all', label: 'All ' + galleryItems.length },
    { id: 'amazon', label: 'Amazon.de evidence' },
    { id: 'accio', label: 'Accio task outputs' }
  ];
  let currentGallery = galleryItems.slice();
  let lightboxIndex = 0;
  function renderGallery(f) {
    currentGallery = galleryItems.filter(g => f === 'all' ? true : f === 'amazon' ? g.isAmazon : !g.isAmazon);
    $('#gallery').innerHTML = currentGallery.map((g, i) => `
      <figure class="gcard" data-i="${i}" style="margin:0">
        <div class="gthumb"><img src="${esc(g.path)}" alt="${esc(g.title)}" loading="lazy"></div>
        <figcaption class="gcard-body">
          <span class="gtag">${esc(g.tag)}</span>
          <span class="gtitle">${esc(g.title)}</span>
          <span class="gdesc">${esc(g.description)}</span>
        </figcaption>
      </figure>`).join('');
    $$('#gallery .gcard').forEach(c => c.addEventListener('click', () => openLightbox(+c.dataset.i)));
  }
  $('#gallery-filters').innerHTML = gFilters.map((f, i) => `<button class="filter-btn${i === 0 ? ' active' : ''}" data-g="${f.id}">${f.label}</button>`).join('');
  $$('#gallery-filters .filter-btn').forEach(b => b.addEventListener('click', () => {
    $$('#gallery-filters .filter-btn').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    renderGallery(b.dataset.g);
  }));
  renderGallery('all');

  const lb = $('#lightbox');
  function openLightbox(i) {
    lightboxIndex = (i + currentGallery.length) % currentGallery.length;
    const g = currentGallery[lightboxIndex];
    $('#lightbox-img').src = g.path;
    $('#lightbox-img').alt = g.title;
    $('#lightbox-title').textContent = g.title;
    $('#lightbox-desc').textContent = g.description;
    $('#lightbox-url').href = g.url || '#';
    $('#lightbox-url').textContent = g.url || '';
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
  }
  function closeLightbox() { lb.hidden = true; document.body.style.overflow = ''; }
  $('#lightbox-close').addEventListener('click', closeLightbox);
  $('#lightbox-prev').addEventListener('click', () => openLightbox(lightboxIndex - 1));
  $('#lightbox-next').addEventListener('click', () => openLightbox(lightboxIndex + 1));
  lb.addEventListener('click', e => { if (e.target === lb) closeLightbox(); });
  document.addEventListener('keydown', e => {
    if (lb.hidden) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') openLightbox(lightboxIndex - 1);
    if (e.key === 'ArrowRight') openLightbox(lightboxIndex + 1);
  });

  /* ---------- Files ---------- */
  const extras = [
    { filename: 'germany-seller-research-report.md', path: 'research/germany-seller-research-report.md', category: 'Research report', description: 'Full synthesis & verification report covering all 26 tasks, corrections, pricing, financials, compliance', bytes: 0 },
    { filename: 'fact-check-memo.md', path: 'research/fact-check-memo.md', category: 'Research report', description: 'Independent fact-check of tax/VAT/PPWR/Amazon fees/€3 customs duty', bytes: 0 },
    { filename: 'germany_research.db', path: 'data/germany_research.db', category: 'Database', description: 'SQLite database: artifacts, screenshots, suppliers, SKUs, verification, sources, compliance tasks, findings, task log', bytes: 0 },
    { filename: 'README.md', path: 'README.md', category: 'Documentation', description: 'Project overview, final recommendation, key findings and index', bytes: 0 },
    { filename: 'MANIFEST.md', path: 'MANIFEST.md', category: 'Documentation', description: 'Full file manifest with SHA-256 hashes', bytes: 0 }
  ];
  const allFiles = [...extras, ...D.artifacts];
  const fmtBytes = b => !b ? '' : b > 1048576 ? (b / 1048576).toFixed(1) + ' MB' : Math.max(1, Math.round(b / 1024)) + ' KB';
  function renderFiles(q) {
    const query = (q || '').trim().toLowerCase();
    const filtered = allFiles.filter(f => !query || (f.filename + ' ' + f.category + ' ' + f.description).toLowerCase().includes(query));
    $('#file-count').textContent = filtered.length + ' of ' + allFiles.length + ' files';
    if (!filtered.length) { $('#files-list').innerHTML = '<div class="no-results">No files match that search.</div>'; return; }
    const groups = {};
    filtered.forEach(f => { const g = f.category.replace(/ \(Task \d+\)/, '') === 'Accio deliverable' ? 'Accio deliverables' : f.category.startsWith('Accio deliverable') ? f.category : f.category; (groups[g] = groups[g] || []).push(f); });
    const order = ['Research report', 'Accio deliverables', 'Database', 'Documentation', 'Primary source', 'Own research data'];
    const keys = Object.keys(groups).sort((a, b) => {
      const ia = order.indexOf(a), ib = order.indexOf(b);
      return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib) || a.localeCompare(b);
    });
    $('#files-list').innerHTML = keys.map(k => `
      <div class="file-group-title">${esc(k)} · ${groups[k].length}</div>
      ${groups[k].sort((a, b) => a.filename.localeCompare(b.filename)).map(f => `
        <a class="file-row" href="${esc(f.path)}" target="_blank" rel="noopener">
          <span class="file-name">${esc(f.filename)}<small>${esc(f.category)}</small></span>
          <span class="file-desc">${esc(f.description)}</span>
          <span class="file-size">${fmtBytes(f.bytes)}</span>
        </a>`).join('')}
    `).join('');
  }
  renderFiles('');
  $('#file-search').addEventListener('input', e => renderFiles(e.target.value));
})();
