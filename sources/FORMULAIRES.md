# Formulaires du site : champs validés

Chaque formulaire est validé champ par champ par Aurélien avant d'être créé. Ils sont créés dans son Google Drive
(dossier « Site L'Ain avec Glucksmann », partagé avec Martin, dans « Terrain »), sans connexion Google exigée des répondants. Les classeurs de réponses ont une colonne
« Statut » ajoutée à la main : seules les lignes au statut « publié » apparaissent sur le site, après validation
par Aurélien ou Martin.

## « Proposer une action » (champs validés le 15 décembre 2026, créé le 15 décembre)

Formulaire : https://docs.google.com/forms/d/1oP2MO73iiMoEo7QPGotNCvVv08pz5RnETeMLa2yEWEU/edit
Classeur : https://docs.google.com/spreadsheets/d/17DhjPGE8m0Mf0YBYWQvwML7DMWPUbJrIZdWDDPCuqe0/edit

Texte d'introduction : « Propose une action près de chez toi. Elle apparaîtra sur le site après validation par
Martin ou Aurélien, en général dans les jours qui suivent : elle ne s'affiche pas immédiatement. »
Message de confirmation : « Merci ! Ta proposition est bien arrivée. Martin ou Aurélien la relisent avant de la
publier sur le site : elle n'apparaîtra pas tout de suite. »

1. Type d'action : tractage, porte-à-porte, réunion publique, « Au coin du feu », autre
2. Titre court
3. Date
4. Heure de début
5. Heure de fin
6. Commune
7. Lieu précis (consigne : jamais d'adresse personnelle, écrire « adresse sur demande »)
8. Circonscription : 1re, 2e, 3e, 4e, 5e, je ne sais pas
9. Description (facultatif)
10. Prénom (affiché sur le site)
11. Nom (non publié)
12. Téléphone (non publié, pour recontacter la personne)
13. Consentement sur l'usage des données

Les intitulés doivent commencer comme les colonnes lues par `build_agenda.py` et `agenda.js`
(type, titre, date, heure de début, heure de fin, commune, lieu, circonscription, description, prénom).
Après création : mettre le lien dans `PROPOSER`, créer l'onglet « Publié » (lignes au statut « publié », sans nom
ni téléphone), le publier sur le web en CSV et mettre ce lien dans `PROPOSITIONS_CSV`.

## « Proposer un billet pour le carnet de campagne » (champs à valider)
(champs validés le 15 décembre 2026, créé le 15 décembre)

Formulaire : https://docs.google.com/forms/d/1_hryXGsC8z-D2uaCElVMnVB67Y9saIUwUAsGdISCxMU/edit
Classeur : https://docs.google.com/spreadsheets/d/1itzfflChPdLmlbZOcIbqWXS8Ah9buh8yU5vKD4HP7ak/edit

Même texte d'introduction et même message de confirmation que pour les actions (relecture par Martin ou Aurélien,
pas d'affichage immédiat). Les billets au statut « publié » s'affichent sur la page du carnet ; les photos sont
récupérées par WhatsApp et ajoutées ensuite par Aurélien ou Martin (avec leur Claude).

1. Titre du billet
2. Ton récit, en quelques paragraphes (consigne : propos positif, jamais construit contre un autre responsable politique)
3. Date de l'événement raconté (facultatif)
4. Commune (facultatif)
5. Circonscription : 1re, 2e, 3e, 4e, 5e, je ne sais pas
6. Signature affichée sous le titre (ex. : « Marie D., militante à Gex »)
7. Nom complet (non publié)
8. Téléphone (non publié)
9. As-tu des photos ? Oui / non (pas de dépôt de fichier : il exigerait un compte Google)
10. « Les personnes reconnaissables sur mes photos sont d'accord pour être publiées »
11. « J'accepte que mon billet soit publié sous ma signature, après une relecture qui peut l'ajuster légèrement ;
    toute modification importante me sera soumise »
12. Consentement sur l'usage des données

## Comment ils ont été créés

Par un script Apps Script du compte d'Aurélien, « Formulaires du site L'Ain avec Glucksmann ». Dans chaque
classeur : colonne « Statut » (à relire / publié / refusé) et onglet « Publié » = formule FILTER des colonnes publiques
sur Statut = « publié », en colonnes entières (`'Réponses au formulaire 1'!B:K`, pas `B2:K` : Google Forms insère
chaque réponse comme une ligne et décalerait la plage), séparateurs « ; » (classeurs en paramètres régionaux français).
Seul l'onglet « Publié » est publié sur le web en CSV ; les onglets de réponses (noms, téléphones) restent privés.

Liens CSV publiés : actions `PROPOSITIONS_CSV` (`build_agenda.py`), billets `BILLETS_CSV` (`build_carnet.py`).
