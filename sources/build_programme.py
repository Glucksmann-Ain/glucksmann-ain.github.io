"""Build programme.html (searchable directory of proposals) and add a link to it on the site's index page."""
import base64, json, re, importlib.util
from pathlib import Path
import sys as _sys; from pathlib import Path as _P; _sys.path.insert(0, str(_P(__file__).resolve().parent)); from accueil import bouton_accueil

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("data", HERE / "data.py")
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

NB = " "
def fr(s: str) -> str:
    s = s.replace("« ", "«" + NB).replace(" »", NB + "»")
    s = re.sub(r" ([;:!?»%€])", NB + r"\1", s)
    s = re.sub(r"(\d) (\d{3})", r"\1" + NB + r"\2", s)
    s = re.sub(r"(\d) (Md€|€|%)", r"\1" + NB + r"\2", s)
    return s

items = []
for i, (theme, titre, desc, chiffre, echeance, src) in enumerate(D.P, 1):
    sources = []
    for doc, page in src:
        label = f"{D.SOURCES[doc]}, p.{NB}{page}"
        if label not in sources:
            sources.append(label)
    items.append({"id": i, "theme": theme, "titre": fr(titre), "desc": fr(desc), "chiffre": fr(chiffre),
                  "echeance": fr(echeance), "sources": [fr(x) for x in sources]})

spec2 = importlib.util.spec_from_file_location("dossiers", HERE / "dossiers.py")
DO = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(DO)
dossiers = {}
for theme, d in DO.DOSSIERS.items():
    dossiers[theme] = {k: ([fr(x) for x in v] if isinstance(v, list) else v) for k, v in d.items()}

