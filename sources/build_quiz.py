"""Build quiz.html : le quiz « La Bataille de France » (données : quiz.py).
Usage : python3 build_quiz.py [chemin de sortie]  (par défaut ../quiz.html)"""
import hashlib, importlib.util, json, math, sys
from pathlib import Path
import sys as _sys; from pathlib import Path as _P; _sys.path.insert(0, str(_P(__file__).resolve().parent)); from accueil import bouton_accueil

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("quiz", HERE / "quiz.py")
Q = importlib.util.module_from_spec(spec); spec.loader.exec_module(Q)


def rayons(cx, cy, n, r, c1, c2):
    """Soleil rayonnant façon affiche ancienne."""
    out = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = 2 * math.pi * (i + 0.5) / n
        p = f"{cx},{cy} {cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f}"
        out.append(f'<polygon points="{p}" fill="{c1 if i % 2 else c2}"/>')
    return "".join(out)


INK = "#1e1b18"
from fin_empires import svg as _fin
ALLEGORIE = _fin()

COCARDE = """<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#b8292b" stroke="#1e1b18" stroke-width="3"/><circle cx="50" cy="50" r="32" fill="#f7f3e8"/><circle cx="50" cy="50" r="16" fill="#1f3a6b"/></svg>"""

AFFICHE = f"""<svg viewBox="0 0 400 260" aria-hidden="true" class="affiche-svg">
<g opacity=".9">{rayons(200, 150, 32, 320, "#e2cf9c", "#efe3c4")}</g>
<g transform="translate(130 80)">{COCARDE.replace('<svg viewBox="0 0 100 100" aria-hidden="true">', '<svg width="140" height="140" viewBox="0 0 100 100">')}</g>
</svg>"""

ICONES = {
    "globe": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 7h14M5 17h14"/>',
    "rouage": '<circle cx="12" cy="12" r="3.5"/><circle cx="12" cy="12" r="7"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
    "radio": '<rect x="3" y="8" width="18" height="12" rx="2"/><circle cx="9" cy="14" r="3"/><path d="M15 12h3M15 15h3M8 8l8-5"/>',
    "colonne": '<path d="M4 6h16M5 4h14M6 6v12M10 6v12M14 6v12M18 6v12M4 18h16M3 21h18"/>',
    "feuille": '<path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15z"/><path d="M5 19L14 10"/>',
    "urne": '<rect x="4" y="10" width="16" height="11" rx="1"/><path d="M8 10V4h8v6M9 7h6M4 14h16"/>',
    "montagne": '<path d="M2 20L9 8l4 6 3-4 6 10z"/><path d="M7.5 11l1.5 1.5 1.5-1.5"/>',
    "coeur": '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.5A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z"/><path d="M6 12h3l2-3 2 5 2-2h3"/>',
}


def build(sortie: Path):
    data = {
        "themes": {k: {"theme": t, "icone": i,
                       "presentateurs": [{"figure": f, "role": r}] + [{"figure": a, "role": b} for a, b in getattr(Q, "RENFORTS", {}).get(k, [])]}
                   for k, (f, r, t, i) in Q.THEMES.items()},
        "questions": [{"id": hashlib.sha1(q.encode()).hexdigest()[:6], "t": t, "q": q, "r": r, "e": e, "s": s[0], "u": s[1]} for t, q, r, e, s in Q.QUESTIONS],
        "signalement": "33652615746",
        "grades": Q.GRADES,
        "classement": getattr(Q, "CLASSEMENT", {"formulaire": "", "champs": {}, "csv": ""}),
        "icones": ICONES,
    }
    for x in data["questions"]:
        assert x["t"] in data["themes"] and len(x["r"]) == 4
        x["p"] = int(x["id"], 16) % len(data["themes"][x["t"]]["presentateurs"])
    n = len(data["questions"])
    figures = "".join(
        f'<li><span class="med">{"<svg viewBox=%s0 0 24 24%s>" % (chr(34), chr(34)) + ICONES[i] + "</svg>"}</span>'
        f'<span><b>{t}</b></span></li>'
        for f, r, t, i in Q.THEMES.values())

    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>La Bataille de France · le grand quiz des militants</title>
