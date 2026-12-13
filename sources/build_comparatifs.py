"""Build comparatifs.html : les programmes comparés, thème par thème (données : comparatifs.py).
Usage : python3 build_comparatifs.py [chemin de sortie]  (par défaut ../comparatifs.html)"""
import base64, html, importlib.util, re, sys
from pathlib import Path
import sys as _sys; from pathlib import Path as _P; _sys.path.insert(0, str(_P(__file__).resolve().parent)); from accueil import bouton_accueil

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("comparatifs", HERE / "comparatifs.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

NB = " "
def fr(s: str) -> str:
    s = html.escape(s, quote=False)
    s = s.replace("« ", "«" + NB).replace(" »", NB + "»")
    s = re.sub(r" ([;:!?»%€])", NB + r"\1", s)
    s = re.sub(r"(\d) (\d{3})", r"\1" + NB + r"\2", s)
    s = re.sub(r"(\d) (Md€|€|%)", r"\1" + NB + r"\2", s)
    return s

def slug(s):
    s = s.lower()
    for a, b in (("éèêë", "e"), ("àâ", "a"), ("îï", "i"), ("ôö", "o"), ("ûüù", "u"), ("ç", "c")):
        for ch in a:
            s = s.replace(ch, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

NOMS = {k: (nom, parti) for k, nom, parti in C.CANDIDATS}
ORDRE = [k for k, _, _ in C.CANDIDATS]
COURT = {"rg": "Glucks&shy;mann", "mlp": "Le&nbsp;Pen", "dl": "Lisnard", "jlm": "Mélen&shy;chon"}


def section(theme, d):
    out = [f'<section class="theme" id="{slug(theme)}">',
           f'<h2 class="cond">{fr(theme)}</h2>',
           f'<p class="q">{fr(d["question"])}</p>']

    # 1. Chez nous
    out.append('<div class="bloc"><h3><span class="n">1</span>Pourquoi c’est important chez nous</h3><div class="chiffres">')
    for chiffre, texte, src, url in d["chez_nous"]:
        out.append(f'<div class="chiffre"><b>{fr(chiffre)}</b><span>{fr(texte)}</span>'
                   f'<a href="{url}" target="_blank" rel="noopener">{fr(src)}</a></div>')
    out.append('</div></div>')

    # 2. En un coup d'œil
    out.append('<div class="bloc"><h3><span class="n">2</span>En un coup d’œil : qui propose quoi ?</h3>')
    out.append('<table class="vue"><thead><tr><th></th>')
    for k in ORDRE:
        out.append(f'<th scope="col" class="{k}">{COURT[k]}</th>')
    out.append('</tr></thead><tbody>')
    for question, qui in d["coup_d_oeil"]:
        out.append(f'<tr><th scope="row">{fr(question)}</th>')
        for k in ORDRE:
            if k in qui:
                out.append(f'<td><span class="oui {k}" aria-label="proposé">✓</span></td>')
            else:
                out.append('<td><span class="non" aria-label="pas de mesure repérée">–</span></td>')
        out.append('</tr>')
    out.append('</tbody></table>')
    out.append('<p class="legende"><span class="oui rg">✓</span> le candidat le propose <span class="non">–</span> pas dans ses propositions repérées</p></div>')

    # 3. Le détail
    out.append('<div class="bloc"><h3><span class="n">3</span>Le détail, candidat par candidat</h3>')
    out.append('<p class="note">Les propositions sont reprises au plus près de leurs mots, sans commentaire. Raphaël Glucksmann d’abord, puis les autres candidats par ordre alphabétique.</p>')
    for k in ORDRE:
        nom, parti = NOMS[k]
        det = d["detail"][k]
        out.append(f'<article class="cand {k}"><header><h4>{fr(nom)}</h4><span>{fr(parti)}</span></header>')
        if det["mesures"]:
            out.append('<ul>')
            for titre, suite in det["mesures"]:
                out.append(f'<li><strong>{fr(titre)}</strong> {fr(suite)}</li>')
            out.append('</ul>')
        else:
            out.append('<p class="rien">Pas de mesure repérée sur ce thème dans les documents consultés.</p>')
        liens = " · ".join(f'<a href="{url}" target="_blank" rel="noopener">{fr(lab)}</a>' for lab, url in det["sources"])
        out.append(f'<p class="src">{"Sources" if len(det["sources"]) > 1 else "Source"} : {liens}</p></article>')
    out.append('</div>')

    # 4. Les mots
    out.append('<div class="bloc"><h3><span class="n">4</span>Les mots à connaître</h3><dl class="mots">')
    for mot, defi in d["mots"]:
        out.append(f'<div><dt>{fr(mot)}</dt><dd>{fr(defi)}</dd></div>')
    out.append('</dl></div>')

    out.append('</section>')
    return "\n".join(out)


def build(sortie: Path):
    logo_b64 = base64.b64encode((HERE / "logo.png").read_bytes()).decode()
    themes = list(C.COMPARATIFS)
    puces = "".join(f'<a class="chip" href="#{slug(t)}">{fr(t)}</a>' for t in themes)
    methode = "".join(f"<li>{fr(x)}</li>" for x in C.METHODE)
    corps = "\n".join(section(t, d) for t, d in C.COMPARATIFS.items())

    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Comparer les programmes · Glucksmann 2027 · 3e circonscription de l’Ain</title>
<meta name="claude:search" content="Comparatif des programmes de la présidentielle 2027, thème par thème : chiffres locaux, tableau de qui propose quoi, détail sourcé par candidat et lexique. Page bleu nuit et magenta du comité de soutien, façon fiche pédagogique.">
<meta name="description" content="Les propositions des candidats à la présidentielle 2027, thème par thème, expliquées simplement et sourcées.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/anton@5/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/700.css">
<style>
  :root {{ color-scheme: light; --bleu: #283583; --mag: #E6007E; --fond: #eef0f8; --texte: #1c2040; --gris: #4d5278; --ligne: #d9dcec; --autre: #5b6386; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Open Sans', system-ui, sans-serif; background: var(--fond); color: var(--texte); line-height: 1.45; }}
  .cond {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; text-transform: uppercase; font-weight: 400; letter-spacing: .3px; }}
  .wrap {{ max-width: 760px; margin: 0 auto; padding: 0 18px; }}
  header.top {{ background: var(--bleu); color: #fff; padding: 18px 0 24px; }}
  header.top .bar {{ display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .back {{ color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; opacity: .9; }}
  .logo {{ width: 104px; height: auto; display: block; }}
  h1 {{ font-size: clamp(34px, 8.5vw, 52px); line-height: 1.0; margin-top: 14px; }}
  h1 .pk {{ color: var(--mag); }}
  .intro {{ margin-top: 12px; font-size: 14.5px; opacity: .95; max-width: 620px; }}
  .chips {{ display: flex; gap: 8px; overflow-x: auto; padding: 12px 0 10px; }}
  @media (min-width: 700px) {{ .chips {{ flex-wrap: wrap; overflow: visible; }} }}
  .chip {{ flex: 0 0 auto; font-size: 13.5px; font-weight: 600; padding: 7px 12px; border-radius: 999px; white-space: nowrap; text-decoration: none; }}
  .chip {{ background: #fff; color: var(--bleu); border: 1.5px solid var(--bleu); }}
  .chip[aria-current="true"] {{ background: var(--bleu); color: #fff; }}
  nav.themes {{ position: sticky; top: 0; z-index: 5; background: var(--fond); border-bottom: 1px solid var(--ligne); }}
  .rien {{ font-size: 14px; color: var(--gris); font-style: italic; }}
  .methode {{ background: #fff; border-radius: 10px; padding: 16px; margin-top: 18px; box-shadow: 0 1px 2px rgba(20,25,70,.12); }}
  .methode h2 {{ font-size: 16.5px; color: var(--bleu); margin-bottom: 8px; }}
  .methode ul {{ padding-left: 18px; display: grid; gap: 6px; font-size: 14px; }}
  .theme {{ padding: 8px 0 10px; }}
  .theme h2 {{ font-size: 30px; color: var(--bleu); margin-top: 14px; }}
  .q {{ font-size: 17px; font-weight: 600; margin-top: 2px; }}
  .bloc {{ background: #fff; border-radius: 10px; padding: 16px; margin-top: 14px; box-shadow: 0 1px 2px rgba(20,25,70,.12); }}
  .bloc h3 {{ display: flex; align-items: center; gap: 10px; font-size: 16.5px; color: var(--bleu); margin-bottom: 12px; }}
  .bloc h3 .n {{ flex: 0 0 28px; height: 28px; border-radius: 50%; background: var(--mag); color: #fff; display: grid; place-items: center; font-size: 14px; }}
  .chiffres {{ display: grid; gap: 10px; }}
  @media (min-width: 620px) {{ .chiffres {{ grid-template-columns: repeat(3, 1fr); }} }}
  .chiffre {{ background: var(--fond); border-radius: 8px; padding: 12px; display: flex; flex-direction: column; gap: 4px; }}
  .chiffre b {{ font-family: 'Anton', 'Arial Narrow', Impact, sans-serif; font-weight: 400; font-size: 28px; color: var(--mag); line-height: 1.05; }}
  .chiffre span {{ font-size: 14.5px; }}
  .chiffre a {{ font-size: 12px; color: var(--gris); }}
  table.vue {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
  .vue thead th {{ font-size: 12px; font-weight: 700; color: var(--autre); padding: 0 2px 8px; text-align: center; vertical-align: bottom; width: 16%; hyphens: manual; }}
  .vue thead th.rg {{ color: var(--mag); }}
  .vue tbody th {{ text-align: left; font-weight: 600; padding: 9px 6px 9px 0; }}
  .vue tbody tr {{ border-top: 1px solid var(--ligne); }}
  .vue td {{ text-align: center; padding: 6px 0; }}
  .vue td:nth-child(2), .vue thead th:nth-child(2) {{ background: #fdf0f7; }}
  .oui, .non {{ display: inline-grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; font-weight: 700; font-size: 14px; }}
  .oui {{ background: var(--autre); color: #fff; }}
  .oui.rg {{ background: var(--mag); }}
  .non {{ color: #a3a8c3; }}
  .legende {{ font-size: 12.5px; color: var(--gris); margin-top: 10px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
  .legende .oui, .legende .non {{ width: 20px; height: 20px; font-size: 11px; }}
  .note {{ font-size: 13.5px; color: var(--gris); margin-bottom: 12px; }}
  .cand {{ border: 1px solid var(--ligne); border-left: 6px solid var(--autre); border-radius: 8px; padding: 12px 14px; margin-top: 10px; }}
  .cand.rg {{ border-left-color: var(--mag); background: #fffafd; }}
  .cand header {{ display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px; margin-bottom: 8px; }}
  .cand h4 {{ font-size: 16px; color: var(--bleu); }}
  .cand header span {{ font-size: 12.5px; color: var(--gris); }}
  .cand ul {{ list-style: none; display: grid; gap: 7px; }}
  .cand li {{ font-size: 14.5px; padding-left: 16px; position: relative; }}
  .cand li::before {{ content: ""; position: absolute; left: 2px; top: .6em; width: 6px; height: 6px; border-radius: 50%; background: var(--autre); }}
  .cand.rg li::before {{ background: var(--mag); }}
  .src {{ font-size: 12px; color: var(--gris); margin-top: 10px; }}
  .src a {{ color: var(--bleu); }}
  dl.mots {{ display: grid; gap: 10px; }}
  dl.mots dt {{ font-weight: 700; color: var(--bleu); font-size: 14.5px; }}
  dl.mots dd {{ font-size: 14px; }}
  .cta {{ margin-top: 22px; background: var(--bleu); color: #fff; border-radius: 10px; padding: 18px; text-align: center; }}
  .cta a {{ display: inline-block; margin-top: 10px; background: var(--mag); color: #fff; text-decoration: none; padding: 10px 16px; border-radius: 8px; font-weight: 600; }}
  footer {{ padding: 20px 0 34px; font-size: 12.5px; color: var(--gris); text-align: center; }}
  footer a {{ color: var(--bleu); }}
</style>
</head>
<body>
<header class="top"><div class="wrap">
  <div class="bar"><a class="back" href="index.html">← Accueil</a><img class="logo" src="data:image/png;base64,{logo_b64}" alt="Glucksmann 2027"></div>
  <h1 class="cond">Comparer les <span class="pk">programmes</span></h1>
  <p class="intro">Ce que proposent les principaux candidats à la présidentielle 2027, thème par thème : les chiffres de chez nous, un tableau pour voir qui propose quoi, le détail sourcé et les mots expliqués. Choisissez un thème. Mis à jour le {fr(C.MAJ)}.</p>
</div></header>
<nav class="themes" id="themes" aria-label="Thèmes"><div class="wrap"><div class="chips">{puces}</div></div></nav>
<div class="wrap">
  <main>
{corps}
    <section class="methode"><h2>Comment ce comparatif est fait</h2><ul>{methode}</ul></section>
    <div class="cta">Une erreur, une proposition oubliée ? Dites-le-nous, nous corrigeons.<br><a href="tel:+33652615746">Appeler le 06 52 61 57 46</a></div>
  </main>
  <footer>Comité de soutien à Raphaël Glucksmann, 3e circonscription de l’Ain · <a href="programme.html">Le programme complet</a></footer>
</div>
<script>
{{
  const ts = [...document.querySelectorAll('.theme')];
  const cs = [...document.querySelectorAll('.chip')];
  const show = () => {{
    let id = location.hash.slice(1);
    if (!ts.some(t => t.id === id)) id = ts[0].id;
    ts.forEach(t => {{ t.hidden = t.id !== id; }});
    cs.forEach(c => c.setAttribute('aria-current', c.getAttribute('href') === '#' + id ? 'true' : 'false'));
    const on = cs.find(c => c.getAttribute('aria-current') === 'true');
    if (on) on.scrollIntoView({{ block: 'nearest', inline: 'center' }});
  }};
  addEventListener('hashchange', () => {{ show(); document.getElementById('themes').scrollIntoView(); }});
  show();
}}
</script>
</body>
</html>
"""
    sortie.write_text(bouton_accueil(page), encoding="utf-8")
    return sortie


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "comparatifs.html"
    print(build(out))