logo_b64 = base64.b64encode((HERE / "logo.png").read_bytes()).decode()
data_json = json.dumps({"themes": D.THEMES, "items": items, "dossiers": dossiers}, ensure_ascii=False)
n = len(items)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Le programme en {n} propositions · Glucksmann 2027 · 3e circonscription de l’Ain</title>
<meta name="claude:search" content="Annuaire des propositions du programme de Raphaël Glucksmann pour 2027, classées par thème, avec recherche et filtre des 100 premiers jours. Chaque thème s’ouvre sur un Décryptage local : contexte national, contexte local, proposition et impact chez nous, avec les sources. Page bleu nuit et magenta, façon catalogue de programme électoral.">
<meta name="description" content="Les propositions de Raphaël Glucksmann, classées par thème, avec recherche : pouvoir d’achat, transports, énergie, Europe, institutions…">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/anton@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/700.css">
<style>
  :root {{ --bleu: #283583; --bleu-fonce: #1d2766; --mag: #E6007E; --fond: #eef0f8; --texte: #1c2040; --gris: #4d5278; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Open Sans', system-ui, sans-serif; background: var(--fond); color: var(--texte); line-height: 1.45; }}
  .cond {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-weight: 400; letter-spacing: .3px; }}
  .wrap {{ max-width: 760px; margin: 0 auto; padding: 0 18px; }}
  header {{ background: var(--bleu); color: #fff; padding: 18px 0 24px; }}
  header .top {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .back {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; opacity: .9; }}
  .back:hover {{ text-decoration: underline; }}
  .logo {{ width: 104px; height: auto; display: block; }}
  .box {{ display: inline-block; padding: 2px 9px 1px; line-height: 1.2; }}
  .w {{ background: #fff; color: var(--bleu); }}
  .m {{ background: var(--mag); color: #fff; }}
  h1 {{ font-size: clamp(36px, 9vw, 54px); line-height: 1.0; margin-top: 14px; }}
  h1 .pk {{ color: var(--mag); }}
  .tags {{ margin-top: 10px; font-size: 15px; display: flex; flex-wrap: wrap; gap: 6px; }}
  .intro {{ margin-top: 14px; font-size: 14.5px; opacity: .95; max-width: 620px; }}
  .tools {{ position: sticky; top: 0; z-index: 5; background: var(--fond); padding: 14px 0 10px; border-bottom: 1px solid #d9dcec; }}
  .search {{ width: 100%; font: inherit; font-size: 16px; padding: 12px 14px; border: 2px solid var(--bleu); border-radius: 10px; background: #fff; color: var(--texte); }}
  .search:focus {{ outline: 3px solid rgba(230,0,126,.35); outline-offset: 1px; }}
  .chips {{ display: flex; gap: 8px; overflow-x: auto; padding: 10px 0 2px; scrollbar-width: thin; }}
  @media (min-width: 700px) {{ .chips {{ flex-wrap: wrap; overflow: visible; }} }}
  .chip {{ flex: 0 0 auto; font: inherit; font-size: 13.5px; font-weight: 600; padding: 7px 12px; border-radius: 999px; border: 1.5px solid var(--bleu);
           background: #fff; color: var(--bleu); cursor: pointer; white-space: nowrap; }}
  .chip[aria-pressed="true"] {{ background: var(--bleu); color: #fff; }}
  .chip.cent {{ border-color: var(--mag); color: var(--mag); }}
  .chip.cent[aria-pressed="true"] {{ background: var(--mag); color: #fff; }}
  .count {{ font-size: 13.5px; color: var(--gris); margin-top: 8px; }}
  main {{ padding: 6px 0 20px; }}
  h2 {{ font-size: 22px; margin: 22px 0 10px; }}
  .grid {{ display: grid; gap: 10px; }}
  .card {{ background: #fff; border-radius: 10px; padding: 14px 16px; box-shadow: 0 1px 2px rgba(20,25,70,.12); border-left: 6px solid var(--bleu); }}
  .card h3 {{ font-size: 16.5px; line-height: 1.3; }}
  .card p.d {{ font-size: 14.5px; margin-top: 6px; }}
  .meta {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }}
  .badge {{ font-size: 12.5px; font-weight: 700; padding: 3px 9px; border-radius: 6px; background: #e6e8f4; color: var(--bleu); }}
  .badge.fig {{ background: var(--mag); color: #fff; }}
  .badge.cent {{ background: #fde6f2; color: #b0005f; }}
  .badge.todo {{ background: #f1f1f1; color: #5a5a5a; }}
  .src {{ font-size: 12px; color: var(--gris); margin-top: 8px; }}
  .empty {{ background: #fff; border-radius: 10px; padding: 18px; text-align: center; color: var(--gris); margin-top: 16px; }}
  .cta {{ margin-top: 28px; background: var(--bleu); color: #fff; border-radius: 10px; padding: 18px; text-align: center; }}
  .cta a {{ display: inline-block; margin-top: 10px; background: var(--mag); color: #fff; text-decoration: none; padding: 10px 16px; border-radius: 8px; }}
  footer {{ padding: 20px 0 34px; font-size: 12.5px; color: var(--gris); text-align: center; }}
  footer a {{ color: var(--bleu); }}
  .dossier {{ background: #fff; border-radius: 10px; margin: 0 0 12px; box-shadow: 0 1px 2px rgba(20,25,70,.12); border-top: 5px solid var(--mag); }}
  .dossier > summary {{ cursor: pointer; list-style: none; padding: 14px 16px; display: flex; align-items: center; gap: 10px; }}
  .dossier > summary::-webkit-details-marker {{ display: none; }}
  .dossier > summary .t {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-size: 20px; color: var(--bleu); }}
  .dossier > summary .s {{ font-size: 12.5px; color: var(--gris); }}
  .dossier > summary .s em {{ font-style: normal; color: var(--mag); }}
  .dossier > summary .chev {{ margin-left: auto; font-weight: 700; color: var(--mag); transition: transform .2s; }}
  .dossier[open] > summary .chev {{ transform: rotate(90deg); }}
  .dossier .body {{ padding: 0 16px 16px; }}
  .step {{ margin-top: 14px; }}
  .step h4 {{ display: flex; align-items: center; gap: 10px; font-size: 15.5px; color: var(--bleu); }}
  .step h4 .num {{ flex: 0 0 28px; height: 28px; border-radius: 50%; background: var(--bleu); color: #fff; display: grid; place-items: center;
                   font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; font-size: 16px; }}
  .step ul {{ margin: 8px 0 0 38px; font-size: 14.5px; }}
  .step li {{ margin-top: 5px; }}
  .step a {{ color: var(--bleu); }}
  .video {{ margin-top: 16px; border-radius: 8px; overflow: hidden; background: var(--bleu); color: #fff; }}
  .video iframe {{ display: block; width: 100%; aspect-ratio: 16 / 9; border: 0; }}
  .video .soon {{ padding: 16px; text-align: center; font-size: 14px; }}
  mark {{ background: #ffe3f1; color: inherit; padding: 0 1px; border-radius: 2px; }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="top">
      <a class="back" href="index.html">← Accueil du comité</a>
      <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Raphaël Glucksmann 2027">
    </div>
    <h1 class="cond">Le programme <span class="pk">en {n} propositions</span></h1>
    <div class="cond tags"><span class="box m">3ème circonscription</span><span class="box w">de l’Ain</span></div>
    <p class="intro">Les propositions de Raphaël Glucksmann publiées au 13 décembre 2026, classées par thème. Le programme complet sera présenté dans les prochaines semaines.</p>
  </div>
</header>

<div class="tools">
  <div class="wrap">
    <label for="q" class="cond" style="position:absolute;left:-9999px">Rechercher une proposition</label>
    <input id="q" class="search" type="search" placeholder="Rechercher : train, salaire, IA, école…" autocomplete="off">
    <div class="chips" id="chips" role="group" aria-label="Filtrer par thème"></div>
    <p class="count" id="count" aria-live="polite"></p>
  </div>
</div>

<main class="wrap">
  <div id="list"></div>
  <div class="cta">
    <p class="cond" style="font-size:20px">Ces propositions vous parlent ?</p>
    <a class="cond" href="index.html">Rejoindre le comité de soutien</a>
  </div>
</main>

<footer class="wrap">
  <p>Sources : tract « France Libre », La Boîte à Argus n° 23, discours de Raphaël Glucksmann du 6 décembre 2026, livret « Révolution écologique ». Site officiel de la campagne : <a href="https://glucks2027.fr">glucks2027.fr</a>. Hébergement : GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis).</p>
</footer>

<script>
const DATA = {data_json};
const CENT = "100 premiers jours";
const state = {{ theme: "Tous", cent: false, q: "" }};
const norm = s => s.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
const esc = s => s.replace(/[&<>"]/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}})[c]);
DATA.items.forEach(it => it._t = norm([it.titre, it.desc, it.chiffre, it.theme, it.echeance].join(" ")));

function hl(text, words) {{
  let out = esc(text);
  if (!words.length) return out;
  const n = norm(out);
  const marks = [];
  words.forEach(w => {{ let i = 0; while ((i = n.indexOf(w, i)) !== -1) {{ marks.push([i, i + w.length]); i += w.length; }} }});
  if (!marks.length) return out;
  marks.sort((a, b) => a[0] - b[0]);
  let res = "", last = 0;
  marks.forEach(([a, b]) => {{ if (a < last) return; res += out.slice(last, a) + "<mark>" + out.slice(a, b) + "</mark>"; last = b; }});
  return res + out.slice(last);
}}

const slug = t => norm(t).replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
function dossier(d, open) {{
  const step = (n, title, list) => '<div class="step"><h4><span class="num">' + n + '</span>' + title + '</h4><ul>' +
    list.map(x => '<li>' + x + '</li>').join("") + '</ul></div>';
  const video = d.video
    ? '<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/' + esc(d.video) + '" title="Vidéo du thème" allowfullscreen loading="lazy"></iframe></div>'
    : '<div class="video"><p class="soon">La vidéo de ce thème arrive bientôt sur YouTube.</p></div>';
  return '<details class="dossier"' + (open ? ' open' : '') + '><summary><span class="t">Décryptage local</span>' +
    '<span class="s">Du contexte national à l’impact chez nous' + (d.statut ? ' · <em>' + esc(d.statut) + '</em>' : '') + '</span>' +
    '<span class="chev">›</span></summary><div class="body">' +
    step(1, "Contexte national", d.national) + step(2, "Contexte local", d.local) +
    step(3, "La proposition de Raphaël Glucksmann", d.proposition) + step(4, "L’impact chez nous", d.impact) +
    video + '</div></details>';
}}

function chips() {{
  const box = document.getElementById("chips");
  const mk = (label, cls, pressed, onclick) => {{
    const b = document.createElement("button"); b.type = "button"; b.className = "chip " + cls; b.textContent = label;
    b.setAttribute("aria-pressed", pressed); b.onclick = onclick; box.appendChild(b);
  }};
  box.innerHTML = "";
  mk("100 premiers jours", "cent", state.cent, () => {{ state.cent = !state.cent; render(); }});
  ["Tous", ...DATA.themes].forEach(t => mk(t, "", state.theme === t, () => {{ state.theme = t; render(); }}));
}}

function render() {{
  chips();
  const words = norm(state.q).split(/\\s+/).filter(w => w.length > 1);
  const shown = DATA.items.filter(it =>
    (state.theme === "Tous" || it.theme === state.theme) &&
    (!state.cent || it.echeance === CENT) &&
    words.every(w => it._t.includes(w)));
  const list = document.getElementById("list");
  document.getElementById("count").textContent =
    shown.length + (shown.length > 1 ? " propositions" : " proposition") +
    (shown.length === DATA.items.length ? "" : " sur " + DATA.items.length);
  if (!shown.length) {{ list.innerHTML = '<p class="empty">Aucune proposition ne correspond. Essayez un autre mot ou un autre thème.</p>'; return; }}
  let html = "";
  DATA.themes.forEach(t => {{
    const group = shown.filter(it => it.theme === t);
    if (!group.length) return;
    html += '<h2 class="cond" id="' + slug(t) + '"><span class="box m">' + esc(t) + '</span></h2>';
    const dos = DATA.dossiers[t];
    if (dos && !words.length && !state.cent) html += dossier(dos, state.theme === t);
    html += '<div class="grid">';
    group.forEach(it => {{
      const badges = [];
      if (it.chiffre) badges.push('<span class="badge fig">' + hl(it.chiffre, words) + '</span>');
      const cls = it.echeance === CENT ? "cent" : (it.echeance === "À détailler" ? "todo" : "");
      badges.push('<span class="badge ' + cls + '">' + esc(it.echeance) + '</span>');
      html += '<article class="card"><h3>' + hl(it.titre, words) + '</h3><p class="d">' + hl(it.desc, words) +
              '</p><div class="meta">' + badges.join("") + '</div><p class="src">Source : ' + it.sources.map(esc).join(" · ") + '</p></article>';
    }});
    html += "</div>";
  }});
  list.innerHTML = html;
}}

document.getElementById("q").addEventListener("input", e => {{ state.q = e.target.value; render(); }});
render();
</script>
</body>
</html>
"""
out = (HERE.parent / "programme.html")
out.write_text(bouton_accueil(html), encoding="utf-8")
print(out, len(html))

# Add a link to the programme page on the index page (after the "Je veux m'engager" button), once.
idx_src = (HERE / "build_site.py")
s = idx_src.read_text(encoding="utf-8")
marker = '''    <a class="btn" href="{OFFICIEL}" target="_blank" rel="noopener">'''
addition = '''    <a class="btn" href="programme.html">
      <span><span class="lbl">Le programme en {N} propositions</span><span class="sub">Pouvoir d’achat, transports, énergie, Europe… avec recherche par thème</span></span><span class="arr">→</span>
    </a>
'''
if 'href="programme.html"' not in s:
    assert marker in s
    s = s.replace(marker, addition + marker, 1)
    s = s.replace('logo_b64 = base64', f'N = {n}\nlogo_b64 = base64', 1)
    s = s.replace('<span class="sub">glucks2027.fr : propositions, actualités et dons</span>', '<span class="sub">glucks2027.fr : actualités et dons</span>')
    s = s.replace('<span class="lbl">Le programme et le site officiel</span>', '<span class="lbl">Le site officiel de la campagne</span>')
    idx_src.write_text(s, encoding="utf-8")
print("index updated")
