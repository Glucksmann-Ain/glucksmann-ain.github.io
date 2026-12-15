"""Comparatifs des programmes, thème par thème (page comparatifs.html).
Règles : propositions des candidats au plus près de leur formulation, sans commentaire,
sources pour chaque candidat, mesures = [] quand rien n'a été repéré.
Ordre : Raphaël Glucksmann, puis les autres candidats par ordre alphabétique.
Dans « coup_d_oeil », un candidat n'est coché que s'il propose la mesure."""

MAJ = "13 décembre 2026"

CANDIDATS = [
    ("rg", "Raphaël Glucksmann", "Place Publique"),
    ("mlp", "Marine Le Pen", "Rassemblement national"),
    ("dl", "David Lisnard", "Nouvelle Énergie"),
    ("jlm", "Jean-Luc Mélenchon", "La France insoumise"),
]

# Sources communes
RG_TRACT = ("Tract « France Libre »", "outils/tract-france-libre.pdf")
RG_LIVRET = ("Livret « Révolution écologique »", "outils/livret-revolution-ecologique.pdf")
RG_DISCOURS = ("Discours du 6 décembre 2026", "outils/discours-6-decembre-2026.pdf")
MLP = ("Programme de Marine Le Pen recensé par Votons 2027 (liste « 22 mesures » du RN)", "https://votons-2027.fr/candidats/le-pen/programme")
MLP_BUDGET = ("Public Sénat : le contre-budget du RN, 6 octobre 2026", "https://www.publicsenat.fr/actualites/politique/140-milliards-deuros-deconomies-dici-2032-leffort-radical-propose-par-marine-le-pen-pour-redresser-les-f")
DL = ("Programme de Nouvelle Énergie recensé par Votons 2027", "https://votons-2027.fr/candidats/lisnard/programme")
JLM_CH3 = ("L'Avenir en commun 2027, chapitre 3", "https://melenchon2027.fr/?p=26640")
JLM_NUM = ("L'Avenir en commun 2027, « Démocratiser la révolution numérique »", "https://melenchon2027.fr/?p=26657")
JLM_VOTONS = ("Programme de Jean-Luc Mélenchon recensé par Votons 2027", "https://votons-2027.fr/candidats/melenchon/programme")
JLM_LCP = ("LCP, 6 novembre 2026", "https://lcp.fr/actualites/presidentielle-2027-ce-qui-change-dans-le-nouveau-programme-de-jean-luc-melenchon-444841")

