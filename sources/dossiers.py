"""Dossiers en quatre temps par thème, affichés en tête de chaque thème sur la page programme.
Texte en HTML simple (liens <a>). video = identifiant YouTube quand la vidéo est en ligne, sinon None."""

def a(label, url):
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'

DOSSIERS = {
    "Transports": {
        "video": None,
        "national": [
            "Les transports sont le premier secteur émetteur de gaz à effet de serre en France : 124,9 millions de tonnes équivalent CO2 en 2024, soit 34 % des émissions nationales ("
            + a("SDES, 2026", "https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-transports/fr/18-emissions-de-gaz-a-effet") + ").",
            "Ils pèsent 13 % des dépenses de consommation des ménages ("
            + a("SDES, 2026", "https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-transports/fr/pdf/chiffres-cles-des-transports-2026.pdf") + ").",
            "La voiture reste le premier mode pour aller travailler, et plus encore pour les frontaliers : 82 % d'entre eux la prennent, contre 76 % des autres actifs ("
            + a("Insee, 2024", "https://www.insee.fr/fr/statistiques/8292201") + ").",
        ],
        "local": [
            "Dans le Pays de Gex, 29 400 personnes travaillent en Suisse, soit 62 % des actifs en emploi ("
            + a("Insee, 2022", "https://www.insee.fr/fr/statistiques/6444379") + ").",
            "Genève comptait 116 200 frontaliers actifs fin 2025, dont 19 % domiciliés dans l'Ain ("
            + a("OCSTAT, repris par Econostrum", "https://econostrum.info/suisse/frontaliers-geneve-faible-hausse/") + ").",
            "En Auvergne-Rhône-Alpes, un frontalier parcourt en moyenne 28 km pour aller travailler, 2,2 fois plus que les autres actifs ("
            + a("Insee, 2024", "https://www.insee.fr/fr/statistiques/8290738") + ").",
            "Dans l'Ain, les transports en commun pèsent le plus souvent moins de 5 % des trajets domicile-travail ("
            + a("Préfecture de l'Ain, 2021", "https://www.ain.gouv.fr/contenu/telechargement/17425/122531/file/2021fichedepartementalemobilite.pdf") + ").",
            "Ce qui existe : le Léman Express relie Valserhône à Genève en une demi-heure environ ("
            + a("SNCF Connect", "https://www.sncf-connect.com/train/trajet/bellegarde/geneve")
            + "), et le bus express Gex–Ferney-Voltaire a divisé par deux le temps de trajet aux heures de pointe ("
            + a("Genevois français", "https://www.genevoisfrancais.org/document_util/destination-mobilite-2025") + ").",
            "Ce qui arrive : le tram des Nations jusqu'à Ferney-Voltaire en décembre 2028 ("
            + a("État de Genève", "https://www.ge.ch/document/tram-nations-solution-deplacements-rive-droite")
            + "), et un bus express CERN–Saint-Genis-Pouilly avec un parking relais de 700 places ("
            + a("CERN", "https://home.cern/fr/carrefour-multimodal-de-la-porte-de-france-debut-des-travaux-preparatoires-en-juin-2026/")
            + ", " + a("État de Genève", "https://www.ge.ch/document/44021/telecharger") + ").",
        ],
        "proposition": [
            "<strong>Leasing social</strong> : 1 million de voitures électriques sur cinq ans, à 100 € par mois sans apport, pour les familles modestes ; 100 000 tout de suite pour les auxiliaires de vie et les soignants en zone rurale.",
            "<strong>Pass jeunes</strong> : le train et les transports urbains à 1 € par jour pour les moins de 25 ans.",
            "<strong>Covoiturage</strong> : 5 000 lignes d'ici 2035, avec un premier appel à projets dès les 100 premiers jours.",
            "<strong>Rail</strong> : des investissements massifs et des incitations au report vers le train.",
        ],
        "impact": [
            "<strong>Covoiturage</strong> : le Pays de Gex et Valserhône, d'où une grande partie des actifs part chaque matin vers Genève, sont des candidats naturels au premier appel à projets.",
            "<strong>Leasing social</strong> : pour une aide-soignante du Pays bellegardien qui roule tous les jours, le programme chiffre l'économie à 100 à 200 € par mois par rapport à une voiture thermique.",
            "<strong>Pass jeunes</strong> : un lycéen ou un apprenti de Valserhône ou du Pays de Gex prend le train et les transports urbains pour 1 € par jour. L'application aux lignes transfrontalières reste à préciser.",
            "<strong>Rail</strong> : ces investissements prolongent ce que le territoire a commencé avec le Léman Express, les bus express et le tram des Nations.",
        ],
    },
}

