"""Génère outils.html (boîte à outils) à partir de outils.py."""
import base64, html, importlib.util, urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
import sys as _sys; from pathlib import Path as _P; _sys.path.insert(0, str(_P(__file__).resolve().parent)); from accueil import bouton_accueil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = "https://glucksmann-ain.github.io"
PARIS = ZoneInfo("Europe/Paris")


def rubriques():
    spec = importlib.util.spec_from_file_location("outils", HERE / "outils.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for r in mod.RUBRIQUES:
        for o in r["outils"]:
            for k in ("fichier", "apercu"):
                assert (ROOT / "outils" / o[k]).exists(), f"Fichier manquant : outils/{o[k]}"
    return mod.RUBRIQUES


def carte(o):
    e = html.escape
    url = f"{SITE}/outils/{o['fichier']}"
    wa = "https://wa.me/?text=" + urllib.parse.quote(f"{o['titre']} : {url}")
    fin = ""
    if o.get("jusqu_au"):
        fin = ' data-fin="' + datetime.combine(date.fromisoformat(o["jusqu_au"]) + timedelta(days=1), datetime.min.time(), PARIS).isoformat() + '"'
    return f"""    <li class="outil"{fin}>
      <a class="thumb" href="outils/{e(o['fichier'])}" target="_blank" rel="noopener"><img src="outils/{e(o['apercu'])}" alt="Aperçu : {e(o['titre'])}" loading="lazy"></a>
      <div class="info">
        <h3>{e(o['titre'])}</h3>
        <p class="d">{e(o['description'])}</p>
        <p class="f">{e(o['format'])}</p>
        <div class="acts">
          <a class="act dl" href="outils/{e(o['fichier'])}" download>Télécharger</a>
          <a class="act" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
          <button class="act cp" type="button" data-url="{url}">Copier le lien</button>
        </div>
      </div>
    </li>"""


def construire():
    logo_b64 = base64.b64encode((HERE / "logo.png").read_bytes()).decode()
    blocs = []
    for r in rubriques():
        cartes = "\n".join(carte(o) for o in r["outils"])
        blocs.append(f"""  <section class="rub">
    <h2 class="cond"><span class="box m">{html.escape(r['titre'])}</span></h2>
    <p class="ri">{html.escape(r['intro'])}</p>
    <ul class="liste">
{cartes}
    </ul>
  </section>""")
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Boîte à outils · Glucksmann 2027 · 3e circonscription de l’Ain</title>
<meta name="claude:search" content="Boîte à outils du comité de soutien à Raphaël Glucksmann dans la 3e circonscription de l’Ain : tract, livret de programme, discours, fiche pour le tractage et visuels à télécharger, à envoyer sur WhatsApp ou à copier en lien. Page bleu nuit et magenta, façon kit militant.">
<meta name="description" content="Tracts, livret, discours, fiches et visuels de la campagne à télécharger et partager.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/anton@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/700.css">
<style>
  :root {{ --bleu: #283583; --mag: #E6007E; --fond: #eef0f8; --texte: #1c2040; --gris: #4d5278; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Open Sans', system-ui, sans-serif; background: var(--fond); color: var(--texte); line-height: 1.45; }}
  .cond {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-weight: 400; letter-spacing: .3px; }}
  .wrap {{ max-width: 760px; margin: 0 auto; padding: 0 18px; }}
  header {{ background: var(--bleu); color: #fff; padding: 18px 0 24px; }}
  header .top {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .back {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; opacity: .9; }}
  .logo {{ width: 104px; height: auto; display: block; }}
  .box {{ display: inline-block; padding: 2px 9px 1px; line-height: 1.2; }}
  .w {{ background: #fff; color: var(--bleu); }}
  .m {{ background: var(--mag); color: #fff; }}
  h1 {{ font-size: clamp(36px, 9vw, 54px); line-height: 1.0; margin-top: 14px; }}
  .intro {{ margin-top: 14px; font-size: 14.5px; opacity: .95; max-width: 600px; }}
  main {{ padding: 6px 0 10px; }}
  h2 {{ font-size: 22px; margin: 24px 0 4px; }}
  .ri {{ font-size: 14px; color: var(--gris); margin-bottom: 10px; }}
  .liste {{ list-style: none; display: grid; gap: 10px; }}
  .outil {{ display: flex; gap: 14px; background: #fff; border-radius: 10px; padding: 12px; box-shadow: 0 1px 2px rgba(20,25,70,.12); }}
  .thumb {{ flex: 0 0 92px; align-self: flex-start; }}
  .thumb img {{ width: 92px; height: auto; display: block; border-radius: 6px; border: 1px solid #d9dcec; background: #fff; }}
  .info {{ min-width: 0; }}
  .info h3 {{ font-size: 16px; line-height: 1.3; color: var(--bleu); }}
  .info .d {{ font-size: 14px; margin-top: 3px; }}
  .info .f {{ font-size: 12.5px; color: var(--gris); margin-top: 3px; }}
  .acts {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }}
  .act {{ font: inherit; font-size: 13px; font-weight: 600; color: var(--bleu); background: #fff; text-decoration: none; border: 1.5px solid var(--bleu);
          border-radius: 999px; padding: 6px 11px; min-height: 36px; display: inline-flex; align-items: center; cursor: pointer; }}
  .act.dl {{ background: var(--bleu); color: #fff; }}
  footer {{ padding: 20px 0 34px; font-size: 12.5px; color: var(--gris); text-align: center; }}
  footer a {{ color: var(--bleu); }}
  @media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation: none !important; transition: none !important; }} }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="top">
      <a class="back" href="index.html">← Accueil du comité</a>
      <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Raphaël Glucksmann 2027">
    </div>
    <h1 class="cond"><span class="box w">Boîte</span> <span class="box m">à outils</span></h1>
    <p class="intro">Les documents et visuels de la campagne, prêts à imprimer, à envoyer sur WhatsApp ou à partager sur les réseaux.</p>
  </div>
</header>

<main class="wrap">
{chr(10).join(blocs)}
</main>

<footer class="wrap">
  <p>Page du comité de soutien local de la 3e circonscription de l’Ain. Site officiel de la campagne : <a href="https://glucks2027.fr">glucks2027.fr</a>. Hébergement : GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis).</p>
</footer>
<script>
{{
  const now = new Date();
  for (const li of document.querySelectorAll('.outil[data-fin]')) {{
    if (new Date(li.dataset.fin) < now) li.remove();
  }}
  for (const b of document.querySelectorAll('.cp')) {{
    b.addEventListener('click', async () => {{
      try {{ await navigator.clipboard.writeText(b.dataset.url); b.textContent = 'Lien copié'; }}
      catch (e) {{ b.textContent = b.dataset.url; }}
    }});
  }}
}}
</script>
</body>
</html>
"""
    (ROOT / "outils.html").write_text(bouton_accueil(page), encoding="utf-8")
    print(ROOT / "outils.html")


if __name__ == "__main__":
    construire()
