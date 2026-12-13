"""Bouton « Accueil » toujours visible (en bas à gauche) sur toutes les pages du site sauf l'accueil."""

MAISON = ('<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18">'
          '<path d="M3 11.2 12 4l9 7.2" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
          '<path d="M6 10v9.5h4.2V14h3.6v5.5H18V10" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/></svg>')

STYLES = {
    # pages du site (bleu du comité)
    "site": ("#283583", "#fff", "1px solid rgba(255,255,255,.35)", "0 2px 8px rgba(20,25,70,.35)", "999px",
             "600 15px/1 system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"),
    # quiz (affiche ancienne)
    "quiz": ("#1f3a6b", "#f7f3e8", "3px solid #1e1b18", "3px 3px 0 #1e1b18", "0",
             "400 15px/1 'Alfa Slab One', Georgia, serif"),
}


def bouton_accueil(page, style="site"):
    fond, texte, bord, ombre, rayon, police = STYLES[style]
    bloc = f"""<style>
.vers-accueil {{ position: fixed; left: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 60;
  display: inline-flex; align-items: center; gap: 7px; padding: 10px 14px; border-radius: {rayon};
  background: {fond}; color: {texte}; border: {bord}; box-shadow: {ombre}; font: {police}; letter-spacing: .02em;
  text-decoration: none; }}
.vers-accueil:hover, .vers-accueil:focus-visible {{ filter: brightness(1.15); }}
body {{ padding-bottom: 64px; }}
@media print {{ .vers-accueil {{ display: none; }} }}
</style>
<a class="vers-accueil" href="index.html" aria-label="Revenir à l'accueil du site">{MAISON}<span>Accueil</span></a>
"""
    assert page.count("</body>") == 1
    return page.replace("</body>", bloc + "</body>")
