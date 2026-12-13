# Glucksmann 2027 · Comité de soutien de la 3e circonscription de l'Ain

Site du comité de soutien (Pays de Gex et Pays bellegardien).

- `index.html` : page d'accueil (groupe WhatsApp, inscription, agenda, liens pour voter, contact).
- `programme.html` : les propositions du programme par thème, avec un « Décryptage local » par thème.

Les deux pages sont générées par les scripts du dossier `sources/` :

- `data.py` : les propositions du programme et leurs sources ;
- `dossiers.py` : les décryptages locaux (contexte national, contexte local, proposition, impact chez nous) ;
- `build_programme.py` puis `build_site.py` : reconstruisent `programme.html` et `index.html`.

```
cd sources
python3 build_programme.py
python3 build_site.py
```
