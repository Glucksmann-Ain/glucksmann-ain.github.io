# Consignes pour mettre à jour ce site

Site statique du comité de soutien à Raphaël Glucksmann (3e circonscription de l'Ain), publié par GitHub Pages à l'adresse https://glucksmann-ain.github.io depuis la branche `main`.

- Ne pas modifier `index.html` ni `programme.html` à la main : ils sont générés.
- Carnet de campagne : `sources/carnet.py`, page générée par `build_carnet.py`. Chaque billet cite toujours son auteur (champ `auteur`, affiché sous le titre). Un billet n'est publié qu'après validation de son auteur ; les photos vont dans `carnet/`, avec l'accord des personnes reconnaissables.
- Agenda : `sources/agenda.py` (rendez-vous avec heures de Paris). `build_agenda.py` génère un fichier `agenda/<id>.ics` par rendez-vous et `agenda.ics` (abonnement) ; il est appelé par `build_site.py`. Les rendez-vous passés se masquent tout seuls sur l'accueil. `INSCRIPTION` dans `build_agenda.py` = lien du formulaire d'inscription (bouton « Je m'inscris »).
- Boîte à outils : `sources/outils.py` (documents et visuels, fichiers et aperçus dans `outils/`), page générée par `build_outils.py`. Un visuel lié à une date (`jusqu_au`) disparaît tout seul après cette date. Ne publier que des documents destinés au public : les fiches pour tracter sont des documents internes, envoyés par Aurélien aux seuls volontaires, jamais sur le site.
- Comparatifs des programmes : `sources/comparatifs.py` (un bloc par thème : chiffres de chez nous, tableau « qui propose quoi », détail par candidat avec sources, lexique), page générée par `build_comparatifs.py`. Propositions reprises au plus près des mots des candidats, sans commentaire ; Glucksmann d'abord, puis les autres par ordre alphabétique ; une coche seulement si le candidat propose la mesure. Ne pas citer La Boîte à Argus (réservée aux adhérents).
- Modifier les sources dans `sources/` : `data.py` (propositions), `dossiers.py` (décryptages locaux), `build_site.py` (accueil : agenda, liens, contact), `build_programme.py` (mise en page du programme).
- Reconstruire : `cd sources && python3 build_programme.py && python3 build_carnet.py && python3 build_outils.py && python3 build_comparatifs.py && python3 build_site.py`.
- Vérifier les pages (aucune erreur JavaScript, recherche et filtres du programme), puis committer et pousser sur `main`. La mise en ligne suit en une à deux minutes.
- Tout texte en français, chiffres sourcés et datés avec un lien, propos positif (pas de texte construit contre d'autres responsables politiques). Jamais l'adresse personnelle d'Aurélien.
