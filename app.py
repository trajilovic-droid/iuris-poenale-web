<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Iusprudentia Poenalis</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root {
  --ink: #1c1a14; --ink-2: #4a4535; --ink-3: #8a826e;
  --paper: #f7f4ed; --paper-3: #e8e0d0;
  --gold: #9a7b2e; --gold-light: #c9a84c;
  --red: #8b2020; --green: #1e5c2e;
  --border: rgba(28,26,20,0.12);
  --shadow: 0 2px 12px rgba(28,26,20,0.08);
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'EB Garamond', Georgia, serif; background: var(--paper); color: var(--ink); min-height: 100vh; font-size: 17px; line-height: 1.6; }

/* Header */
.site-header { background: var(--ink); color: var(--paper); padding: 20px 40px; display: flex; align-items: center; justify-content: space-between; border-bottom: 3px solid var(--gold); }
.site-title { font-size: 22px; font-weight: 600; letter-spacing: 0.5px; }
.site-title span { color: var(--gold-light); font-style: italic; }
.site-subtitle { font-size: 13px; color: var(--ink-3); font-family: 'DM Mono', monospace; margin-top: 2px; }
.header-badge { font-family: 'DM Mono', monospace; font-size: 12px; background: rgba(154,123,46,0.2); color: var(--gold-light); border: 1px solid rgba(154,123,46,0.3); border-radius: 4px; padding: 5px 12px; }

