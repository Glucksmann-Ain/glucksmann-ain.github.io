"""Génère carnet.html à partir de carnet.py.

python3 build_carnet.py              -> billets publiés seulement
python3 build_carnet.py --brouillons -> inclut les brouillons (aperçu local, ne pas pousser)
"""
import base64, html, importlib.util, json, os, sys, urllib.parse
from datetime import date
from pathlib import Path
import sys as _sys; from pathlib import Path as _P; _sys.path.insert(0, str(_P(__file__).resolve().parent)); from accueil import bouton_accueil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = "https://glucksmann-ain.github.io"
WHATSAPP = "https://chat.whatsapp.com/IkdJdXM7Jdf91Dgv9JWmrN"
# Billets proposés par les militants : formulaire « Proposer un billet pour le carnet de campagne » (bouton en bas de
# page) et onglet « Publié » de son classeur (lignes au statut « publié », sans nom ni téléphone), publié sur le web en
# CSV et lu directement par la page (carnet.js). Les photos se récupèrent par WhatsApp et s'ajoutent dans carnet.py.
PROPOSER_BILLET = "https://docs.google.com/forms/d/e/1FAIpQLSfXQwr2sXqY_eBVgo6H-ewizzfqQtka1iHRr3-JMQXsAfQWUg/viewform"
BILLETS_CSV = (os.environ.get("BILLETS_CSV") or
    "https://docs.google.com/spreadsheets/d/e/2PACX-1vTqGJqT0HjSWiVKRBwsCz0upHNhUP61zVXpe8iTyonxY9DsiCEl65YiAm2UPeuI2jNSN0rwdiLOQOrp/pub?gid=241330024&single=true&output=csv")
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def charger():
    spec = importlib.util.spec_from_file_location("carnet", HERE / "carnet.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BILLETS


def billets(avec_brouillons=False):
    bs = [b for b in charger() if avec_brouillons or not b.get("brouillon")]
    for b in bs:
        assert b.get("auteur", "").strip(), f"Billet sans auteur : {b['slug']}"
    return sorted(bs, key=lambda b: b["date"], reverse=True)


def date_fr(iso):
    d = date.fromisoformat(iso)
    return f"{d.day}{'er' if d.day == 1 else ''} {MOIS[d.month - 1]} {d.year}"


def article(b):
    e = html.escape
    url = f"{SITE}/carnet.html#{b['slug']}"
    wa = "https://wa.me/?text=" + urllib.parse.quote(f"{b['titre']} – {url}")
    lieu = f" · {e(b['lieu'])}" if b.get("lieu") else ""
    photos = "".join(
        f'<figure><img src="carnet/{e(p["fichier"])}" alt="{e(p["alt"])}" loading="lazy">'
        + (f'<figcaption>{e(p["legende"])}</figcaption>' if p.get("legende") else "")
        + "</figure>"
        for p in b.get("photos", [])
    )
    corps = "".join(f"<p>{p}</p>" for p in b["corps"])
    brouillon = '<p class="draft">Brouillon, non publié</p>' if b.get("brouillon") else ""
    return f"""<article class="billet" id="{e(b['slug'])}" data-date="{e(b['date'])}">
  {brouillon}<p class="when">{date_fr(b['date'])}{lieu}</p>
  <h2>{e(b['titre'])}</h2>
  <p class="by">Par {e(b['auteur'])}</p>
  {f'<div class="photos">{photos}</div>' if photos else ''}
  <div class="txt">{corps}</div>
  <div class="share">
    <a class="sh wa" href="{wa}" target="_blank" rel="noopener">Partager sur WhatsApp</a>
    <button class="sh cp" type="button" data-url="{url}">Copier le lien</button>
  </div>
</article>"""


def construire(avec_brouillons=False):
    logo_b64 = base64.b64encode((HERE / "logo.png").read_bytes()).decode()
    conf = {"csv": BILLETS_CSV, "site": SITE, "mois": MOIS}
    script = ("<script>\n(() => {\n  const C = " + json.dumps(conf, ensure_ascii=False) + ";\n"
              + (HERE / "carnet.js").read_text(encoding="utf-8") + "\n})();\n</script>")
    bs = billets(avec_brouillons)
    articles = "\n".join(article(b) for b in bs) + ('\n<p class="empty"' + (" hidden" if bs else "") + ">Le premier billet arrive très bientôt.</p>")
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Carnet de campagne · Glucksmann 2027 · L’Ain avec Glucksmann</title>
<meta name="claude:search" content="Carnet de campagne des comités de soutien à Raphaël Glucksmann dans l’Ain : récits de meetings, tractages et réunions, écrits par les militants, avec photos et lien de partage pour chaque billet. Page bleu nuit et magenta, façon blog de campagne.">
<meta name="description" content="Récits de campagne des comités de soutien Glucksmann 2027 de l’Ain.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/anton@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/700.css">
<style>
  :root {{ --bleu: #283583; --mag: #E6007E; --fond: #eef0f8; --texte: #1c2040; --gris: #4d5278; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Open Sans', system-ui, sans-serif; background: var(--fond); color: var(--texte); line-height: 1.5; }}
  .cond {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-weight: 400; letter-spacing: .3px; }}
  .wrap {{ max-width: 720px; margin: 0 auto; padding: 0 18px; }}
  header {{ background: var(--bleu); color: #fff; padding: 18px 0 24px; }}
  header .top {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .back {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; opacity: .9; }}
  .logo {{ width: 104px; height: auto; display: block; }}
  .box {{ display: inline-block; padding: 2px 9px 1px; line-height: 1.2; }}
  .w {{ background: #fff; color: var(--bleu); }}
  .m {{ background: var(--mag); color: #fff; }}
  h1 {{ font-size: clamp(36px, 9vw, 54px); line-height: 1.0; margin-top: 14px; }}
  .intro {{ margin-top: 14px; font-size: 14.5px; opacity: .95; max-width: 600px; }}
  main {{ padding: 18px 0 10px; display: grid; gap: 16px; }}
  .billet {{ background: #fff; border-radius: 10px; padding: 18px 18px 16px; box-shadow: 0 1px 2px rgba(20,25,70,.12); border-top: 5px solid var(--mag); scroll-margin-top: 12px; }}
  .draft {{ display: inline-block; font-size: 12px; font-weight: 700; color: #b0005f; background: #fde6f2; padding: 2px 8px; border-radius: 6px; margin-bottom: 8px; }}
  .when {{ font-size: 13px; font-weight: 600; color: var(--gris); }}
  .billet h2 {{ font-size: 23px; line-height: 1.2; color: var(--bleu); margin-top: 4px; }}
  .photos {{ display: grid; gap: 8px; margin-top: 14px; }}
  .photos img {{ width: 100%; height: auto; display: block; border-radius: 8px; }}
  figcaption {{ font-size: 12.5px; color: var(--gris); margin-top: 4px; }}
  .txt {{ margin-top: 12px; font-size: 16px; }}
  .txt p + p {{ margin-top: 12px; }}
  .txt a {{ color: var(--bleu); font-weight: 600; }}
  .by {{ margin-top: 6px; font-size: 14.5px; font-weight: 700; color: var(--mag); }}
  .share {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }}
  .sh {{ font: inherit; font-size: 14px; font-weight: 600; padding: 9px 14px; border-radius: 8px; border: 1.5px solid var(--bleu);
         background: #fff; color: var(--bleu); text-decoration: none; cursor: pointer; min-height: 44px; display: inline-flex; align-items: center; }}
  .sh.wa {{ background: var(--bleu); color: #fff; }}
  .empty {{ background: #fff; border-radius: 10px; padding: 18px; text-align: center; color: var(--gris); }}
  .cta {{ margin-top: 10px; background: var(--bleu); color: #fff; border-radius: 10px; padding: 18px; text-align: center; }}
  .cta-sub {{ font-size: 14px; opacity: .92; margin-top: 6px; }}
  .cta a {{ display: inline-block; margin-top: 10px; background: var(--mag); color: #fff; text-decoration: none; padding: 10px 16px; border-radius: 8px; font-weight: 700; }}
  footer {{ padding: 20px 0 34px; font-size: 12.5px; color: var(--gris); text-align: center; }}
  footer a {{ color: var(--bleu); }}
  @media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ animation: none !important; transition: none !important; }} }}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="top">
      <a class="back" href="index.html">← Accueil</a>
      <img class="logo" src="data:image/png;base64,{logo_b64}" alt="Raphaël Glucksmann 2027">
    </div>
    <h1 class="cond"><span class="box w">Carnet</span> <span class="box m">de campagne</span></h1>
    <p class="intro">Meetings, tractages, réunions : la campagne racontée par celles et ceux qui la font, partout dans l’Ain.</p>
  </div>
</header>

<main class="wrap">
{articles}
  <div class="cta">
    <p class="cond">Tu veux écrire le prochain billet ?</p>
    <p class="cta-sub">Raconte un tractage, une réunion, une rencontre. Ton billet est publié après relecture par Martin ou Aurélien : il n’apparaît pas tout de suite.</p>
    <a href="{html.escape(PROPOSER_BILLET)}" target="_blank" rel="noopener">Proposer un billet</a>
  </div>
</main>

<footer class="wrap">
  <p>Page des comités de soutien locaux à Raphaël Glucksmann dans l’Ain. Site officiel de la campagne : <a href="https://glucks2027.fr">glucks2027.fr</a>. Hébergement : GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis).</p>
</footer>
{script}
</body>
</html>
"""
    out = ROOT / "carnet.html"
    out.write_text(bouton_accueil(page), encoding="utf-8")
    print(out, len(bs), "billet(s)")


if __name__ == "__main__":
    construire("--brouillons" in sys.argv)
