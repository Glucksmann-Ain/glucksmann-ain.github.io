"""One-page site of the 3e circo support committee, in Martin's charter. Self-contained except fonts (jsDelivr)."""
import base64
from pathlib import Path

N = 49
logo_b64 = base64.b64encode((Path(__file__).resolve().parent / "logo.png").read_bytes()).decode()

WHATSAPP = "https://chat.whatsapp.com/IkdJdXM7Jdf91Dgv9JWmrN"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSc374iOubsHNgPhMQX2XmluijjEIUxfXKpvU74M4sL_fJiR-g/viewform"
OFFICIEL = "https://glucks2027.fr"
LISTES = "https://www.service-public.fr/particuliers/vosdroits/R16396"
SITUATION = "https://www.service-public.fr/particuliers/vosdroits/services-en-ligne-et-formulaires/ISE"
PROCURATION = "https://www.maprocuration.gouv.fr"

import importlib.util as _ilu, sys as _sys, html as _html
_spec = _ilu.spec_from_file_location("build_carnet", Path(__file__).resolve().parent / "build_carnet.py")
_bc = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_bc)
_derniers = _bc.billets("--brouillons" in _sys.argv)
CARNET_BTN = "" if not _derniers else f"""
    <a class="btn" href="carnet.html">
      <span><span class="lbl">Carnet de campagne</span><span class="sub">Meetings, tractages, réunions : la campagne racontée par celles et ceux qui la font</span></span><span class="arr">→</span>
    </a>"""

_spec_ag = _ilu.spec_from_file_location("build_agenda", Path(__file__).resolve().parent / "build_agenda.py")
_ag = _ilu.module_from_spec(_spec_ag); _spec_ag.loader.exec_module(_ag)
events_html = _ag.liste_html()
import json as _json, re
PROPOSER_BTN = "" if not _ag.PROPOSER else f"""
  <a class="btn propose" href="{_html.escape(_ag.PROPOSER)}" target="_blank" rel="noopener">
    <span><span class="lbl">Proposer une action</span><span class="sub">Un tractage, une réunion, un « Au coin du feu » près de chez vous ? Proposez-le, on le publie après validation.</span></span><span class="arr">→</span>
  </a>"""
def agenda_js(**opts):
    """Script commun de l'agenda : masque le passé, ajoute les actions validées, trie, limite ou range par mois."""
    conf = {"csv": _ag.PROPOSITIONS_CSV, "inscription": _ag.INSCRIPTION or "",
            "jours": ["Dim.", "Lun.", "Mar.", "Mer.", "Jeu.", "Ven.", "Sam."], "mois": _ag.MOIS, "moisLongs": _ag.MOIS_LONGS, **opts}
    return ("<script>\n(() => {\n  const C = " + _json.dumps(conf, ensure_ascii=False) + ";\n"
            + (Path(__file__).resolve().parent / "agenda.js").read_text(encoding="utf-8") + "\n})();\n</script>")


