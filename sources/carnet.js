// Carnet de campagne : ajoute les billets proposés par les militants et validés (onglet « Publié » du classeur
// « Proposer un billet pour le carnet (réponses) », publié sur le web en CSV, si C.csv), puis range tous les
// billets du plus récent au plus ancien. Tout le texte passe par textContent (jamais innerHTML).
const norm = t => (t || '').normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const slug = t => norm(t).replace(/ /g, '-').slice(0, 50).replace(/^-+|-+$/g, '');
function parseCSV(t) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
    else f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  return rows;
}
const pad = n => String(n).padStart(2, '0');
function laDate(t) {
  let m = (t || '').trim().match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})/);
  if (m) return `${m[3]}-${pad(m[2])}-${pad(m[1])}`;
  m = (t || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/);
  return m ? `${m[1]}-${m[2]}-${m[3]}` : null;
}
function dateFr(iso) {
  const [a, m, j] = iso.split('-').map(Number);
  return `${j}${j === 1 ? 'er' : ''} ${C.mois[m - 1]} ${a}`;
}
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }

function billet(b) {
  const a = el('article', 'billet');
  a.id = b.id; a.dataset.date = b.date;
  a.append(el('p', 'when', dateFr(b.date) + (b.commune ? ' · ' + b.commune : '')));
  a.append(el('h2', null, b.titre));
  a.append(el('p', 'by', 'Par ' + b.signature));
  const txt = el('div', 'txt');
  for (const p of b.recit.split(/\n\s*\n|\n/).map(s => s.trim()).filter(Boolean)) txt.append(el('p', null, p));
  a.append(txt);
  const url = C.site + '/carnet.html#' + b.id;
  const share = el('div', 'share');
  const wa = el('a', 'sh wa', 'Partager sur WhatsApp');
  wa.href = 'https://wa.me/?text=' + encodeURIComponent(b.titre + ' – ' + url); wa.target = '_blank'; wa.rel = 'noopener';
  const cp = el('button', 'sh cp', 'Copier le lien'); cp.type = 'button'; cp.dataset.url = url;
  share.append(wa, cp); a.append(share);
  return a;
}

function ranger() {
  const main = document.querySelector('main');
  const cta = main.querySelector('.cta');
  const tous = [...main.querySelectorAll('article.billet')].sort((x, y) => (y.dataset.date || '').localeCompare(x.dataset.date || ''));
  for (const a of tous) main.insertBefore(a, cta);
  const vide = main.querySelector('.empty');
  if (vide) vide.hidden = tous.length > 0;
}

function copier() {
  for (const b of document.querySelectorAll('.cp')) {
    if (b.dataset.pret) continue;
    b.dataset.pret = '1';
    b.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(b.dataset.url); b.textContent = 'Lien copié'; }
      catch (e) { b.textContent = b.dataset.url; }
    });
  }
}

async function charger() {
  copier();
  if (!C.csv) return;
  try {
    const r = await fetch(C.csv, { cache: 'no-store' });
    if (!r.ok) return;
    const [tete, ...lignes] = parseCSV(await r.text());
    const col = nom => tete.findIndex(h => norm(h).startsWith(nom));
    const i = { h: col('horodateur'), titre: col('titre'), recit: col('ton recit'), date: col('date'),
                commune: col('commune'), signature: col('signature') };
    const deja = new Set([...document.querySelectorAll('article.billet')].map(a => a.id));
    const main = document.querySelector('main');
    for (const l of lignes) {
      const titre = (l[i.titre] || '').trim(), recit = (l[i.recit] || '').trim(), signature = (l[i.signature] || '').trim();
      if (!titre || !recit || !signature) continue;
      const date = laDate(l[i.date]) || laDate(l[i.h]);
      if (!date) continue;
      let id = 'billet-' + (slug(titre) || 'sans-titre');
      if (deja.has(id)) id += '-' + date;
      if (deja.has(id)) continue;
      deja.add(id);
      main.append(billet({ id, date, titre, recit, signature, commune: (l[i.commune] || '').trim() }));
    }
    ranger();
    copier();
    if (location.hash) { const cible = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (cible) cible.scrollIntoView(); }
  } catch (e) { /* le carnet reste affiché avec ses billets fixes */ }
}
charger();