<meta name="claude:search" content="Quiz militant « La Bataille de France » sur le programme de Raphaël Glucksmann : questions tirées au hasard, trois vies en forme de cocardes, séries qui multiplient les points et grades de Recrue à Général. Style d'affiche des années 1940, papier crème et bleu-blanc-rouge passé.">
<meta name="description" content="Le grand quiz des militants du comité Glucksmann 2027 de l'Ain : trois vies, des séries, des grades.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/alfa-slab-one@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/special-elite@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/libre-franklin@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/libre-franklin@5/700.css">
<style>
:root {{ color-scheme: light; --papier: #efe3c4; --papier2: #e5d3a6; --encre: #1e1b18; --bleu: #1f3a6b; --rouge: #b8292b; --or: #c99a2e; --gris: #6b6152; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; min-width: 0; }}
html, body {{ overflow-x: clip; }}
body {{ font: 17px/1.5 'Libre Franklin', Arial, sans-serif; color: var(--encre); background: var(--papier);
  background-image: radial-gradient(ellipse at center, transparent 55%, rgba(120,90,40,.25) 100%), repeating-linear-gradient(0deg, rgba(0,0,0,.018) 0 2px, transparent 2px 5px); min-height: 100vh; overflow-x: clip; }}
.titre {{ font-family: 'Alfa Slab One', Georgia, serif; font-weight: 400; letter-spacing: .5px; }}
.tape {{ font-family: 'Special Elite', 'Courier New', monospace; }}
.wrap {{ max-width: 720px; margin: 0 auto; padding: 0 16px 40px; }}
.bande {{ height: 10px; background: linear-gradient(90deg, var(--bleu) 0 33.3%, #f7f3e8 33.3% 66.6%, var(--rouge) 66.6%); border-bottom: 2px solid var(--encre); }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 48px; padding: 10px 22px; border: 3px solid var(--encre); border-radius: 4px; font: 400 18px 'Alfa Slab One', Georgia, serif; letter-spacing: .5px; cursor: pointer; text-decoration: none; box-shadow: 4px 4px 0 var(--encre); transition: transform .08s, box-shadow .08s; }}
.btn:active {{ transform: translate(3px, 3px); box-shadow: 1px 1px 0 var(--encre); }}
.btn:focus-visible, .rep:focus-visible {{ outline: 3px solid var(--or); outline-offset: 3px; }}
.btn.rouge {{ background: var(--rouge); color: #fff; }}
.btn.bleu {{ background: var(--bleu); color: #fff; }}
.btn.creme {{ background: #f7f3e8; color: var(--encre); }}
@media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation: none !important; transition: none !important; }} }}
</style>
</head>
<body>
<div class="bande"></div>

<style>
#accueil {{ text-align: center; padding-top: 18px; }}
.surtitre {{ font-size: 14px; color: var(--gris); }}
#accueil h1 {{ font-size: clamp(40px, 11vw, 74px); line-height: .98; color: var(--bleu); text-shadow: 3px 3px 0 var(--rouge); margin-top: 8px; }}
.sous {{ font-size: 19px; margin-top: 10px; }}
.affiche-svg {{ width: min(100%, 420px); display: block; margin: 6px auto -10px; }}
.notice {{ text-align: left; background: #f7f3e8; border: 3px double var(--encre); padding: 14px 16px; margin: 18px auto 0; max-width: 520px; }}
.notice h2 {{ font-size: 18px; color: var(--rouge); margin-bottom: 6px; }}
.notice li {{ list-style: none; padding-left: 22px; position: relative; margin-top: 6px; font-size: 16px; }}
.notice li::before {{ content: "★"; position: absolute; left: 0; color: var(--bleu); }}
.go {{ margin-top: 22px; font-size: 24px; padding: 14px 34px; }}
.record {{ margin-top: 12px; font-size: 15px; color: var(--gris); }}
.etatmajor {{ margin-top: 30px; text-align: left; }}
.etatmajor h2 {{ font-size: 20px; color: var(--bleu); text-align: center; }}
.etatmajor ul {{ list-style: none; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 210px), 1fr)); gap: 10px; margin-top: 12px; }}
.etatmajor li {{ display: flex; gap: 10px; align-items: center; background: #f7f3e8; border: 2px solid var(--encre); padding: 8px 10px; }}
.etatmajor b {{ display: block; font-size: 15px; }}
.etatmajor small {{ display: block; font-size: 13px; color: var(--gris); line-height: 1.3; }}
.med {{ flex: 0 0 auto; width: 40px; height: 40px; border-radius: 50%; background: var(--bleu); border: 2px solid var(--encre); display: grid; place-items: center; }}
.med svg {{ width: 22px; height: 22px; fill: none; stroke: #f7f3e8; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }}
</style>
<main class="wrap">
<section id="accueil">
  <p class="surtitre tape">Comité de soutien Glucksmann 2027 · 3e circonscription de l’Ain</p>
  <h1 class="titre">LA BATAILLE<br>DE FRANCE</h1>
  <p class="sous tape">Le grand quiz des militants</p>
  {AFFICHE}
  <div class="notice">
    <h2 class="titre">Ordre de mission</h2>
    <ul>
      <li>Des questions tirées au hasard sur le programme, nos territoires, l’histoire des luttes sociales et de la France libre.</li>
      <li>3 cocardes = 3 vies. À la troisième erreur, c’est fini.</li>
      <li>Chaque bonne réponse rapporte 10 points. Série de 3 : 20 points. Série de 6 : 30 points.</li>
      <li>De Recrue à Général : à toi de gagner tes galons.</li>
      <li>Une question te semble fausse ? Signale-la d’un clic sous la réponse.</li>
    </ul>
  </div>
  <button class="btn rouge go" id="engager">ENGAGEZ-VOUS !</button>
  <p class="record tape" id="record"></p>
  <p class="record tape">{n} questions, et de nouvelles chaque semaine</p>
  <div class="classement accueil-classement">
    <h3 class="titre">Le classement des militants</h3>
    <ol class="top" id="top-accueil"></ol>
  </div>
  <div class="etatmajor">
    <h2 class="titre">Les thèmes de la bataille</h2>
    <ul>{figures}</ul>
  </div>
</section>

<style>
#jeu {{ padding-top: 14px; }}
.hud {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; border-bottom: 3px solid var(--encre); padding-bottom: 10px; }}
.vies {{ display: flex; gap: 6px; }}
.vies svg {{ width: 34px; height: 34px; }}
.vies .perdue {{ filter: grayscale(1); opacity: .3; }}
.compteurs {{ display: flex; gap: 14px; font-size: 15px; }}
.compteurs b {{ font: 400 22px 'Alfa Slab One', Georgia, serif; color: var(--bleu); display: block; line-height: 1; }}
.serie b {{ color: var(--rouge) !important; }}
.num {{ font-size: 14px; color: var(--gris); margin-top: 10px; }}
.fig {{ display: flex; gap: 12px; align-items: center; margin-top: 10px; background: var(--bleu); color: #f7f3e8; border: 3px solid var(--encre); padding: 10px 12px; box-shadow: 4px 4px 0 var(--encre); }}
.fig .med {{ width: 56px; height: 56px; background: var(--rouge); }}
.fig .med svg {{ width: 30px; height: 30px; }}
.fig b {{ font: 400 19px 'Alfa Slab One', Georgia, serif; display: block; }}
.fig small {{ display: block; font-size: 13px; opacity: .85; line-height: 1.3; }}
.fig .tape {{ font-size: 14px; margin-top: 3px; color: #f3d98b; }}
.question {{ font: 400 clamp(21px, 5vw, 26px)/1.25 'Alfa Slab One', Georgia, serif; margin: 18px 0 14px; }}
.reps {{ display: grid; gap: 10px; }}
.rep {{ text-align: left; font: 600 17px/1.35 'Libre Franklin', Arial, sans-serif; color: var(--encre); background: #f7f3e8; border: 2px solid var(--encre); border-radius: 4px; padding: 12px 14px; min-height: 52px; cursor: pointer; box-shadow: 3px 3px 0 var(--encre); }}
.rep:hover:not(:disabled) {{ background: #fff; }}
.rep:disabled {{ cursor: default; }}
.rep.juste {{ background: var(--bleu); color: #fff; }}
.rep.faux {{ background: var(--rouge); color: #fff; }}
.rep.juste::before {{ content: "✓ "; }}
.rep.faux::before {{ content: "✗ "; }}
.retour {{ position: relative; margin-top: 18px; background: #f7f3e8; border: 3px double var(--encre); padding: 16px 16px 14px; }}
.tampon {{ position: absolute; top: -22px; right: 10px; transform: rotate(-7deg); font: 400 26px 'Alfa Slab One', Georgia, serif; padding: 2px 12px; border: 4px solid currentColor; background: var(--papier); }}
.tampon.ok {{ color: var(--bleu); }}
.tampon.ko {{ color: var(--rouge); }}
.gain {{ font-weight: 700; color: var(--bleu); }}
.retour p {{ margin-top: 6px; font-size: 16px; }}
.src {{ font-size: 13.5px; color: var(--gris); }}
.src a {{ color: var(--bleu); }}
.suite {{ margin-top: 14px; width: 100%; }}
.signal {{ display: inline-block; margin-top: 8px; font-size: 13.5px; color: var(--rouge); }}
@keyframes tamp {{ from {{ transform: rotate(-7deg) scale(1.8); opacity: 0; }} to {{ transform: rotate(-7deg) scale(1); opacity: 1; }} }}
.tampon {{ animation: tamp .25s ease-out; }}
</style>
<section id="jeu" hidden>
  <div class="hud">
    <div class="vies" id="vies" aria-label="Vies restantes"></div>
    <div class="compteurs tape">
      <span>Score<b id="score">0</b></span>
      <span class="serie">Série<b id="serie">0</b></span>
    </div>
  </div>
  <p class="num tape" id="num"></p>
  <div class="fig" id="fig"></div>
  <h2 class="question" id="question"></h2>
  <div class="reps" id="reps"></div>
  <div class="retour" id="retour" hidden aria-live="polite"></div>
</section>

<style>
#fin {{ padding-top: 16px; text-align: center; }}
.scene {{ position: relative; border: 3px solid var(--encre); box-shadow: 5px 5px 0 var(--encre); background: var(--papier); }}
.allegorie {{ display: block; width: 100%; height: auto; }}
.victoire {{ padding: 26px 10px; background: var(--bleu); color: #f7f3e8; }}
.victoire h2 {{ font-size: clamp(40px, 11vw, 70px); color: #f3d98b; }}
.message {{ font: 400 clamp(20px, 5vw, 26px)/1.25 'Alfa Slab One', Georgia, serif; margin-top: 18px; color: var(--bleu); }}
.bilan {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; margin-top: 16px; }}
.bilan div {{ background: #f7f3e8; border: 2px solid var(--encre); padding: 10px 6px; }}
.bilan b {{ display: block; font: 400 28px 'Alfa Slab One', Georgia, serif; color: var(--bleu); }}
.bilan span {{ font-size: 13.5px; }}
.grade {{ display: inline-block; margin-top: 16px; font: 400 22px 'Alfa Slab One', Georgia, serif; background: var(--or); border: 3px solid var(--encre); padding: 6px 16px; box-shadow: 3px 3px 0 var(--encre); }}
.classement {{ margin-top: 22px; text-align: left; background: #f7f3e8; border: 3px double var(--encre); padding: 14px 16px; }}
.classement h3 {{ font-size: 18px; color: var(--bleu); }}
.classement p {{ font-size: 15px; margin-top: 4px; }}
.classement input {{ width: 100%; font: 16px 'Libre Franklin', Arial, sans-serif; padding: 10px; margin-top: 8px; border: 2px solid var(--encre); background: #fffaf0; }}
.classement label {{ display: block; font-size: 15px; margin-top: 6px; }}
.classement .btn {{ width: 100%; margin-top: 10px; font-size: 17px; padding: 11px 14px; }}
.classement .etat {{ font-size: 14.5px; margin-top: 8px; min-height: 1.2em; }}
.classement .etat.ko {{ color: var(--rouge); }}
.classement .note {{ font-size: 12.5px; color: var(--gris); margin-top: 10px; }}
.top {{ list-style: none; margin-top: 12px; padding: 0; }}
.top li {{ display: grid; grid-template-columns: 2.2em minmax(0, 1fr) auto; gap: 8px; align-items: baseline; padding: 6px 4px; border-bottom: 1px dashed #c9b98f; font-size: 15.5px; }}
.top li b {{ font: 400 17px 'Alfa Slab One', Georgia, serif; color: var(--bleu); }}
.top li:nth-child(1) b {{ color: var(--or); }} .top li:nth-child(2) b, .top li:nth-child(3) b {{ color: var(--rouge); }}
.top .ps {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.top .ps small {{ display: block; font-size: 12.5px; color: var(--gris); }}
.top .pts {{ font-weight: 700; white-space: nowrap; }}
.top li.moi {{ background: #f3e3b0; }}
.top .vide {{ display: block; color: var(--gris); font-size: 14.5px; border: 0; }}
.accueil-classement {{ max-width: 520px; margin: 26px auto 0; }}
.actions {{ display: flex; flex-wrap: wrap; gap: 12px; justify-content: center; margin-top: 22px; }}
.lien {{ display: block; margin-top: 18px; font-size: 15px; color: var(--bleu); }}
</style>
<section id="fin" hidden>
  <div class="scene" id="scene"></div>
  <p class="message" id="message"></p>
  <div class="bilan">
    <div><b id="f-score">0</b><span>points</span></div>
    <div><b id="f-bonnes">0</b><span>bonnes réponses</span></div>
    <div><b id="f-serie">0</b><span>meilleure série</span></div>
  </div>
  <p class="grade" id="f-grade"></p>
  <p class="record tape" id="f-record"></p>
  <div class="classement">
    <h3 class="titre">Le classement des militants</h3>
    <form id="f-classement" novalidate>
      <label for="pseudo">Entre ton pseudo pour inscrire ce score :</label>
      <input id="pseudo" type="text" maxlength="20" autocomplete="nickname" placeholder="Ton pseudo (20 caractères maximum)">
      <button class="btn bleu" id="envoyer" type="submit">J’ENTRE AU CLASSEMENT</button>
      <p class="etat" id="etat" aria-live="polite"></p>
    </form>
    <ol class="top" id="top-fin"></ol>
    <p class="note">Les 20 meilleurs scores, un par pseudo. Mis à jour toutes les cinq minutes environ. Seuls le pseudo et le score sont publiés.</p>
  </div>
  <div class="actions">
    <button class="btn rouge" id="rejouer">REJOUER</button>
    <a class="btn creme" id="partager" target="_blank" rel="noopener">Partager sur WhatsApp</a>
  </div>
  <a class="lien" href="index.html">← Retour au site du comité</a>
</section>
</main>

<script>
{{
const D = {json.dumps(data, ensure_ascii=False)};
const ALLEGORIE = {json.dumps(ALLEGORIE)};
const COCARDE = {json.dumps(COCARDE)};
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
const icone = k => '<svg viewBox="0 0 24 24">' + D.icones[k] + '</svg>';
const melange = a => {{ for (let i = a.length - 1; i > 0; i--) {{ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }} return a; }};
const grade = s => D.grades.filter(g => s >= g[0]).pop()[1];
const points = serie => serie >= 6 ? 30 : serie >= 3 ? 20 : 10;
const lireRecord = () => {{ try {{ return +localStorage.getItem('bdf-record') || 0; }} catch (e) {{ return 0; }} }};
const ecrireRecord = v => {{ try {{ localStorage.setItem('bdf-record', v); }} catch (e) {{}} }};
let S;

// ── Classement ──
const C = D.classement;
const TOTAL = D.questions.length;
const sansAccents = t => t.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
const INTERDITS = ['connard', 'connasse', 'salope', 'pute', 'encule', 'batard', 'merde', 'nique', 'niker', 'enfoire',
  'bougnoul', 'negre', 'youpin', 'nazi', 'hitler', 'tapette', 'pedale', 'bite', 'couille', 'chier', 'putain', 'abruti', 'debile'];
const MOTS_INTERDITS = ['con', 'cons', 'pd', 'fdp', 'ntm', 'tg', 'sale', 'facho'];
function pseudoValide(p) {{
  if (p.length < 2 || p.length > 20) return 'Ton pseudo doit faire entre 2 et 20 caractères.';
  if (!/^[\\p{{L}}\\p{{N}} ._'-]+$/u.test(p)) return 'Lettres, chiffres, espaces et . _ - seulement.';
  const n = sansAccents(p);
  if (INTERDITS.some(m => n.includes(m)) || n.split(/[^a-z0-9]+/).some(m => MOTS_INTERDITS.includes(m))) return 'Choisis un autre pseudo, s’il te plaît.';
  return '';
}}
const vraisemblable = r => r.score > 0 && r.bonnes >= 0 && r.bonnes <= TOTAL && r.score % 10 === 0
  && r.score >= 10 * r.bonnes && r.score <= 30 * r.bonnes && r.serie <= r.bonnes;
function lireCSV(t) {{
  const lignes = []; let l = [], c = '', g = false;
  for (let i = 0; i < t.length; i++) {{
    const ch = t[i];
    if (g) {{ if (ch === '"') {{ if (t[i + 1] === '"') {{ c += '"'; i++; }} else g = false; }} else c += ch; }}
    else if (ch === '"') g = true;
    else if (ch === ',') {{ l.push(c); c = ''; }}
    else if (ch === '\\n' || ch === '\\r') {{ if (ch === '\\r' && t[i + 1] === '\\n') i++; l.push(c); lignes.push(l); l = []; c = ''; }}
    else c += ch;
  }}
  if (c || l.length) {{ l.push(c); lignes.push(l); }}
  return lignes;
}}
const lirePseudo = () => {{ try {{ return localStorage.getItem('bdf-pseudo') || ''; }} catch (e) {{ return ''; }} }};
const ecrirePseudo = v => {{ try {{ localStorage.setItem('bdf-pseudo', v); }} catch (e) {{}} }};
let lignesClassement = [], ajoutsLocaux = [];
function meilleurs() {{
  const parPseudo = new Map();
  for (const r of lignesClassement.concat(ajoutsLocaux)) {{
    if (!vraisemblable(r) || pseudoValide(r.pseudo)) continue;
    const k = sansAccents(r.pseudo).trim();
    const a = parPseudo.get(k);
    if (!a || r.score > a.score || (r.score === a.score && r.serie > a.serie)) parPseudo.set(k, r);
  }}
  return [...parPseudo.values()].sort((a, b) => b.score - a.score || b.serie - a.serie).slice(0, 20);
}}
function afficherClassement(msg) {{
  const moi = sansAccents(lirePseudo()).trim();
  const top = meilleurs();
  const html = msg ? '<li class="vide">' + esc(msg) + '</li>'
    : top.length ? top.map((r, i) => '<li class="' + (moi && sansAccents(r.pseudo).trim() === moi ? 'moi' : '') + '"><b>' + (i + 1) + '</b><span class="ps">'
        + esc(r.pseudo) + '<small>' + esc(grade(r.score)) + '</small></span><span class="pts">' + r.score + ' pts</span></li>').join('')
    : '<li class="vide">Personne pour l’instant : sois le premier ou la première !</li>';
  $('top-accueil').innerHTML = html; $('top-fin').innerHTML = html;
}}
async function chargerClassement() {{
  if (!C.csv) return afficherClassement('Le classement ouvre très bientôt.');
  try {{
    const r = await fetch(C.csv, {{ cache: 'no-store' }});
    if (!r.ok) throw new Error(r.status);
    const [tete, ...rows] = lireCSV(await r.text());
    const col = nom => tete.findIndex(h => sansAccents(h).startsWith(nom));
    const ip = col('pseudo'), is = col('score'), ib = col('bonnes'), ie = col('meilleure');
    lignesClassement = rows.filter(x => x.length > 1).map(x => ({{ pseudo: (x[ip] || '').trim().slice(0, 20), score: +x[is], bonnes: +x[ib], serie: +x[ie] }}));
    afficherClassement();
  }} catch (e) {{ afficherClassement(lignesClassement.length ? '' : 'Le classement est momentanément indisponible.'); }}
}}
async function envoyerScore(ev) {{
  ev.preventDefault();
  const p = $('pseudo').value.replace(/\\s+/g, ' ').trim();
  const pb = pseudoValide(p);
  const etat = $('etat');
  if (pb) {{ etat.textContent = pb; etat.className = 'etat ko'; return; }}
  if (S.envoye) {{ etat.textContent = 'Ce score est déjà inscrit. Rejoue pour faire mieux !'; etat.className = 'etat'; return; }}
  if (!S.score) {{ etat.textContent = 'Marque au moins un point pour entrer au classement.'; etat.className = 'etat ko'; return; }}
  $('envoyer').disabled = true;
  const corps = new URLSearchParams();
  corps.append(C.champs.pseudo, p); corps.append(C.champs.score, S.score);
  corps.append(C.champs.bonnes, S.bonnes); corps.append(C.champs.serie, S.meilleure);
  try {{
    await fetch(C.formulaire, {{ method: 'POST', mode: 'no-cors', body: corps }});
    S.envoye = true; ecrirePseudo(p);
    ajoutsLocaux.push({{ pseudo: p, score: S.score, bonnes: S.bonnes, serie: S.meilleure }});
    afficherClassement();
    etat.textContent = 'C’est inscrit, ' + p + ' ! Le classement partagé se met à jour d’ici quelques minutes.'; etat.className = 'etat';
  }} catch (e) {{
    etat.textContent = 'L’envoi n’a pas marché. Vérifie ta connexion et réessaie.'; etat.className = 'etat ko';
  }}
  $('envoyer').disabled = false;
}}

function afficher(id) {{
  for (const e of ['accueil', 'jeu', 'fin']) $(e).hidden = e !== id;
  scrollTo(0, 0);
}}
function majRecord() {{
  const r = lireRecord();
  $('record').textContent = r ? 'Ton record sur cet appareil : ' + r + ' points' : '';
}}
function hud() {{
  $('vies').innerHTML = [0, 1, 2].map(i => '<span class="' + (i < S.vies ? '' : 'perdue') + '">' + COCARDE + '</span>').join('');
  $('score').textContent = S.score;
  const m = S.serie >= 6 ? ' ×3' : S.serie >= 3 ? ' ×2' : '';
  $('serie').textContent = S.serie + m;
}}
function demarrer() {{
  S = {{ ordre: melange(D.questions.map((_, i) => i)), i: 0, vies: 3, score: 0, serie: 0, meilleure: 0, bonnes: 0 }};
  afficher('jeu');
  poser();
}}
function poser() {{
  const q = D.questions[S.ordre[S.i]], t = D.themes[q.t], pr = t.presentateurs[q.p];
  hud();
  $('num').textContent = 'Question ' + (S.i + 1) + ' sur ' + D.questions.length;
  $('fig').innerHTML = '<span class="med">' + icone(t.icone) + '</span><span><b>' + esc(pr.figure) + '</b><small>' + esc(pr.role) + '</small><span class="tape">vous interroge sur : ' + esc(t.theme) + '</span></span>';
  $('question').textContent = q.q;
  const choix = melange(q.r.map((txt, k) => ({{ txt, juste: k === 0 }})));
  $('reps').innerHTML = choix.map((c, k) => '<button class="rep" data-k="' + k + '">' + esc(c.txt) + '</button>').join('');
  S.choix = choix;
  $('retour').hidden = true;
  $('reps').querySelector('button').focus({{ preventScroll: true }});
}}
function lienSignal(q) {{
  const txt = 'Bonjour, je signale une erreur possible dans le quiz « La Bataille de France ».\\nQuestion (réf. ' + q.id + ') : « ' + q.q + ' »\\nCe qui ne va pas : ';
  return 'https://wa.me/' + D.signalement + '?text=' + encodeURIComponent(txt);
}}
function repondre(k) {{
  const q = D.questions[S.ordre[S.i]], boutons = [...$('reps').children];
  boutons.forEach(b => b.disabled = true);
  const juste = S.choix[k].juste;
  boutons.forEach((b, j) => {{ if (S.choix[j].juste) b.classList.add('juste'); }});
  let entete;
  if (juste) {{
    S.serie++; S.bonnes++; S.meilleure = Math.max(S.meilleure, S.serie);
    const p = points(S.serie); S.score += p;
    entete = '<span class="tampon ok">EXACT !</span><p class="gain">+' + p + ' points' + (p > 10 ? ' · série de ' + S.serie : '') + '</p>';
  }} else {{
    boutons[k].classList.add('faux');
    S.vies--; S.serie = 0;
    entete = '<span class="tampon ko">RATÉ !</span><p class="gain" style="color:var(--rouge)">' + (S.vies ? 'Une cocarde de perdue. Il t’en reste ' + S.vies + '.' : 'Plus de cocarde…') + '</p>';
  }}
  hud();
  const fini = S.vies === 0 || S.i + 1 >= D.questions.length;
  $('retour').innerHTML = entete + '<p>' + esc(q.e) + '</p><p class="src">Source : <a href="' + esc(q.u) + '" target="_blank" rel="noopener">' + esc(q.s) + '</a></p>' +
    '<a class="signal tape" target="_blank" rel="noopener" href="' + lienSignal(q) + '">Signaler une erreur</a>' +
    '<button class="btn bleu suite" id="suite">' + (fini ? 'VOIR LE BILAN' : 'QUESTION SUIVANTE →') + '</button>';
  $('retour').hidden = false;
  $('suite').focus({{ preventScroll: true }});
  $('retour').scrollIntoView({{ block: 'nearest', behavior: 'smooth' }});
}}
function suivant() {{
  if (S.vies === 0 || S.i + 1 >= D.questions.length) return terminer();
  S.i++; poser(); scrollTo(0, 0);
}}
function terminer() {{
  const perdu = S.vies === 0;
  $('scene').innerHTML = perdu ? ALLEGORIE
    : '<div class="victoire"><h2 class="titre">VICTOIRE !</h2><p class="tape">Tu as répondu aux ' + D.questions.length + ' questions.</p></div>';
  $('message').textContent = perdu ? 'Reprends la lutte !' : 'La France libre tient bon. Bravo !';
  $('f-score').textContent = S.score;
  $('f-bonnes').textContent = S.bonnes;
  $('f-serie').textContent = S.meilleure;
  const g = grade(S.score);
  $('f-grade').textContent = 'Grade : ' + g;
  const ancien = lireRecord();
  if (S.score > ancien) ecrireRecord(S.score);
  $('f-record').textContent = S.score > ancien && ancien ? 'Nouveau record !' : (ancien ? 'Ton record : ' + Math.max(ancien, S.score) + ' points' : '');
  const txt = 'J’ai fait ' + S.score + ' points au quiz « La Bataille de France » du comité Glucksmann de l’Ain. Grade : ' + g + '. À toi de jouer : https://glucksmann-ain.github.io/quiz.html';
  $('partager').href = 'https://wa.me/?text=' + encodeURIComponent(txt);
  $('pseudo').value = lirePseudo(); $('etat').textContent = ''; $('etat').className = 'etat';
  chargerClassement();
  afficher('fin');
}}
$('engager').addEventListener('click', demarrer);
$('rejouer').addEventListener('click', demarrer);
$('reps').addEventListener('click', e => {{ const b = e.target.closest('.rep'); if (b && !b.disabled) repondre(+b.dataset.k); }});
$('retour').addEventListener('click', e => {{ if (e.target.id === 'suite') suivant(); }});
$('f-classement').addEventListener('submit', envoyerScore);
majRecord();
chargerClassement();
}}
</script>
</body>
</html>
"""
    sortie.write_text(bouton_accueil(page, "quiz"), encoding="utf-8")
    return sortie


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "quiz.html"
    print(build(out))