ACCUEIL_MAX = 5  # rendez-vous affichés sur l'accueil ; les autres sont sur agenda.html
ABO_WEBCAL = "webcal://glucksmann-ain.github.io/agenda.ics"
ABO_GOOGLE = "https://calendar.google.com/calendar/render?cid=" + __import__("urllib.parse").parse.quote("webcal://glucksmann-ain.github.io/agenda.ics", safe="")

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>L’Ain avec Glucksmann · Comité de soutien de la 3e circonscription de l’Ain</title>
<meta name="claude:search" content="Page d’accueil du comité de soutien à Raphaël Glucksmann pour la présidentielle 2027 dans la 3e circonscription de l’Ain. On y rejoint le groupe WhatsApp, on s’inscrit pour s’engager, on consulte l’agenda des actions et les liens pour voter. Mise en page bleu nuit et magenta, façon page de liens de campagne.">
<meta name="description" content="Comité de soutien local à Raphaël Glucksmann dans la 3e circonscription de l’Ain : rejoindre le groupe, s’engager, les prochains rendez-vous.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/anton@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/700.css">
<style>
  :root {{ --bleu: #283583; --bleu-fonce: #1d2766; --mag: #E6007E; --fond: #eef0f8; --texte: #1c2040; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  [hidden] {{ display: none !important; }}
  body {{ font-family: 'Open Sans', system-ui, sans-serif; background: var(--fond); color: var(--texte); line-height: 1.45; }}
  .cond {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-weight: 400; letter-spacing: .3px; }}
  .wrap {{ max-width: 560px; margin: 0 auto; padding: 0 18px; }}
  header {{ background: var(--bleu); color: #fff; padding: 28px 0 30px; }}
  header .top {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .box {{ display: inline-block; padding: 2px 9px 1px; line-height: 1.2; }}
  .w {{ background: #fff; color: var(--bleu); }}
  .m {{ background: var(--mag); color: #fff; }}
  .kicker {{ font-size: 15px; }}
  .logo {{ width: 128px; height: auto; display: block; }}
  h1 {{ font-size: clamp(40px, 11vw, 58px); line-height: 1.0; margin-top: 14px; }}
  h1 .pk {{ color: var(--mag); display: block; }}
  .tags {{ margin-top: 12px; font-size: 15px; display: flex; flex-wrap: wrap; gap: 6px; }}
  .intro {{ margin-top: 16px; font-size: 15px; opacity: .95; }}
  main {{ padding: 22px 0 8px; }}
  .links {{ display: grid; gap: 12px; }}
  .btn {{ display: flex; align-items: center; gap: 14px; text-decoration: none; background: #fff; color: var(--texte);
          border-radius: 10px; padding: 15px 16px; box-shadow: 0 1px 2px rgba(20,25,70,.12); border-left: 6px solid var(--bleu); }}
  .btn:hover, .btn:focus-visible {{ transform: translateY(-1px); box-shadow: 0 4px 12px rgba(20,25,70,.16); outline: none; }}
  .btn.main {{ background: var(--mag); color: #fff; border-left-color: var(--bleu-fonce); }}
  .btn .lbl {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-size: 21px; line-height: 1.1; display: block; }}
  .btn .sub {{ font-size: 13.5px; display: block; margin-top: 3px; opacity: .85; }}
  .btn .arr {{ margin-left: auto; font-size: 22px; font-weight: 700; }}
  h2 {{ font-size: 22px; margin: 30px 0 12px; }}
  h2 .box {{ font-size: 22px; }}
  .agenda {{ list-style: none; display: grid; gap: 10px; }}
  .ev {{ display: flex; gap: 14px; background: #fff; border-radius: 10px; padding: 12px 14px; box-shadow: 0 1px 2px rgba(20,25,70,.12); }}
  .date {{ flex: 0 0 58px; background: var(--bleu); color: #fff; border-radius: 8px; text-align: center; padding: 6px 0 7px; display: flex; flex-direction: column; }}
  .date .d, .date .m {{ font-size: 12px; font-weight: 600; text-transform: uppercase; }}
  .date .n {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; font-size: 28px; line-height: 1.05; }}
  .what .t {{ font-weight: 700; font-size: 15.5px; }}
  .what .s {{ font-size: 13.5px; margin-top: 3px; color: #474c70; }}
  .acts {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }}
  .acts .lab {{ flex-basis: 100%; font-size: 12.5px; color: #474c70; }}
  .ev .date {{ align-self: flex-start; }}
  .act {{ font-size: 13px; font-weight: 600; color: var(--bleu); text-decoration: none; border: 1.5px solid var(--bleu); border-radius: 999px; padding: 6px 11px; min-height: 36px; display: inline-flex; align-items: center; }}
  .act.ins {{ background: var(--mag); border-color: var(--mag); color: #fff; }}
  .btn.propose, .btn.agenda-plus {{ margin-top: 10px; border-left-color: var(--mag); }}
  .agenda-vide {{ font-size: 14.5px; color: #474c70; }}
  .agenda .mois {{ font-size: 20px; margin-top: 10px; }}
  .abo {{ margin-top: 10px; font-size: 13.5px; color: #474c70; }}
  .abo a {{ color: var(--bleu); font-weight: 600; }}
  .vote {{ display: grid; gap: 10px; }}
  .vote .btn {{ border-left-color: var(--mag); }}
  .vote .lbl {{ font-size: 18px; }}
  .contact {{ margin-top: 30px; background: var(--bleu); color: #fff; border-radius: 10px; padding: 18px; text-align: center; }}
  .contact .cond {{ font-size: 18px; }}
  .contact a {{ color: #fff; font-weight: 700; font-size: 22px; text-decoration: none; display: inline-block; margin-top: 6px; }}
  footer {{ padding: 22px 0 34px; font-size: 12.5px; color: #555b80; text-align: center; }}
  footer a {{ color: var(--bleu); }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="top">
      <div class="cond kicker"><span class="box w">Comité de soutien</span></div>
      <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Raphaël Glucksmann 2027">
    </div>
    <h1 class="cond">L’Ain avec<span class="pk">Glucksmann</span></h1>
    <div class="cond tags"><span class="box m">3ème circonscription</span><span class="box w">de l’Ain</span></div>
    <p class="intro">Pays de Gex et Pays bellegardien : militants et sympathisants, encartés ou non, on se mobilise ensemble pour Raphaël Glucksmann.</p>
  </div>
</header>

<main class="wrap">
  <div class="links">
    <a class="btn main" href="{WHATSAPP}" target="_blank" rel="noopener">
      <span><span class="lbl">Rejoindre le groupe WhatsApp</span><span class="sub">Les rendez-vous et les nouvelles du comité de soutien</span></span><span class="arr">→</span>
    </a>
    <a class="btn" href="{FORM}" target="_blank" rel="noopener">
      <span><span class="lbl">Je veux m’engager</span><span class="sub">Tracter, boîter, coller, accueillir un café débat : dites-nous comment aider</span></span><span class="arr">→</span>
    </a>
    <a class="btn" href="programme.html">
      <span><span class="lbl">Le programme en {N} propositions</span><span class="sub">Pouvoir d’achat, transports, énergie, Europe… avec recherche par thème</span></span><span class="arr">→</span>
    </a>
    <a class="btn" href="comparatifs.html">
      <span><span class="lbl">Comparer les programmes</span><span class="sub">Ce que proposent les candidats, thème par thème, expliqué simplement</span></span><span class="arr">→</span>
    </a>
    <a class="btn" href="quiz.html">
      <span><span class="lbl">Le quiz : La Bataille de France</span><span class="sub">Testez vos connaissances : 3 vies, des séries, de Recrue à Général</span></span><span class="arr">→</span>
    </a>{CARNET_BTN}
    <a class="btn" href="outils.html">
      <span><span class="lbl">Boîte à outils</span><span class="sub">Tract, livret, discours et visuels à télécharger et partager</span></span><span class="arr">→</span>
    </a>
    <a class="btn" href="{OFFICIEL}" target="_blank" rel="noopener">
      <span><span class="lbl">Le site officiel de la campagne</span><span class="sub">glucks2027.fr : actualités et dons</span></span><span class="arr">→</span>
    </a>
  </div>

  <h2 class="cond"><span class="box m">Prochains rendez-vous</span></h2>
  <ul class="agenda">
{events_html}
  </ul>
  <p class="agenda-vide" hidden>Pas de rendez-vous prévu pour l’instant : les prochains arrivent bientôt.</p>
  <a class="btn agenda-plus" href="agenda.html">
    <span><span class="lbl">Tout l’agenda</span><span class="sub">Le calendrier complet et l’abonnement à votre agenda</span></span><span class="arr">→</span>
  </a>{PROPOSER_BTN}

  <h2 class="cond"><span class="box m">Pour voter en 2027</span></h2>
  <div class="vote">
    <a class="btn" href="{SITUATION}" target="_blank" rel="noopener"><span><span class="lbl">Vérifier mon inscription</span><span class="sub">Sur service-public.fr</span></span><span class="arr">→</span></a>
    <a class="btn" href="{LISTES}" target="_blank" rel="noopener"><span><span class="lbl">M’inscrire sur les listes électorales</span><span class="sub">Démarche en ligne sur service-public.fr</span></span><span class="arr">→</span></a>
    <a class="btn" href="{PROCURATION}" target="_blank" rel="noopener"><span><span class="lbl">Faire une procuration</span><span class="sub">Absent le jour du vote ? Sur maprocuration.gouv.fr</span></span><span class="arr">→</span></a>
  </div>

  <div class="contact">
    <p class="cond">Une question ? Contactez-nous</p>
    <a href="tel:+33652615746">06 52 61 57 46</a>
  </div>
</main>

<footer class="wrap">
  <p>Page du comité de soutien local de la 3e circonscription de l’Ain. Site officiel de la campagne : <a href="{OFFICIEL}">glucks2027.fr</a>. Hébergement : GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis).</p>
</footer>
{agenda_js(limite=ACCUEIL_MAX)}
</body>
</html>
"""
# --- Page « Agenda » : tous les rendez-vous à venir, rangés par mois
_head = html[:html.index("<header>")]
_head = _head.replace(html[html.index("<title>"):html.index("</title>") + 8], "<title>Agenda · L’Ain avec Glucksmann · 3e circonscription de l’Ain</title>")
_head = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Agenda complet du comité de soutien à Raphaël Glucksmann dans la 3e circonscription de l’Ain : tous les rendez-vous à venir rangés par mois, inscription, ajout à son agenda, abonnement et proposition d’une action.">', _head)
_head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Tous les rendez-vous du comité de soutien à Raphaël Glucksmann dans la 3e circonscription de l’Ain.">', _head)
_head = _head.replace("</style>", "  .back {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; opacity: .9; }}\n</style>".replace("{{", "{").replace("}}", "}"))
agenda_page = _head + f"""<header>
  <div class="wrap">
    <div class="top">
      <a class="back" href="index.html">← Accueil du comité</a>
      <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Raphaël Glucksmann 2027">
    </div>
    <h1 class="cond"><span class="box w">Agenda</span></h1>
    <p class="intro">Tous les rendez-vous du comité : inscrivez-vous, ajoutez-les à votre agenda, ou proposez une action près de chez vous.</p>
  </div>
</header>

<main class="wrap">
  <ul class="agenda">
{events_html}
  </ul>
  <p class="agenda-vide" hidden>Pas de rendez-vous prévu pour l’instant : les prochains arrivent bientôt.</p>{PROPOSER_BTN}
  <p class="abo">Tous les rendez-vous dans votre agenda, mis à jour automatiquement : <a href="{ABO_WEBCAL}">iPhone, Mac, Outlook</a> · <a href="{ABO_GOOGLE}" target="_blank" rel="noopener">Google Agenda</a></p>
</main>

<footer class="wrap">
  <p>Page du comité de soutien local de la 3e circonscription de l’Ain. Site officiel de la campagne : <a href="{OFFICIEL}">glucks2027.fr</a>. Hébergement : GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis).</p>
</footer>
{agenda_js(parMois=True)}
</body>
</html>
"""
(Path(__file__).resolve().parent.parent / "agenda.html").write_text(agenda_page, encoding="utf-8")

out = (Path(__file__).resolve().parent.parent / "index.html")
out.write_text(html, encoding="utf-8")
print(out, len(html))