INSEE_GG = "https://insee.fr/fr/statistiques/8731097?sommaire=8731101"

DOSSIERS.update({
    "Pouvoir d'achat": {
        "video": None,
        "national": [
            "Entre janvier 2021 et janvier 2023, les prix de l'alimentation ont augmenté de 15,1 %, bien plus vite que l'ensemble des prix (9,6 %) ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/9027653") + ").",
            "Pour faire face, les ménages ont réduit leurs achats : la consommation alimentaire a baissé de 6,3 % en volume entre 2021 et 2024 ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/8907465") + ").",
        ],
        "local": [
            "Chez nous, il y a deux niveaux de vie. Dans le Genevois français, le niveau de vie médian des ménages frontaliers était de 41 900 € par an en 2018, contre 20 200 € pour les ménages qui travaillent en France ("
            + a("Insee, 2026", INSEE_GG) + ").",
            "Ceux qui sont payés en euros vivent pourtant sur le même territoire, avec les mêmes loyers et les mêmes prix.",
        ],
        "proposition": [
            "<strong>Salaire net</strong> : une baisse progressive de la CSG (la contribution prélevée sur la fiche de paie) augmente de 85 à 150 € par mois le salaire net de ceux qui gagnent moins de 4 000 € net.",
            "<strong>Chèque énergie</strong> : 500 € pour 6 millions de familles, 200 € pour 10 millions de familles des classes moyennes.",
            "<strong>Courses</strong> : transparence sur les marges de l'agroalimentaire et 100 produits du quotidien vendus à prix coûtant.",
            "<strong>Électricité</strong> : pas de hausse plus rapide que l'inflation, et plus d'heures creuses en journée.",
        ],
        "impact": [
            "La hausse du salaire net vise d'abord ceux qui travaillent côté français : employés du commerce, de l'industrie, des services publics, du soin.",
            "Le chèque énergie et le prix de l'électricité bloqué concernent tous les foyers, frontaliers ou non.",
        ],
    },
    "Énergie": {
        "video": None,
        "national": [
            "En 2025, 95,2 % de l'électricité produite en France vient du nucléaire et des renouvelables, un record ("
            + a("RTE, via Connaissance des énergies", "https://www.connaissancedesenergies.org/la-production-electrique-bas-carbone-de-la-france-atteint-un-maximum-historique-en-2025") + ").",
            "Le nucléaire en fournit 68,1 %, les renouvelables 156 TWh (hydraulique, éolien, solaire) ("
            + a("CRE, via Opéra Énergie", "https://opera-energie.com/media/bilan-2025-cre-le-nouveau-visage-du-marche-francais/") + ").",
        ],
        "local": [
            "Le barrage de Génissiat, sur le Rhône à quelques kilomètres de Valserhône, a une puissance de 420 MW ("
            + a("OpenInfraMap", "https://openinframap.org/stats/area/France/plants/80667335")
            + ") ; sa production correspond à la consommation de 700 000 foyers ("
            + a("CNR", "https://www.entrepriseetdecouverte.fr/wp-content/uploads/2019/07/depliant-genissiat-scolaires-2020.pdf") + ").",
            "Auvergne-Rhône-Alpes produit 21,8 % de l'électricité française, dont 25,5 % de renouvelable ("
            + a("RTE, 2026", "https://assets.rte-france.com/prod/public/2026-06/2026-06-15-fiche-presse-bilan-electrique-aura.pdf") + ").",
        ],
        "proposition": [
            "<strong>Pompes à chaleur</strong> : 1 million à 1 € par jour, en priorité pour les logements chauffés au fioul ou au gaz.",
            "<strong>Renouvelables</strong> : au moins doubler les capacités d'ici 2035, avec un contrat entre l'État et chaque région, et l'autoconsommation encouragée.",
            "<strong>Nucléaire</strong> : prolonger et sécuriser les réacteurs existants, et rendre le contrôle de la sûreté de nouveau indépendant.",
        ],
        "impact": [
            "Pour une maison de nos hameaux chauffée au fioul, la pompe à chaleur à 1 € par jour remplace une facture qui dépend du prix du pétrole.",
            "Un territoire qui produit déjà beaucoup d'électricité renouvelable a tout intérêt à ce que l'énergie soit produite et partagée au plus près des habitants.",
        ],
    },
    "Climat et adaptation": {
        "video": None,
        "national": [
            "La France se prépare officiellement à un réchauffement de +4 °C d'ici 2100, +2,7 °C dès 2050 ("
            + a("ministère de la Transition écologique", "https://www.ecologie.gouv.fr/presse/france-adopte-trajectoire-rechauffement-reference-guider-ladaptation-changement-climatique") + ").",
            "Le réchauffement a déjà atteint +1,7 °C en France hexagonale ("
            + a("Vie publique", "https://www.vie-publique.fr/en-bref/297876-rechauffement-climatique-quelle-france-4-degc-en-2100") + ").",
        ],
        "local": [
            "La montagne se réchauffe deux fois plus vite : +1,97 °C dans les Alpes françaises entre 1900 et 2016 ("
            + a("Irstea / INRAE", "https://hal.inrae.fr/hal-02607360/document") + ").",
            "Chez nous, ça se voit sur la neige, sur l'eau et sur les forêts du Jura et du Bugey, et dans les écoles qui deviennent trop chaudes l'été.",
        ],
        "proposition": [
            "<strong>200 milliards d'euros</strong> d'investissement public sur le quinquennat pour la révolution écologique.",
            "<strong>Écoles</strong> : rénover 4 000 écoles primaires par an et plus de 2 800 collèges et lycées.",
            "<strong>Droit à la fraîcheur</strong> : ombrage, refuges climatiques, piscines gratuites pendant les canicules.",
            "<strong>Sécurité civile</strong> : 1 milliard d'euros face aux canicules et aux incendies.",
            "<strong>Écologie dans la Constitution</strong> et une loi de programmation qui donne de la visibilité aux communes.",
        ],
        "impact": [
            "La rénovation des écoles touche directement les communes, qui en sont propriétaires : des classes vivables l'été et des factures de chauffage plus basses l'hiver.",
            "Une loi de programmation permet aux communes de planifier leurs travaux sur plusieurs années, au lieu d'attendre chaque budget.",
        ],
    },
    "Financement et fiscalité": {
        "video": None,
        "national": [
            "La dette publique atteint 3 595,5 milliards d'euros, soit 119 % du PIB, fin juin 2026 ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/9053525") + ").",
            "Les 500 plus grandes fortunes professionnelles pèsent 1 076 milliards d'euros en 2026 ("
            + a("Challenges, via FashionUnited", "https://fashionunited.fr/actualite/people/bernard-arnault-redevient-la-1ere-fortune-professionnelle-de-france-selon-challenges/2026070842308")
            + "), un total multiplié par 6,6 en vingt ans ("
            + a("Observatoire des inégalités", "https://www.inegalites.fr/En-20-ans-le-patrimoine-des-500-plus-grandes-fortunes-a-ete-multiplie-par") + ").",
        ],
        "local": [
            "À Valserhône, le revenu fiscal médian est de 27 090 € par an et par unité de consommation ("
            + a("Banatic / Insee", "https://www.banatic.interieur.gouv.fr/commune/01033-Valserh%C3%B4ne") + ").",
            "La contribution exceptionnelle ne concerne que les patrimoines de plus de 100 millions d'euros, une infime minorité de foyers.",
        ],
        "proposition": [
            "<strong>Contribution exceptionnelle</strong> sur les patrimoines de plus de 100 millions d'euros, prélevée une seule fois : 50 milliards pour un fonds dédié à la transition.",
            "<strong>Pollueurs</strong> : taxe européenne sur les superprofits pétroliers, fin des exonérations sur le kérosène des vols intérieurs, jets privés et yachts ciblés.",
            "<strong>Épargne</strong> : un Livret de souveraineté écologique et sociale à 2,5 %, qui prête aux collectivités à taux bas.",
            "<strong>Europe</strong> : un grand emprunt européen pour la transition.",
        ],
        "impact": [
            "L'argent du livret prêté à taux bas aux collectivités peut financer des projets concrets chez nous : écoles, réseaux de chaleur, transports.",
            "La dépense est financée par ceux qui ont le plus, pas par les classes moyennes du territoire.",
        ],
    },
    "Industrie et commerce": {
        "video": None,
        "national": [
            "L'industrie ne représente plus que 11,4 % de l'emploi en France en 2024 ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/fichier/9050707/if_ina_228.pdf") + ").",
        ],
        "local": [
            "L'Ain compte parmi les premiers départements industriels de France ("
            + a("France Travail", "https://www.francetravail.org/regions/auvergne-rhone-alpes/actualites/26/ain-france-travail-et-l-uimm-ensemble-pour-l-industrie.html?type=article") + ").",
            "C'est le 1er département français pour la production de produits en plastique, et pour la fabrication de moules ("
            + a("CCI de l'Ain", "https://www.ain.cci.fr/sites/g/files/mwbcuj1466/files/2024-02/Chiffres%20cle%CC%81s%202024%20AIN_.pdf") + ").",
        ],
        "proposition": [
            "<strong>État d'urgence industriel</strong> pour les filières menacées.",
            "<strong>Acheter européen</strong> : une part de la commande publique réservée aux productions européennes.",
            "<strong>Fin du dumping</strong> : droits de douane et mesures miroirs contre les produits qui ne respectent pas nos normes.",
            "<strong>Filières</strong> : batteries, pompes à chaleur, mobilité électrique, décarbonation de l'industrie.",
            "<strong>Data centers</strong> mieux encadrés, avec récupération de leur chaleur pour les réseaux locaux.",
        ],
        "impact": [
            "Plasturgie, mécanique, moules : nos filières sont exposées à la concurrence des importations. Les règles contre le dumping et la commande publique européenne les protègent directement.",
            "Les pompes à chaleur et la mobilité électrique sont des marchés où nos entreprises peuvent fournir des pièces et des savoir-faire.",
        ],
    },
    "Numérique et IA": {
        "video": None,
        "national": [
            "En 2025, 18 % des entreprises françaises utilisent l'intelligence artificielle, trois fois plus qu'en 2023, contre 20 % dans l'Union européenne ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/9025878") + ").",
        ],
        "local": [
            "Le web est né à côté de chez nous : Tim Berners-Lee l'a inventé au CERN en 1989 ("
            + a("CERN", "https://home.cern/fr/science/computing/birth-web/where-web-was-born/") + "), puis le CERN l'a mis dans le domaine public en 1993.",
            "Le CERN montre ce que des pays européens peuvent faire en mettant leurs chercheurs et leurs moyens en commun.",
        ],
        "proposition": [
            "<strong>IA européenne</strong> : un fonds souverain et des marchés publics réservés aux IA européennes.",
            "<strong>Moins de paperasse</strong> : l'IA au service des démarches, et 100 000 agents redéployés auprès des usagers.",
            "<strong>Plateformes</strong> : sanctions puis suspension en cas de désinformation, de haine ou de pédocriminalité.",
            "<strong>Fin de la publicité ciblée</strong> qui exploite nos données et nos conversations avec l'IA.",
            "<strong>Une communauté européenne de la tech</strong>, sur le modèle de la CECA, qui mutualise la recherche et les puissances de calcul.",
        ],
        "impact": [
            "100 000 agents rendus aux usagers, c'est plus de monde au guichet pour les démarches compliquées, dans les mairies et les services publics.",
            "Le Pays de Gex et Genève comptent déjà de nombreux chercheurs et ingénieurs : une stratégie européenne de la tech peut s'appuyer sur eux.",
        ],
    },
    "Europe et sécurité": {
        "video": None,
        "national": [
            "Le 2 mars 2026, la Suisse et l'Union européenne ont signé un nouveau paquet d'accords, les « Bilatérales III » ("
            + a("Confédération suisse", "https://www.admin.ch/fr/newnsb/afSUBKNIaRs3s1tqaCebd") + ").",
            "Ce paquet adapte notamment l'accord sur la libre circulation des personnes ("
            + a("Confédération suisse", "https://www.admin.ch/gov/fr/accueil/documentation/paquetsuisseue.html") + ").",
        ],
        "local": [
            "Genève compte 116 200 frontaliers, dont 19 % vivent dans l'Ain ("
            + a("OCSTAT, via Econostrum", "https://econostrum.info/suisse/frontaliers-geneve-faible-hausse/") + ").",
            "Leur droit de travailler à Genève repose sur la libre circulation : pour nous, l'Europe se vit tous les matins à la douane.",
        ],
        "proposition": [
            "<strong>Un pacte européen de souveraineté et de sécurité</strong>, proposé à nos partenaires dès les premiers jours.",
            "<strong>Ukraine</strong> : se tenir aux côtés de la résistance ukrainienne, sans faiblir.",
        ],
        "impact": [
            "Une Europe plus forte et plus unie pèse davantage dans ses relations avec la Suisse, dont dépendent des dizaines de milliers d'emplois de notre territoire.",
        ],
    },
    "Institutions": {
        "video": None,
        "national": [
            "Le 49.3 permet au gouvernement de faire adopter une loi sans vote de l'Assemblée. Entre 2022 et 2023, il a été utilisé 23 fois ("
            + a("Vie publique", "https://www.vie-publique.fr/fiches/19494-le-recours-larticle-493-de-la-constitution") + ").",
        ],
        "local": [
            "Aux législatives de 2024, 65 % des électeurs de la 3e circonscription de l’Ain ont voté au second tour, moins que la moyenne nationale (67 %) ("
            + a("Datan", "https://datan.fr/deputes/ain-01/depute_olga-givernet") + ").",
        ],
        "proposition": [
            "<strong>La proportionnelle</strong> : les sièges de députés répartis selon le score de chaque liste, instaurée avant toute nouvelle élection législative.",
            "<strong>Un Parlement plus fort</strong> : le Premier ministre devra obtenir la confiance de l'Assemblée, et le 49.3 sera supprimé.",
            "<strong>Le référendum d'initiative citoyenne</strong> : les citoyens pourront eux-mêmes déclencher un vote.",
        ],
        "impact": [
            "Avec la proportionnelle, chaque voix compte pour la composition de l'Assemblée, même quand on vote pour une liste qui n'arrive pas en tête chez nous.",
            "Le référendum d'initiative citoyenne donne aux habitants un moyen direct de mettre un sujet sur la table.",
        ],
    },
    "Territoires": {
        "video": None,
        "national": [
            "Le budget 2026 demande environ 2 milliards d'euros d'effort aux collectivités ("
            + a("Maire-info", "https://www.maire-info.com/dilico-dgf-fonds-vert-ce-que-contient-finalement-le-budget-2026-article2-30440")
            + "), et la dotation de l'État baisse dans plus de la moitié des communes ("
            + a("AMF", "https://www.amf.asso.fr/documents-budget-2026-ni-coherence-ni-visibilite-pour-les-collectivites-locales-une-nouvelle-fois-ponctionnees/43003") + ").",
        ],
        "local": [
            "Notre territoire reçoit aussi de l'argent de Genève : la compensation financière genevoise versée à l'Ain en 2025 s'élève à 98,4 millions d'euros, dont 32,1 millions pour des projets du Pays de Gex et du Pays bellegardien ("
            + a("État de Genève", "https://www.ge.ch/document/43703/telecharger") + ").",
        ],
        "proposition": [
            "<strong>Une loi pluriannuelle des finances locales</strong>, dès l'élection, pour que les communes ne dépendent plus des soubresauts de chaque budget.",
            "<strong>Décentraliser et simplifier</strong> : le maire ne sera plus l'obligé du préfet, et la bureaucratie ne sera plus le cauchemar des élus.",
        ],
        "impact": [
            "Une commune comme Valserhône pourra prévoir ses investissements sur plusieurs années, au lieu de découvrir chaque automne ce que l'État lui retire.",
        ],
    },
    "Travail et solidarités": {
        "video": None,
        "national": [
            "En 2024, 764 salariés sont morts dans un accident du travail, et 1 297 décès sont liés au travail au total ("
            + a("Vie publique", "https://www.vie-publique.fr/en-bref/301137-accidents-du-travail-mortels-764-deces-en-2024") + ").",
            "Un quart des familles avec enfants mineurs sont monoparentales (25 % en 2022) ("
            + a("Insee", "https://www.insee.fr/fr/statistiques/8612510") + ").",
        ],
        "local": [
            "En Auvergne-Rhône-Alpes, huit familles monoparentales sur dix ont une femme à leur tête, et 36,9 % des membres de ces familles vivent sous le seuil de pauvreté ("
            + a("Insee, 2025", "https://www.insee.fr/fr/statistiques/fichier/8659054/ar_inf_164.pdf") + ").",
        ],
        "proposition": [
            "<strong>Dignité au travail</strong> : une loi intégrale écrite avec les partenaires sociaux.",
            "<strong>Mamans solo</strong> : un statut pour qu'aucune mère seule ne reste sans solution de garde.",
        ],
        "impact": [
            "Dans un département industriel comme le nôtre, la sécurité au travail concerne des milliers de salariés.",
            "Pour une mère seule qui travaille en horaires décalés, une solution de garde, c'est la possibilité de garder son emploi.",
        ],
    },
})
