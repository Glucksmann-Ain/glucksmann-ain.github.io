"""Build quiz.html : le quiz « La Bataille de France » (données : quiz.py).
Usage : python3 build_quiz.py [chemin de sortie]  (par défaut ../quiz.html)"""
import hashlib, importlib.util, json, math, sys
from pathlib import Path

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
ALLEGORIE = f"""<svg viewBox="0 0 640 400" role="img" aria-label="Un aigle, un ours et un dragon attablés, hilares" class="allegorie">
<rect width="640" height="400" fill="#efe3c4"/>
<g opacity=".55">{rayons(320, 330, 28, 520, "#e2cf9c", "#efe3c4")}</g>
<g stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
  <!-- ours -->
  <ellipse cx="150" cy="335" rx="108" ry="62" fill="#6e4226"/>
  <circle cx="92" cy="158" r="25" fill="#8b5a33"/><circle cx="92" cy="158" r="12" fill="#c48a5a" stroke-width="3"/>
  <circle cx="208" cy="158" r="25" fill="#8b5a33"/><circle cx="208" cy="158" r="12" fill="#c48a5a" stroke-width="3"/>
  <circle cx="150" cy="215" r="72" fill="#8b5a33"/>
  <ellipse cx="150" cy="248" rx="42" ry="32" fill="#dcb98f"/>
  <ellipse cx="150" cy="230" rx="15" ry="10" fill="{INK}"/>
  <path d="M108 200 q13 -15 26 0 M166 200 q13 -15 26 0" fill="none" stroke-width="5"/>
  <path d="M126 252 q24 40 48 0 z" fill="#7a1b1b"/>
  <ellipse cx="150" cy="270" rx="11" ry="6" fill="#d0575a" stroke-width="2"/>
  <path d="M118 212 q-6 10 0 16 q6 -6 0 -16z" fill="#7fb3d5" stroke-width="2"/>
  <ellipse cx="92" cy="322" rx="30" ry="15" fill="#8b5a33"/>
  <!-- aigle -->
  <path d="M218 335 Q236 252 320 256 Q404 252 422 335 Z" fill="#5a3a22"/>
  <path d="M268 232 Q258 160 320 138 Q382 160 372 232 Q352 266 320 266 Q288 266 268 232 Z" fill="#f7f3e8"/>
  <path d="M296 146 l8 -15 l7 12 l9 -16 l7 13 l9 -14" fill="none" stroke-width="3"/>
  <path d="M282 192 q15 -14 30 0 M328 192 q15 -14 30 0" fill="none" stroke-width="5"/>
  <path d="M276 178 l34 8 M364 178 l-34 8" fill="none" stroke-width="5"/>
  <path d="M298 206 Q320 190 342 206 L338 230 Q320 222 302 230 Z" fill="#e8b32c"/>
  <path d="M304 234 Q320 248 336 234 Q330 262 320 262 Q310 262 304 234 Z" fill="#7a1b1b"/>
  <path d="M313 228 Q320 246 327 228" fill="#e8b32c" stroke-width="3"/>
  <path d="M308 252 Q320 270 332 252 Q320 258 308 252 Z" fill="#e8b32c" stroke-width="3"/>
  <path d="M288 322 l-8 14 M300 322 l-2 16 M312 322 l4 14 M328 322 l-4 14 M340 322 l2 16 M352 322 l8 14" fill="none" stroke="#e8b32c" stroke-width="6"/>
  <!-- dragon -->
  <path d="M398 335 Q418 258 490 262 Q562 258 582 335 Z" fill="#8f1d1d"/>
  <path d="M456 168 Q440 118 416 104 Q446 126 464 162 Z" fill="#d9a520"/>
  <path d="M524 168 Q540 118 564 104 Q534 126 516 162 Z" fill="#d9a520"/>
  <path d="M428 232 Q426 166 490 154 Q554 166 552 232 Q550 272 490 274 Q430 272 428 232 Z" fill="#c8312c"/>
  <path d="M432 200 l-16 -6 l12 16 l-18 4 l18 10 M548 200 l16 -6 l-12 16 l18 4 l-18 10" fill="#d9a520" stroke-width="3"/>
  <path d="M454 196 q14 -14 28 0 M498 196 q14 -14 28 0" fill="none" stroke-width="5"/>
  <ellipse cx="478" cy="220" rx="5" ry="3" fill="{INK}" stroke-width="2"/><ellipse cx="502" cy="220" rx="5" ry="3" fill="{INK}" stroke-width="2"/>
  <path d="M450 234 Q490 300 530 234 Z" fill="#4a0f0f"/>
  <path d="M458 236 l6 10 l6 -9 l6 10 l6 -10 l6 10 l6 -10 l6 10 l6 -10 l6 10 l6 -9" fill="#fff" stroke-width="2"/>
  <path d="M448 226 Q408 228 392 262 M532 226 Q572 228 588 262" fill="none" stroke="#d9a520" stroke-width="5"/>
  <!-- table -->
  <rect x="14" y="318" width="612" height="82" fill="#7a4a2a"/>
  <path d="M14 330 H626" stroke="#a0683e" stroke-width="3"/>
</g>
<g font-family="'Alfa Slab One', Georgia, serif" font-size="26" fill="{INK}">
  <text x="28" y="110" transform="rotate(-10 28 110)">HA HA !</text>
  <text x="262" y="94">HO HO !</text>
  <text x="566" y="150" transform="rotate(12 566 150)">HÉ HÉ !</text>
</g>
</svg>"""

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
        "themes": {k: {"figure": f, "role": r, "theme": t, "icone": i} for k, (f, r, t, i) in Q.THEMES.items()},
        "questions": [{"id": hashlib.sha1(q.encode()).hexdigest()[:6], "t": t, "q": q, "r": r, "e": e, "s": s[0], "u": s[1]} for t, q, r, e, s in Q.QUESTIONS],
        "signalement": "33652615746",
        "grades": Q.GRADES,
        "icones": ICONES,
    }
    for x in data["questions"]:
        assert x["t"] in data["themes"] and len(x["r"]) == 4
    n = len(data["questions"])
    figures = "".join(
        f'<li><span class="med">{"<svg viewBox=%s0 0 24 24%s>" % (chr(34), chr(34)) + ICONES[i] + "</svg>"}</span>'
        f'<span><b>{f}</b><small>{t}</small></span></li>'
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
  <div class="etatmajor">
    <h2 class="titre">L’état-major qui vous interroge</h2>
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
.gameover {{ position: absolute; left: 50%; top: 86%; transform: translate(-50%, -50%) rotate(-9deg); font: 400 clamp(38px, 11vw, 78px)/1 'Alfa Slab One', Georgia, serif; color: var(--rouge); border: 6px double var(--rouge); padding: 6px 18px; background: rgba(239,227,196,.78); white-space: nowrap; }}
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
.classement input {{ width: 100%; font: 16px 'Libre Franklin', Arial, sans-serif; padding: 10px; margin-top: 8px; border: 2px solid var(--gris); background: #eee6d2; }}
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
    <p>Bientôt : entre ton pseudo pour entrer au classement.</p>
    <input type="text" maxlength="20" placeholder="Ton pseudo (20 caractères maximum)" disabled aria-label="Pseudo, bientôt disponible">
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
  const q = D.questions[S.ordre[S.i]], t = D.themes[q.t];
  hud();
  $('num').textContent = 'Question ' + (S.i + 1) + ' sur ' + D.questions.length;
  $('fig').innerHTML = '<span class="med">' + icone(t.icone) + '</span><span><b>' + esc(t.figure) + '</b><small>' + esc(t.role) + '</small><span class="tape">vous interroge sur : ' + esc(t.theme) + '</span></span>';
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
  $('scene').innerHTML = perdu ? ALLEGORIE + '<div class="gameover">GAME OVER</div>'
    : '<div class="victoire"><h2 class="titre">VICTOIRE !</h2><p class="tape">Tu as répondu aux ' + D.questions.length + ' questions.</p></div>';
  $('message').textContent = perdu ? 'Les empires rigolent… Reprends le combat !' : 'La France libre tient bon. Bravo !';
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
  afficher('fin');
}}
$('engager').addEventListener('click', demarrer);
$('rejouer').addEventListener('click', demarrer);
$('reps').addEventListener('click', e => {{ const b = e.target.closest('.rep'); if (b && !b.disabled) repondre(+b.dataset.k); }});
$('retour').addEventListener('click', e => {{ if (e.target.id === 'suite') suivant(); }});
majRecord();
}}
</script>
</body>
</html>
"""
    sortie.write_text(page, encoding="utf-8")
    return sortie


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "quiz.html"
    print(build(out))