/* Search */
.search-zone { background: var(--ink); padding: 24px 40px 28px; border-bottom: 1px solid rgba(154,123,46,0.3); }
.search-main { display: flex; gap: 10px; margin-bottom: 14px; }
.search-input { flex: 1; padding: 12px 18px; background: rgba(247,244,237,0.08); border: 1px solid rgba(247,244,237,0.2); border-radius: 6px; font-family: 'EB Garamond', serif; font-size: 17px; color: var(--paper); outline: none; }
.search-input::placeholder { color: rgba(247,244,237,0.35); }
.search-input:focus { border-color: var(--gold-light); }
.btn-search { padding: 12px 28px; background: var(--gold); color: var(--paper); border: none; border-radius: 6px; font-family: 'EB Garamond', serif; font-size: 17px; font-weight: 500; cursor: pointer; }
.btn-search:hover { background: var(--gold-light); }
.filters { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
.filter-select { padding: 7px 12px; background: rgba(247,244,237,0.08); border: 1px solid rgba(247,244,237,0.15); border-radius: 5px; font-family: 'EB Garamond', serif; font-size: 14px; color: var(--paper); outline: none; cursor: pointer; min-width: 160px; }
.filter-select option { background: #2a2820; }
.toggle-interet { display: flex; align-items: center; gap: 7px; font-size: 14px; color: rgba(247,244,237,0.6); cursor: pointer; font-family: 'DM Mono', monospace; }
.toggle-interet input { accent-color: var(--gold-light); cursor: pointer; }
.btn-reset { padding: 7px 14px; background: transparent; border: 1px solid rgba(247,244,237,0.15); border-radius: 5px; font-size: 13px; color: rgba(247,244,237,0.5); cursor: pointer; font-family: 'DM Mono', monospace; }
.btn-reset:hover { border-color: rgba(247,244,237,0.4); color: var(--paper); }

/* Results bar */
.results-bar { padding: 10px 40px; background: var(--paper-3); border-bottom: 1px solid var(--border); font-family: 'DM Mono', monospace; font-size: 12px; color: var(--ink-3); }
.results-bar strong { color: var(--ink); }

/* Main */
.main { max-width: 1000px; margin: 0 auto; padding: 28px 40px; }

/* Cards */
.card { background: #fff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 12px; cursor: pointer; transition: all 0.15s; }
.card:hover { border-color: var(--gold); box-shadow: var(--shadow); }
.card.open { border-color: var(--gold); border-width: 1.5px; }
.card-header { padding: 16px 20px; display: flex; align-items: flex-start; gap: 14px; }
.card-body { flex: 1; min-width: 0; }
.card-ref { font-family: 'DM Mono', monospace; font-size: 12px; color: var(--gold); font-weight: 500; margin-bottom: 4px; }
.card-objet { font-size: 16px; font-weight: 500; line-height: 1.4; margin-bottom: 7px; }
.card-meta { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.tag { font-family: 'DM Mono', monospace; font-size: 11px; padding: 2px 8px; border-radius: 3px; font-weight: 500; }
.tag-lang { background: #f0ede4; color: var(--ink-2); }
.tag-admis { background: #e8f3ec; color: var(--green); }
.tag-rejete { background: #f5e8e8; color: var(--red); }
.tag-interet { background: #fdf0d5; color: var(--gold); }
.card-articles { font-size: 13px; color: var(--ink-3); margin-top: 6px; font-family: 'DM Mono', monospace; }
.card-date { font-family: 'DM Mono', monospace; font-size: 12px; color: var(--ink-3); white-space: nowrap; }

/* Card detail */
.card-detail { border-top: 1px solid var(--border); padding: 18px 20px; background: #fdfcf8; display: none; }
.card.open .card-detail { display: block; }
.detail-label { font-family: 'DM Mono', monospace; font-size: 10px; font-weight: 500; color: var(--ink-3); text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 6px; }
.resume-block { font-size: 15px; line-height: 1.7; border-left: 3px solid var(--gold); padding-left: 14px; font-style: italic; margin-bottom: 14px; }
.btn-load { display: inline-flex; align-items: center; gap: 6px; font-family: 'DM Mono', monospace; font-size: 12px; padding: 7px 14px; border-radius: 5px; cursor: pointer; border: 1px solid; margin-right: 8px; margin-top: 4px; text-decoration: none; transition: all 0.15s; }
.btn-fulltext { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.btn-fulltext:hover { background: var(--ink-2); }
.btn-refs { background: transparent; color: var(--gold); border-color: var(--gold); }
.btn-refs:hover { background: #fdf0d5; }

/* Refs */
.refs-box { margin-top: 14px; background: #fff; border: 1px solid var(--border); border-radius: 6px; padding: 14px 16px; }
.refs-title { font-family: 'DM Mono', monospace; font-size: 11px; color: var(--ink-3); text-transform: uppercase; letter-spacing: 0.6px; margin-bottom: 6px; margin-top: 10px; }
.refs-title:first-child { margin-top: 0; }
.ref-chip { display: inline-block; font-family: 'DM Mono', monospace; font-size: 12px; padding: 3px 9px; border-radius: 3px; margin: 2px; background: #f0ede4; color: var(--ink-2); cursor: default; border: 1px solid transparent; }
.ref-chip.clickable { cursor: pointer; }
.ref-chip.clickable:hover { background: var(--ink); color: var(--paper); }
.ref-chip.in-base { background: #e8f3ec; color: var(--green); cursor: pointer; }
.ref-chip.in-base:hover { background: var(--green); color: #fff; }

/* Pagination */
.pagination { display: flex; justify-content: center; align-items: center; gap: 10px; padding: 28px 0; font-family: 'DM Mono', monospace; font-size: 13px; }
.page-btn { padding: 8px 16px; border: 1px solid var(--border); border-radius: 5px; background: #fff; color: var(--ink); cursor: pointer; transition: all 0.15s; }
.page-btn:hover:not(:disabled) { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.page-btn:disabled { opacity: 0.35; cursor: default; }
.page-info { color: var(--ink-3); padding: 0 8px; }

.empty { text-align: center; padding: 60px 20px; color: var(--ink-3); }
.empty-icon { font-size: 42px; margin-bottom: 14px; }
.loading { text-align: center; padding: 40px; color: var(--ink-3); font-family: 'DM Mono', monospace; font-size: 13px; }
mark { background: #fff3b0; border-radius: 2px; padding: 0 1px; }

@media (max-width: 600px) {
  .site-header, .search-zone, .main, .results-bar { padding-left: 16px; padding-right: 16px; }
  .search-main, .filters { flex-direction: column; }
  .filter-select { min-width: unset; width: 100%; }
}
</style>
</head>
<body>

<header class="site-header">
  <div>
    <div class="site-title">Iuris<span>prudentia</span> Poenalis</div>
    <div class="site-subtitle">Tribunal fédéral suisse · Droit pénal &amp; procédure pénale</div>
  </div>
  <div class="header-badge" id="total-badge">{{ total }} arrêts</div>
</header>

<div class="search-zone">
  <div class="search-main">
    <input type="text" class="search-input" id="q" placeholder="Rechercher… (objet, résumé, numéro d'arrêt)" autocomplete="off">
    <button class="btn-search" onclick="doSearch()">Rechercher</button>
  </div>
  <div class="filters">
    <select class="filter-select" id="sel-infraction"><option value="">Toutes les infractions</option></select>
    <select class="filter-select" id="sel-article"><option value="">Tous les articles</option></select>
    <select class="filter-select" id="sel-annee">
      <option value="">Toutes les années</option>
      <option>2026</option><option>2025</option><option>2024</option>
      <option>2023</option><option>2022</option><option>2021</option>
    </select>
    <label class="toggle-interet"><input type="checkbox" id="chk-interet"> arrêts d'intérêt</label>
    <button class="btn-reset" onclick="resetFilters()">✕ réinitialiser</button>
  </div>
</div>

<div class="results-bar"><strong id="res-count">—</strong> résultats</div>

<div class="main">
  <div id="list"></div>
  <div class="pagination" id="pagination"></div>
</div>

<script>
let page = 1, openId = null;

async function loadFilters() {
  const data = await fetch('/api/filters').then(r => r.json());
  const selI = document.getElementById('sel-infraction');
  data.infractions.slice(0, 100).forEach(([k, v]) => {
    const o = document.createElement('option');
    o.value = k; o.textContent = k + ' (' + v + ')'; selI.appendChild(o);
  });
  const selA = document.getElementById('sel-article');
  data.articles.forEach(([k, v]) => {
    const o = document.createElement('option');
    o.value = k; o.textContent = k + ' (' + v + ')'; selA.appendChild(o);
  });
}

function doSearch() { page = 1; openId = null; render(); }
function resetFilters() {
  ['q','sel-infraction','sel-article','sel-annee'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('chk-interet').checked = false;
  page = 1; openId = null; render();
}

async function render() {
  const params = {
    q: document.getElementById('q').value.trim(),
    infraction: document.getElementById('sel-infraction').value,
    article: document.getElementById('sel-article').value,
    annee: document.getElementById('sel-annee').value,
    interet: document.getElementById('chk-interet').checked ? '1' : '',
    page
  };
  document.getElementById('list').innerHTML = '<div class="loading">Recherche en cours…</div>';
  const data = await fetch('/api/search?' + new URLSearchParams(params)).then(r => r.json());
  document.getElementById('res-count').textContent = data.total.toLocaleString('fr-CH');
  const qWords = params.q ? params.q.toLowerCase().split(/\s+/).filter(Boolean) : [];
  const list = document.getElementById('list');
  list.innerHTML = data.results.length
    ? data.results.map(r => cardHTML(r, qWords)).join('')
    : '<div class="empty"><div class="empty-icon">⚖</div><p>Aucun arrêt ne correspond.</p></div>';
  renderPagination(data.total, data.per_page);
}

function esc(s) { return s ? s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;') : ''; }
function hl(text, words) {
  if (!words.length || !text) return esc(text);
  let out = esc(text);
  words.forEach(w => { out = out.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&') + ')','gi'), '<mark>$1</mark>'); });
  return out;
}

function cardHTML(r, qWords) {
  const isOpen = openId === r.arret;
  const langTag = r.langue ? `<span class="tag tag-lang">${r.langue==='F'?'FR':r.langue==='D'?'DE':r.langue==='I'?'IT':r.langue}</span>` : '';
  const admisTag = r.admis==='Admis' ? '<span class="tag tag-admis">Admis</span>' : r.admis==='Rejeté' ? '<span class="tag tag-rejete">Rejeté</span>' : '';
  const interetTag = r.interet==='oui' ? '<span class="tag tag-interet">★ À retenir</span>' : '';
  let detail = '';
  if (isOpen) {
    detail = `<div class="card-detail">
      ${r.resume ? `<div class="detail-label">Résumé</div><div class="resume-block">${hl(r.resume, qWords)}</div>` : ''}
      <div class="detail-label">Actions</div>
      ${r.url ? `<a href="${esc(r.url)}" target="_blank" class="btn-load btn-fulltext">↗ Texte intégral</a>` : ''}
      <button class="btn-load btn-refs" onclick="event.stopPropagation();loadRefs('${esc(r.arret)}',this)">⟳ Extraire références</button>
      <div class="refs-container"></div>
    </div>`;
  }
  return `<div class="card${isOpen?' open':''}" onclick="toggleCard('${r.arret}')">
    <div class="card-header">
      <div class="card-body">
        <div class="card-ref">${esc(r.arret)}</div>
        <div class="card-objet">${hl(r.objet, qWords)}</div>
        <div class="card-meta">${langTag}${admisTag}${interetTag}</div>
        <div class="card-articles">${hl(r.articles, qWords)}</div>
      </div>
      <div class="card-date">${r.decision || r.parution || ''}</div>
    </div>${detail}
  </div>`;
}

function toggleCard(arret) { openId = openId === arret ? null : arret; render(); }

async function loadRefs(arretId, btn) {
  btn.textContent = '…'; btn.disabled = true;
  const container = btn.closest('.card-detail').querySelector('.refs-container');
  try {
    const data = await fetch('/api/arret/' + encodeURIComponent(arretId)).then(r => r.json());
    if (data.error) { container.innerHTML = `<p style="color:var(--red);font-size:13px">${esc(data.error)}</p>`; return; }
    let html = '<div class="refs-box">';
    if (data.atf_refs?.length) {
      html += `<div class="refs-title">ATF cités (${data.atf_refs.length})</div>`;
      html += data.atf_refs.map(r => `<span class="ref-chip">${esc(r)}</span>`).join('');
    }
    if (data.tf_in_base?.length) {
      html += `<div class="refs-title">Arrêts TF dans votre base (${data.tf_in_base.length})</div>`;
      html += data.tf_in_base.map(r => `<span class="ref-chip in-base" title="${esc(r.objet)}" onclick="searchRef('${esc(r.id)}')">${esc(r.id)}</span>`).join('');
    }
    if (data.tf_other?.length) {
      html += `<div class="refs-title">Autres arrêts TF cités (${data.tf_other.length})</div>`;
      html += data.tf_other.map(r => `<span class="ref-chip">${esc(r)}</span>`).join('');
    }
    if (!data.atf_refs?.length && !data.tf_in_base?.length && !data.tf_other?.length) {
      html += '<p style="font-size:13px;color:var(--ink-3);font-style:italic">Aucune référence extraite.</p>';
    }
    html += '</div>';
    container.innerHTML = html;
  } catch(e) {
    container.innerHTML = '<p style="color:var(--red);font-size:13px">Erreur réseau.</p>';
  }
  btn.textContent = '⟳ Extraire références'; btn.disabled = false;
}

function searchRef(id) { document.getElementById('q').value = id; doSearch(); }

function renderPagination(total, perPage) {
  const totalPages = Math.max(1, Math.ceil(total / perPage));
  const pg = document.getElementById('pagination');
  if (totalPages <= 1) { pg.innerHTML = ''; return; }
  pg.innerHTML = `
    <button class="page-btn" onclick="goPage(${page-1})" ${page===1?'disabled':''}>← Précédent</button>
    <span class="page-info">Page <strong>${page}</strong> / ${totalPages}</span>
    <button class="page-btn" onclick="goPage(${page+1})" ${page===totalPages?'disabled':''}>Suivant →</button>`;
}

function goPage(p) { page = p; render(); window.scrollTo({top:0,behavior:'smooth'}); }

document.getElementById('q').addEventListener('keydown', e => { if (e.key==='Enter') doSearch(); });

loadFilters();
render();
</script>
</body>
</html>