COMPARATIFS = {
    "Transports": {
        "question": "Comment se déplacer moins cher et plus facilement ?",
        "chez_nous": [
            ("62 %", "des actifs du Pays de Gex travaillent en Suisse.", "Insee, 2022", "https://www.insee.fr/fr/statistiques/6444379"),
            ("82 %", "des frontaliers vont travailler en voiture.", "Insee, 2024", "https://www.insee.fr/fr/statistiques/8292201"),
            ("moins de 5 %", "des trajets domicile-travail se font en transports en commun dans l'Ain.", "Préfecture de l'Ain, 2021",
             "https://www.ain.gouv.fr/contenu/telechargement/17425/122531/file/2021fichedepartementalemobilite.pdf"),
        ],
        "coup_d_oeil": [
            ("Rendre le train moins cher", {"rg", "jlm"}),
            ("Développer le rail", {"rg", "dl", "jlm"}),
            ("Aider à passer à la voiture électrique", {"rg", "jlm"}),
            ("Développer le covoiturage", {"rg"}),
            ("Baisser le prix de l'essence", {"mlp"}),
            ("Baisser les péages", {"mlp"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("Le train à 1 € par jour", "pour les moins de 25 ans, dans les trains et les transports urbains."),
                ("Une voiture électrique à 100 € par mois", "sans apport, grâce au leasing social : 1 million de voitures sur cinq ans, dont 100 000 tout de suite pour les soignants et les auxiliaires de vie en zone rurale."),
                ("5 000 lignes de covoiturage", "d'ici 2035."),
                ("Investir massivement dans le rail", "pour les voyageurs et pour les marchandises."),
            ], "sources": [RG_LIVRET, RG_TRACT]},
            "mlp": {"mesures": [
                ("TVA à 5,5 % au lieu de 20 % sur les carburants", "(ainsi que sur le fioul, le gaz et l'électricité)."),
                ("Renationaliser les autoroutes", "pour baisser les péages de 15 %."),
            ], "sources": [MLP]},
            "dl": {"mesures": [
                ("Investir dans les routes et le rail", "(mesure sans montant précisé)."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Réduire le prix des billets de train", "en mettant fin à la gestion algorithmique des prix."),
                ("Renationaliser la SNCF", "et développer massivement le fret ferroviaire, notamment le wagon isolé."),
                ("Diffuser des voitures électriques légères et à prix modeste", "par la commande publique et le leasing social."),
                ("Limiter la taille et le poids des SUV", "autorisés à la vente."),
                ("Un moratoire sur les zones à faibles émissions (ZFE)", "dans leur conception actuelle."),
            ], "sources": [JLM_CH3]},
        },
        "mots": [
            ("Leasing social", "Une location longue durée de voiture électrique, avec un loyer mensuel réduit grâce à une aide de l'État, pour les ménages modestes."),
            ("Fret ferroviaire", "Le transport de marchandises par le train."),
            ("Wagon isolé", "Un service de fret où une entreprise envoie un ou quelques wagons, regroupés avec ceux d'autres clients, au lieu d'un train entier."),
            ("Gestion algorithmique des prix", "Le prix d'un même billet change selon la date d'achat et le remplissage du train."),
            ("ZFE", "Zone à faibles émissions : une zone où les véhicules les plus polluants, selon leur vignette Crit'Air, sont limités ou interdits."),
            ("Renationaliser", "Remettre une entreprise sous le contrôle direct de l'État."),
            ("TVA", "La taxe comprise dans le prix payé. Sur les carburants, elle est aujourd'hui de 20 %."),
        ],
    },

    "Pouvoir d'achat et énergie": {
        "question": "Comment mieux vivre de son travail et payer moins cher ses courses et ses factures ?",
        "chez_nous": [
            ("41 900 €", "de niveau de vie médian pour les ménages frontaliers du Genevois français en 2018, contre 20 200 € pour ceux qui travaillent en France.", "Insee, 2026", "https://insee.fr/fr/statistiques/8731097?sommaire=8731101"),
            ("+15,1 %", "pour les prix de l'alimentation entre janvier 2021 et janvier 2023, contre +9,6 % pour l'ensemble des prix.", "Insee", "https://www.insee.fr/fr/statistiques/9027653"),
            ("420 MW", "de puissance pour le barrage de Génissiat, sur le Rhône, à quelques kilomètres de Valserhône.", "OpenInfraMap", "https://openinframap.org/stats/area/France/plants/80667335"),
        ],
        "coup_d_oeil": [
            ("Augmenter les salaires", {"rg", "mlp", "jlm"}),
            ("Faire baisser le prix des courses", {"rg", "mlp", "jlm"}),
            ("Contenir le prix de l'électricité", {"rg", "mlp", "jlm"}),
            ("Remplacer les chauffages au fioul et au gaz", {"rg", "jlm"}),
            ("Prolonger ou relancer le nucléaire", {"rg", "mlp", "dl"}),
            ("Sortir progressivement du nucléaire", {"jlm"}),
            ("Développer les énergies renouvelables", {"rg", "jlm"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("+85 à 150 € net par mois", "pour les salariés qui gagnent moins de 4 000 € net, grâce à une baisse progressive de la CSG financée par une contribution sur les méga-héritages."),
                ("Un chèque énergie rehaussé et élargi :", "500 € pour 6 millions de familles, 200 € pour 10 millions de familles des classes moyennes."),
                ("100 produits du quotidien à prix coûtant", "et la transparence totale sur les marges de l'agroalimentaire."),
                ("Un prix de l'électricité qui n'augmente pas plus vite que l'inflation,", "et davantage d'heures creuses en journée."),
                ("1 million de pompes à chaleur à 1 € par jour,", "en priorité pour les logements chauffés au fioul ou au gaz."),
                ("Au moins doubler les énergies renouvelables d'ici 2035,", "et prolonger et sécuriser les réacteurs nucléaires existants."),
            ], "sources": [RG_TRACT, RG_LIVRET, RG_DISCOURS]},
            "mlp": {"mesures": [
                ("TVA à 5,5 % au lieu de 20 %", "sur les carburants, le fioul, le gaz et l'électricité."),
                ("Supprimer la TVA sur 100 produits de première nécessité.", ""),
                ("Exonérer de cotisations patronales une hausse de salaire de 10 %", "jusqu'à 3 SMIC."),
                ("Pas d'impôt sur le revenu jusqu'à 30 ans", "pour les jeunes actifs."),
                ("Limiter les marges de la grande distribution", "et garantir aux agriculteurs des prix rémunérateurs."),
                ("Sortir du marché européen de l'électricité.", ""),
                ("Relancer le nucléaire et l'hydroélectricité,", "arrêter les projets éoliens et démanteler progressivement les parcs existants."),
            ], "sources": [MLP, MLP_BUDGET]},
            "dl": {"mesures": [
                ("Majorer les heures supplémentaires de 10 %", "sans surcoût de charges patronales, avec une durée du travail fixée par accord d'entreprise."),
                ("Faire du nucléaire le fondement de la politique énergétique :", "réacteurs prolongés, EPR de nouvelle génération et petits réacteurs modulaires."),
                ("Mettre fin aux subventions aux renouvelables hors marché", "et les faire entrer dans le droit commun."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Le SMIC à 1 700 € net", "et une « garantie d'autonomie » au niveau du seuil de pauvreté (1 337 €)."),
                ("Plafonner le prix des produits alimentaires", "en fixant des coefficients multiplicateurs."),
                ("Des tarifs réglementés de l'énergie calculés à partir des coûts de production,", "et annuler la libéralisation du marché de l'électricité et du gaz."),
                ("Isoler au moins 700 000 logements par an", "et remplacer progressivement les chauffages au fioul et au gaz."),
                ("Planifier la fermeture progressive des centrales nucléaires", "et atteindre 100 % d'énergies renouvelables au plus tard en 2060."),
            ], "sources": [JLM_CH3, JLM_LCP]},
        },
        "mots": [
            ("CSG", "La contribution sociale généralisée, prélevée sur les salaires et la plupart des revenus pour financer la Sécurité sociale."),
            ("Chèque énergie", "Une aide de l'État envoyée aux ménages modestes pour payer leurs factures d'énergie."),
            ("Prix coûtant", "Le prix qui couvre seulement ce que le produit a coûté, sans marge."),
            ("Tarifs réglementés", "Des prix de l'électricité ou du gaz fixés par les pouvoirs publics."),
            ("Libéralisation du marché", "L'ouverture de la vente d'électricité et de gaz à des fournisseurs concurrents."),
            ("Pompe à chaleur", "Un chauffage électrique qui puise la chaleur dans l'air, le sol ou l'eau ; réversible, elle peut aussi rafraîchir."),
            ("EPR, petits réacteurs modulaires", "L'EPR est un réacteur nucléaire de grande puissance de nouvelle génération ; les petits réacteurs modulaires (SMR) sont plus petits et fabriqués en série."),
        ],
    },

    "Climat et adaptation": {
        "question": "Comment protéger le climat et se préparer à la chaleur ?",
        "chez_nous": [
            ("+1,97 °C", "dans les Alpes françaises entre 1900 et 2016 : la montagne se réchauffe deux fois plus vite.", "Irstea / INRAE", "https://hal.inrae.fr/hal-02607360/document"),
            ("+1,7 °C", "de réchauffement déjà atteint en France hexagonale.", "Vie publique", "https://www.vie-publique.fr/en-bref/297876-rechauffement-climatique-quelle-france-4-degc-en-2100"),
            ("+4 °C", "d'ici 2100 : c'est le réchauffement auquel la France se prépare officiellement.", "Ministère de la Transition écologique", "https://www.ecologie.gouv.fr/presse/france-adopte-trajectoire-rechauffement-reference-guider-ladaptation-changement-climatique"),
        ],
        "coup_d_oeil": [
            ("Inscrire l'écologie dans la Constitution", {"rg"}),
            ("Un objectif chiffré de baisse des émissions", {"rg", "jlm"}),
            ("Adapter les bâtiments et les équipements à la chaleur", {"rg", "jlm"}),
            ("Des lieux frais et gratuits pendant les canicules", {"rg", "jlm"}),
            ("Autoriser les nouvelles techniques génomiques (NTG)", {"dl"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("L'écologie inscrite dans la Constitution", "et une loi de programmation écologique qui s'impose chaque année au budget."),
                ("200 milliards d'euros d'investissement public sur le quinquennat,", "pour viser la neutralité carbone en 2050."),
                ("Un droit à la fraîcheur :", "ombrage, refuges climatiques, toitures fraîches et piscines gratuites pendant les canicules."),
                ("Rénover 4 000 écoles primaires par an", "et plus de 2 800 collèges et lycées."),
                ("1 milliard d'euros pour la sécurité civile", "face aux canicules et aux incendies."),
                ("Adapter les conditions de travail aux chaleurs extrêmes,", "avec les partenaires sociaux."),
            ], "sources": [RG_LIVRET]},
            "mlp": {"mesures": [], "sources": [MLP]},
            "dl": {"mesures": [
                ("Remplacer dans la Constitution le principe de précaution", "par un principe de responsabilité."),
                ("Une fiscalité environnementale à prélèvements totaux constants,", "avec redistribution."),
                ("Autoriser sans délai les nouvelles techniques génomiques", "et recentrer la politique agricole commune sur la production."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Baisser de 65 % les émissions de gaz à effet de serre", "d'ici 2033."),
                ("Un plan global de rénovation des infrastructures", "pour les adapter au changement climatique."),
                ("Des lieux refuges rafraîchis et gratuits", "en cas d'alerte canicule."),
            ], "sources": [JLM_CH3, JLM_LCP]},
        },
        "mots": [
            ("Neutralité carbone", "Ne pas émettre plus de gaz à effet de serre que ce que les forêts, les sols et les techniques peuvent absorber."),
            ("Adaptation", "Se préparer aux effets du réchauffement déjà en cours : canicules, sécheresses, inondations, incendies."),
            ("Loi de programmation", "Une loi qui fixe des moyens sur plusieurs années, comme la loi de programmation militaire."),
            ("Principe de précaution", "Inscrit dans la Constitution : agir pour éviter un dommage grave à l'environnement, même quand la science n'est pas encore certaine."),
            ("NTG", "Les nouvelles techniques génomiques, qui modifient de façon ciblée le patrimoine génétique des plantes."),
        ],
    },

    "Industrie et commerce": {
        "question": "Comment produire davantage en France et en Europe ?",
        "chez_nous": [
            ("1er", "département français pour la production de produits en plastique et la fabrication de moules : c'est l'Ain.", "CCI de l'Ain", "https://www.ain.cci.fr/sites/g/files/mwbcuj1466/files/2024-02/Chiffres%20cle%CC%81s%202024%20AIN_.pdf"),
            ("11,4 %", "des emplois en France sont dans l'industrie (2024).", "Insee", "https://www.insee.fr/fr/statistiques/fichier/9050707/if_ina_228.pdf"),
        ],
        "coup_d_oeil": [
            ("Protéger contre les importations qui ne respectent pas nos normes", {"rg", "mlp", "dl", "jlm"}),
            ("Réserver une part des achats publics aux productions européennes", {"rg"}),
            ("Donner la priorité aux PME dans les achats publics", {"mlp"}),
            ("Baisser les impôts de production", {"mlp", "dl"}),
            ("Relocaliser la production de médicaments", {"dl", "jlm"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("L'état d'urgence industriel", "pour les filières menacées."),
                ("« Achetez européen » :", "une loi qui réserve une part de la commande publique aux productions européennes."),
                ("Des droits de douane et des mesures miroirs", "contre les produits qui ne respectent pas nos normes."),
                ("Soutenir les filières françaises", "de batteries, de pompes à chaleur et de mobilité électrique."),
                ("Mieux encadrer les data centers", "et récupérer leur chaleur pour les réseaux locaux."),
            ], "sources": [RG_LIVRET, RG_DISCOURS, RG_TRACT]},
            "mlp": {"mesures": [
                ("Le « patriotisme économique »", "pour réindustrialiser."),
                ("Donner la priorité aux PME dans les marchés publics.", ""),
                ("Protéger l'économie de la concurrence déloyale", "et revoir les accords de libre-échange."),
                ("Créer un fonds souverain français", "pour orienter l'épargne vers les secteurs stratégiques."),
                ("Supprimer la CFE et les impôts de production.", ""),
            ], "sources": [MLP]},
            "dl": {"mesures": [
                ("Supprimer la C3S et la CVAE", "pour diviser par deux les impôts de production."),
                ("Supprimer les surtranspositions", "et appliquer des clauses miroirs aux importations."),
                ("Un consortium pharmaceutique européen", "pour mutualiser la demande et relocaliser la production."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Un protectionnisme écologique", "qui tient compte des conditions de production."),
                ("Relocaliser la production de médicaments.", ""),
            ], "sources": [JLM_CH3, JLM_VOTONS]},
        },
        "mots": [
            ("Mesures miroirs", "Imposer aux produits importés les mêmes normes que celles exigées des producteurs européens."),
            ("Dumping", "Vendre à un prix anormalement bas, grâce à des aides publiques ou à des normes plus faibles."),
            ("Commande publique", "Les achats de l'État, des collectivités et des hôpitaux."),
            ("Impôts de production", "Des impôts payés par les entreprises quel que soit leur bénéfice, comme la CVAE, la CFE ou la C3S."),
            ("Surtransposition", "Quand la France ajoute des règles plus strictes que celles qu'exige un texte européen."),
            ("Protectionnisme écologique", "Taxer ou limiter les importations selon la façon dont elles ont été produites."),
        ],
    },

    "Numérique et IA": {
        "question": "Qui décide de nos outils numériques et de l'intelligence artificielle ?",
        "chez_nous": [
            ("1989", "Tim Berners-Lee invente le web au CERN, à côté de chez nous.", "CERN", "https://home.cern/fr/science/computing/birth-web/where-web-was-born/"),
            ("18 %", "des entreprises françaises utilisent l'IA en 2025, contre 20 % dans l'Union européenne.", "Insee", "https://www.insee.fr/fr/statistiques/9025878"),
        ],
        "coup_d_oeil": [
            ("Garantir la souveraineté numérique", {"rg", "jlm"}),
            ("Encadrer les usages de l'IA", {"rg", "jlm"}),
            ("Sanctionner les plateformes qui ne respectent pas nos lois", {"rg"}),
            ("Créer un réseau social européen", {"rg"}),
            ("Couvrir tout le territoire en fibre ou par satellite", {"dl"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("Construire une IA européenne :", "un fonds souverain et des marchés publics réservés aux IA européennes."),
                ("L'IA contre la paperasse :", "des démarches plus simples et 100 000 agents redéployés auprès des usagers."),
                ("Sanctionner puis suspendre les plateformes", "qui laissent faire la désinformation, la haine ou la pédocriminalité."),
                ("La fin de la publicité ciblée", "qui exploite vos données et vos conversations avec l'IA."),
                ("Un réseau social européen", "et une communauté européenne de la tech et de l'IA, sur le modèle de la CECA."),
            ], "sources": [RG_TRACT, RG_DISCOURS]},
            "mlp": {"mesures": [], "sources": [MLP]},
            "dl": {"mesures": [
                ("Couvrir le territoire en fibre et en internet par satellite.", ""),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Garantir la souveraineté numérique de la France", "et lancer un programme d'urgence de cryptographie post-quantique."),
                ("Interdire les IA qui simulent une relation affective.", ""),
                ("Une autorité nationale d'autorisation", "pour les IA à haut risque."),
            ], "sources": [JLM_NUM, JLM_LCP]},
        },
        "mots": [
            ("Souveraineté numérique", "Pouvoir maîtriser nos outils et nos données sans dépendre d'entreprises ou d'États étrangers."),
            ("Publicité ciblée", "Une publicité choisie pour chaque personne à partir de ses données personnelles."),
            ("CECA", "La Communauté européenne du charbon et de l'acier, créée en 1951 : la première mise en commun entre pays européens."),
            ("IA à haut risque", "Une IA utilisée dans un domaine sensible, comme l'emploi, le crédit, la santé ou la police."),
            ("Cryptographie post-quantique", "Des méthodes de chiffrement conçues pour résister aux futurs ordinateurs quantiques."),
        ],
    },

    "Qui paie ?": {
        "question": "Qui paie, et comment financer l'action publique ?",
        "chez_nous": [
            ("27 090 €", "de revenu fiscal médian par an à Valserhône (par unité de consommation).", "Banatic / Insee", "https://www.banatic.interieur.gouv.fr/commune/01033-Valserh%C3%B4ne"),
            ("119 %", "du PIB : c'est la dette publique française fin juin 2026, soit 3 595,5 milliards d'euros.", "Insee", "https://www.insee.fr/fr/statistiques/9053525"),
        ],
        "coup_d_oeil": [
            ("Taxer les plus grandes fortunes", {"rg", "mlp", "jlm"}),
            ("Supprimer l'impôt sur la fortune immobilière (IFI)", {"mlp", "dl"}),
            ("Alléger les droits de succession", {"mlp", "dl"}),
            ("Taxer les superprofits ou les superdividendes", {"rg", "mlp"}),
            ("Se fixer un objectif sur la dette", {"rg", "mlp", "dl"}),
            ("Emprunter ensemble au niveau européen", {"rg"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("Une contribution exceptionnelle des patrimoines de plus de 100 millions d'euros,", "prélevée une seule année : 50 milliards d'euros pour la transition."),
                ("Taxer les superprofits pétroliers et gaziers", "au niveau européen."),
                ("Faire contribuer l'aérien et le luxe polluant :", "fin des exonérations sur le kérosène des vols intérieurs, jets privés et yachts ciblés."),
                ("Un Livret de souveraineté écologique et sociale à 2,5 %,", "qui prête aux collectivités à taux bas."),
                ("Un grand emprunt européen pour la transition,", "et une dette stabilisée à l'horizon 2032."),
            ], "sources": [RG_LIVRET, RG_TRACT]},
            "mlp": {"mesures": [
                ("Supprimer l'IFI", "et créer un impôt sur la fortune financière."),
                ("Supprimer les droits de succession directs", "pour les familles modestes et les classes moyennes."),
                ("Taxer les rachats d'actions et les superdividendes.", ""),
                ("140 milliards d'euros d'économies d'ici 2032,", "pour ramener la dette de 121 % du PIB en 2027 à 112 % en 2032."),
            ], "sources": [MLP, MLP_BUDGET]},
            "dl": {"mesures": [
                ("Supprimer l'IFI", "et réformer les droits de succession sur les entreprises."),
                ("Une « règle d'or » budgétaire", "et la baisse de la dette par rapport au PIB."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Rétablir un ISF avec un volet climatique", "et une garantie d'impôt de 2 % sur le patrimoine des centimillionnaires."),
                ("Un impôt sur le revenu à 14 tranches", "et la suppression de la flat tax."),
                ("Une exit tax renforcée", "contre l'évasion fiscale."),
                ("Plafonner l'héritage", "à 12 millions d'euros."),
                ("Permettre à la BCE d'acheter de la dette publique", "sans passer par les banques privées."),
            ], "sources": [JLM_VOTONS, JLM_LCP]},
        },
        "mots": [
            ("IFI", "L'impôt sur la fortune immobilière, qui a remplacé l'ISF en 2018 et ne porte que sur l'immobilier."),
            ("ISF", "L'impôt de solidarité sur la fortune, supprimé en 2018."),
            ("Flat tax", "Un taux unique sur les revenus du capital (dividendes, intérêts), au lieu du barème progressif."),
            ("Exit tax", "Un impôt sur les plus-values dû quand un contribuable quitte la France."),
            ("Règle d'or", "Une règle qui interdit ou limite le déficit du budget."),
            ("BCE", "La Banque centrale européenne, qui gère l'euro."),
            ("Unité de consommation", "Une façon de comparer les revenus de ménages de tailles différentes."),
        ],
    },

    "Europe, sécurité et institutions": {
        "question": "Quelle Europe, quelle défense et quelle démocratie ?",
        "chez_nous": [
            ("116 200", "frontaliers travaillent à Genève, dont 19 % vivent dans l'Ain : leur droit repose sur la libre circulation.", "OCSTAT, via Econostrum", "https://econostrum.info/suisse/frontaliers-geneve-faible-hausse/"),
            ("65 %", "des électeurs de la 3e circonscription de l’Ain ont voté au second tour des législatives de 2024, contre 67 % en France.", "Datan", "https://datan.fr/deputes/ain-01/depute_olga-givernet"),
            ("23 fois", "le 49.3 a été utilisé entre 2022 et 2023.", "Vie publique", "https://www.vie-publique.fr/fiches/19494-le-recours-larticle-493-de-la-constitution"),
        ],
        "coup_d_oeil": [
            ("Changer les traités européens", {"dl", "jlm"}),
            ("Augmenter le budget de la défense", {"mlp", "dl"}),
            ("Quitter le commandement intégré de l'OTAN", {"jlm"}),
            ("La proportionnelle aux législatives", {"rg", "mlp", "jlm"}),
            ("Le référendum d'initiative citoyenne (RIC)", {"rg", "mlp", "jlm"}),
            ("Supprimer le 49.3", {"rg", "jlm"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("Un pacte européen de souveraineté et de sécurité,", "proposé dès les premiers jours : extension du parapluie nucléaire français et « saut fédéral »."),
                ("Se tenir aux côtés de la résistance ukrainienne,", "sans faiblir."),
                ("La proportionnelle", "avant toute nouvelle élection législative."),
                ("Un Parlement plus fort :", "le Premier ministre investi par l'Assemblée, une censure constructive et la fin du 49.3."),
                ("Généraliser le référendum d'initiative citoyenne.", ""),
            ], "sources": [RG_DISCOURS]},
            "mlp": {"mesures": [
                ("Porter le budget de la défense à 55 milliards d'euros.", ""),
                ("Baisser la contribution de la France au budget de l'Union européenne.", ""),
                ("Le référendum d'initiative citoyenne", "et la proportionnelle."),
            ], "sources": [MLP]},
            "dl": {"mesures": [
                ("Un « traité de démocratisation de l'Europe »", "qui rééquilibre les pouvoirs vers le Conseil européen et le Parlement."),
                ("Un référendum", "en cas de blocage de la souveraineté par des règles supranationales."),
                ("Porter la défense à 3,5 % du PIB", "et refuser la dépendance aux équipements militaires américains."),
                ("Un gouvernement de douze ministres", "et la suppression de la moitié des agences de l'État."),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Ni sortie de l'Union, ni sortie de l'euro,", "mais une modification des traités et du statut de la BCE."),
                ("Quitter immédiatement le commandement intégré de l'OTAN,", "puis l'organisation par étapes."),
                ("En Ukraine, obtenir un cessez-le-feu,", "le retrait des troupes russes et une négociation pour une paix durable."),
                ("Une Constituante pour passer à la 6e République,", "la proportionnelle, le RIC et la fin des « votes forcés » comme le 49.3."),
            ], "sources": [JLM_VOTONS, JLM_LCP]},
        },
        "mots": [
            ("Saut fédéral", "Mettre davantage de décisions en commun au niveau européen."),
            ("Parapluie nucléaire", "La protection qu'apporte la dissuasion nucléaire d'un pays à ses alliés."),
            ("Commandement intégré de l'OTAN", "La structure militaire commune de l'Alliance atlantique, que la France a réintégrée en 2009."),
            ("Proportionnelle", "Un mode de scrutin où chaque parti obtient un nombre de sièges proportionnel à ses voix."),
            ("49.3", "L'article de la Constitution qui permet au gouvernement de faire adopter un texte sans vote, sauf si une motion de censure est votée."),
            ("Censure constructive", "Pour renverser le gouvernement, les députés doivent s'entendre sur un remplaçant."),
            ("RIC", "Un référendum déclenché par une pétition de citoyens."),
            ("Constituante", "Une assemblée élue pour écrire une nouvelle Constitution."),
        ],
    },

    "Territoires, travail et solidarités": {
        "question": "Quels moyens pour nos communes, et quelle protection au travail et pour les familles ?",
        "chez_nous": [
            ("98,4 M€", "versés par Genève à l'Ain en 2025 (compensation financière), dont 32,1 M€ pour des projets du Pays de Gex et du Pays bellegardien.", "État de Genève", "https://www.ge.ch/document/43703/telecharger"),
            ("8 sur 10", "des familles monoparentales d'Auvergne-Rhône-Alpes ont une femme à leur tête.", "Insee, 2025", "https://www.insee.fr/fr/statistiques/fichier/8659054/ar_inf_164.pdf"),
            ("764", "salariés sont morts dans un accident du travail en France en 2024.", "Vie publique", "https://www.vie-publique.fr/en-bref/301137-accidents-du-travail-mortels-764-deces-en-2024"),
        ],
        "coup_d_oeil": [
            ("Des budgets stables pour les communes, sur plusieurs années", {"rg"}),
            ("Donner plus de pouvoirs aux collectivités", {"rg", "dl"}),
            ("Abaisser l'âge de départ à la retraite", {"mlp", "jlm"}),
            ("Un minimum vieillesse à 1 000 € par mois", {"mlp", "dl"}),
            ("Mieux soutenir les familles monoparentales", {"rg", "mlp", "jlm"}),
            ("Une loi sur la dignité au travail", {"rg"}),
        ],
        "detail": {
            "rg": {"mesures": [
                ("Une loi pluriannuelle des finances locales", "dès l'élection, pour que les collectivités ne subissent plus les à-coups des budgets."),
                ("Décentraliser et simplifier :", "le maire ne sera plus l'obligé du préfet."),
                ("Une loi intégrale sur la dignité des travailleurs,", "écrite avec les partenaires sociaux."),
                ("Un statut pour les mamans solo,", "pour qu'aucune mère seule ne reste sans solution de garde."),
                ("Une réforme des retraites « juste »", "est annoncée, sans détail publié à ce jour."),
            ], "sources": [RG_DISCOURS]},
            "mlp": {"mesures": [
                ("Centraliser les recettes de TVA", "puis les reverser aux collectivités selon les besoins fixés par le Parlement."),
                ("Abroger la loi SRU", "et supprimer les amendes aux communes."),
                ("Partir à 60 ans avec 40 annuités", "pour ceux qui ont commencé à travailler avant 20 ans, et refuser tout report de l'âge."),
                ("Un minimum vieillesse à 1 000 € par mois", "et des retraites indexées sur l'inflation."),
                ("Doubler le soutien aux mères isolées,", "avec des contrôles renforcés."),
            ], "sources": [MLP, MLP_BUDGET]},
            "dl": {"mesures": [
                ("Transférer aux collectivités l'essentiel des compétences de l'État", "hors régalien, avec un pouvoir réglementaire."),
                ("Supprimer les ARS", "et confier la répartition des moyens de santé aux préfets."),
                ("Âge légal à 65 ans,", "avec une pension minimale et un minimum vieillesse à 1 000 € par mois."),
                ("Passer progressivement à la retraite par capitalisation.", ""),
                ("Déplafonner le quotient familial.", ""),
            ], "sources": [DL]},
            "jlm": {"mesures": [
                ("Abroger la retraite à 64 ans,", "puis revenir à la retraite à 60 ans à taux plein avec 40 annuités."),
                ("Revenir effectivement aux 35 heures.", ""),
                ("Un statut de « famille monoparentale »", "avec des réductions tarifaires."),
                ("Des « éco-régions »", "organisées selon les bassins versants."),
            ], "sources": [JLM_VOTONS, JLM_LCP]},
        },
        "mots": [
            ("Compensation financière genevoise", "Une part de l'impôt payé à Genève par les frontaliers, reversée aux collectivités de l'Ain et de la Haute-Savoie."),
            ("Loi SRU", "Elle impose aux communes concernées un minimum de logements sociaux, sous peine d'amende."),
            ("ARS", "Les agences régionales de santé, qui organisent l'offre de soins dans chaque région."),
            ("Annuité", "Une année de cotisation pour la retraite."),
            ("Répartition et capitalisation", "Par répartition, les cotisations des actifs paient les pensions ; par capitalisation, chacun épargne pour sa propre retraite."),
            ("Minimum vieillesse", "Une allocation qui garantit un revenu minimum aux personnes âgées aux faibles ressources."),
            ("Quotient familial", "Le mécanisme qui réduit l'impôt sur le revenu selon le nombre d'enfants."),
        ],
    },
}

METHODE = [
    "Les propositions sont reprises au plus près des mots des candidats, sans commentaire, avec leurs sources.",
    "Une coche veut dire que le candidat propose la mesure. Un tiret veut dire qu'elle ne figure pas dans les propositions que nous avons trouvées.",
    "Le programme 2027 de Marine Le Pen n'est pas encore publié : ses mesures viennent de la liste « 22 mesures » de son parti et de son contre-budget d'octobre 2026.",
    "Les programmes évoluent pendant la campagne : nous mettons cette page à jour au fil des publications.",
]
