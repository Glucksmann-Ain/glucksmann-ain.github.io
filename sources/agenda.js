// Agenda (accueil et page agenda) : masque les rendez-vous passés, ajoute les actions proposées et validées
// (onglet « Publié » du classeur des propositions, si C.csv), trie, puis limite à C.limite (accueil) ou range par mois.
// Même lecture des colonnes que build_agenda.py ; tout le texte passe par textContent (jamais innerHTML).
const norm = t => (t || '').normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const COLS = [['type', 'type'], ['titre', 'titre'], ['date', 'date'], ['heure de debut', 'debut'], ['heure de fin', 'fin'],
  ['commune', 'commune'], ['lieu', 'lieu'], ['circonscription', 'circo'], ['description', 'description'], ['prenom', 'prenom']];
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
function lHeure(t) { const m = (t || '').match(/^\s*(\d{1,2})[:h](\d{2})?/); return m ? `${pad(m[1])}:${m[2] || '00'}` : null; }
const hfr = h => { const [a, b] = h.split(':'); return `${+a}h${b === '00' ? '' : b}`; };
const slug = t => norm(t).replace(/ /g, '-').slice(0, 50).replace(/^-+|-+$/g, '');
// Heure de Paris -> instant (décalage de Paris calculé pour cette date)
function paris(d, h) {
  const guess = new Date(`${d}T${h}:00Z`);
  const p = new Date(guess.toLocaleString('en-US', { timeZone: 'Europe/Paris' }));
  const u = new Date(guess.toLocaleString('en-US', { timeZone: 'UTC' }));
  return new Date(guess.getTime() - (p - u));
}
const utc = dt => dt.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
function lien(cls, href, txt) { const a = el('a', cls, txt); a.href = href; a.target = '_blank'; a.rel = 'noopener'; return a; }

function ajouter(texte) {
  const rows = parseCSV(texte.replace(/^\ufeff/, ''));
  if (rows.length < 2) return;
  const idx = {};
  rows[0].forEach((h, i) => { const n = norm(h); for (const [deb, cle] of COLS) if (n.startsWith(deb) && !(cle in idx)) { idx[cle] = i; break; } });
  const ul = document.querySelector('.agenda');
  const deja = new Set([...ul.querySelectorAll('.ev[data-id]')].map(li => li.dataset.id));
  const now = new Date();
  for (const r of rows.slice(1)) {
    const v = k => (idx[k] != null ? (r[idx[k]] || '').trim() : '');
    const d = laDate(v('date')), h1 = lHeure(v('debut')), commune = v('commune');
    if (!d || !h1 || !commune) continue;
    let h2 = lHeure(v('fin'));
    if (!h2 || h2 <= h1) h2 = `${pad(Math.min(+h1.slice(0, 2) + 2, 23))}:${h1.slice(3)}`;
    const titre = v('titre') || `${v('type') || 'Action'} à ${commune}`;
    const id = `${d}-${slug(titre)}`;
    const fin = paris(d, h2);
    if (deja.has(id) || fin < now) continue;
    deja.add(id);
    const lieu = v('lieu');
    const ou = lieu && !norm(lieu).includes(norm(commune)) ? `${lieu}, ${commune}` : (lieu || commune);
    let detail = `${hfr(h1)} à ${hfr(h2)} · ${ou}`;
    if (v('prenom')) detail += ` · avec ${v('prenom')}`;
    if (v('description')) detail += ` · ${v('description')}`;
    const jd = new Date(`${d}T12:00:00Z`);
    const li = el('li', 'ev'); li.dataset.id = id; li.dataset.debut = `${d}T${h1}`; li.dataset.fin = fin.toISOString();
    const dt = el('div', 'date');
    dt.append(el('span', 'd', C.jours[jd.getUTCDay()]), el('span', 'n', String(jd.getUTCDate())), el('span', 'm', C.mois[jd.getUTCMonth()]));
    const what = el('div', 'what');
    const acts = el('p', 'acts');
    if (C.inscription) acts.append(lien('act ins', C.inscription.replace('{id}', encodeURIComponent(`${titre} (${jd.getUTCDate()} ${C.moisLongs[jd.getUTCMonth()]})`)), 'Je m’inscris'));
    acts.append(el('span', 'lab', 'Ajouter à mon agenda :'));
    const g = new URLSearchParams({ action: 'TEMPLATE', text: titre, dates: `${utc(paris(d, h1))}/${utc(fin)}`, location: ou, details: `${detail}\nhttps://glucksmann-ain.github.io/` });
    acts.append(lien('act', 'https://calendar.google.com/calendar/render?' + g, 'Google'));
    what.append(el('p', 't', titre), el('p', 's', detail), acts);
    li.append(dt, what);
    ul.append(li);
  }
}
function ranger() {
  const ul = document.querySelector('.agenda');
  ul.querySelectorAll('.mois').forEach(li => li.remove());
  const now = new Date();
  const evs = [...ul.querySelectorAll('.ev')].filter(li => { if (li.dataset.fin && new Date(li.dataset.fin) < now) { li.remove(); return false; } return true; });
  evs.sort((a, b) => (a.dataset.debut || '').localeCompare(b.dataset.debut || ''));
  let mois = '';
  evs.forEach((li, i) => {
    li.hidden = !!C.limite && i >= C.limite;
    if (C.parMois) {
      const [a, m] = (li.dataset.debut || '').split('-');
      if (`${a}-${m}` !== mois) { mois = `${a}-${m}`; const h = el('li', 'mois cond'); h.append(el('span', 'box m', `${C.moisLongs[+m - 1]} ${a}`)); ul.append(h); }
    }
    ul.append(li);
  });
  const vide = document.querySelector('.agenda-vide');
  if (vide) vide.hidden = evs.length > 0;
  const plus = document.querySelector('.agenda-plus');
  if (plus && C.limite) plus.querySelector('.sub').textContent = evs.length > C.limite ? `${evs.length - C.limite === 1 ? '1 autre rendez-vous' : `${evs.length - C.limite} autres rendez-vous`}, le calendrier complet et l’abonnement` : 'Le calendrier complet et l’abonnement à votre agenda';
}
ranger();
if (C.csv) fetch(C.csv, { cache: 'no-store' }).then(r => r.ok ? r.text() : '').then(t => { ajouter(t); ranger(); }).catch(() => {});
