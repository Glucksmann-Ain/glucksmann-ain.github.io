"""Quiz « La Bataille de France » : figures (rôle dans la campagne), thèmes et banque de questions.
Priorité : programme, contexte national, histoire des luttes sociales et de la France libre, références de la campagne ; pas de questions sur les carrières de l'équipe.
Chaque question : (thème, question, [bonne réponse, 3 mauvaises], explication, (source, lien)).
La bonne réponse est toujours écrite en premier ; le jeu mélange l'ordre.
Rien sur les autres candidats, et aucune question sensible politiquement (position non détaillée,
sujet polémique) : dans le doute, on ne la met pas. Chaque question a une source vérifiable.
Une question signalée par un joueur est retirée de la liste le temps de la vérifier."""

SITE = "https://glucksmann-ain.github.io/"
TRACT = "Tract « France Libre »"
LIVRET = "Livret « Révolution écologique »"
DISCOURS = "Discours du 6 décembre 2026"
U_TRACT = SITE + "outils/tract-france-libre.pdf"
U_LIVRET = SITE + "outils/livret-revolution-ecologique.pdf"
U_DISCOURS = SITE + "outils/discours-6-decembre-2026.pdf"

# thème -> (figure, rôle, intitulé du thème, icône)
THEMES = {
    "international": ("Raphaël Glucksmann", "Candidat à l'élection présidentielle 2027", "International, Europe et défense", "globe"),
    "social": ("Jérôme Guedj", "Porte-parole de la campagne", "Social, travail et retraites", "rouage"),
    "numerique": ("Aurore Lalucq", "Porte-parole de la campagne", "Numérique et économie", "radio"),
    "laicite": ("Emmanuel Maurel", "Porte-parole de la campagne, chargé des discours", "Laïcité, République et société", "colonne"),
    "ecologie": ("Yannick Jadot", "Codirige le comité politique de la campagne", "Écologie et climat", "feuille"),
    "femmes": ("Laurence Rossignol", "Présidente de l'association de financement de la campagne", "Égalité et démocratie", "urne"),
    "territoires": ("Carole Delga", "Codirige le comité politique de la campagne", "Territoires et régions", "montagne"),
    "sante": ("Lamia El Aaraje", "Porte-parole de la campagne", "Santé", "coeur"),
}

# Membres de l'état-major qui posent aussi des questions pendant la partie.
# Personne n'est nommé sur la page d'accueil du quiz : seuls les thèmes y figurent.
# Chaque question d'un thème est attribuée une fois pour toutes (selon sa réf.) à l'un des présentateurs du thème.
RENFORTS = {
    "international": [("Chloé Ridel", "Membre de l'état-major de campagne")],
    "laicite": [("Karim Bouamrane", "Membre de l'état-major de campagne")],
    "territoires": [("Florence Blatrix Contat", "Membre de l'état-major de campagne")],
    "sante": [("Aurélien Rousseau", "Membre de l'état-major de campagne")],
}

QUESTIONS = [
    # ── International, Europe et défense ─────────────────────────────
    ("international", "Que propose Raphaël Glucksmann à nos partenaires européens dès les premiers jours de son mandat ?",
     ["Un pacte de souveraineté et de sécurité commune", "La fin de l'espace Schengen", "Un référendum sur l'euro", "Un traité de libre-échange avec les États-Unis"],
     "Ce pacte comprend l'extension du parapluie nucléaire français, la réorientation des politiques européennes et un « saut fédéral ».",
     (DISCOURS + ", p. 14", U_DISCOURS)),
    ("international", "Le 18 juin 1940, d'où le général de Gaulle lance-t-il son appel à continuer le combat ?",
     ["De Londres, sur les ondes de la BBC", "D'Alger", "De Bordeaux", "De Brazzaville"],
     "Le discours passe par la radio britannique, car la censure allemande interdit de le diffuser en France. C'est le texte fondateur de la France libre.",
     ("Gouvernement, « L'Appel du 18 Juin 1940 : un discours fondateur »", "https://www.info.gouv.fr/actualite/lappel-du-18-juin-1940-un-discours-fondateur")),
    ("international", "Quelle phrase célèbre est associée à l'appel du 18 juin ?",
     ["« La France a perdu une bataille ! Mais la France n'a pas perdu la guerre ! »", "« Je vous ai compris ! »", "« Ils ne passeront pas ! »", "« Vive le Québec libre ! »"],
     "Elle ouvre l'affiche « À tous les Français », qui résume les discours de De Gaulle à la BBC des 18, 19 et 22 juin 1940.",
     ("Musée de l'Armée, fiche sur l'affiche de l'appel du 18 juin", "https://www.musee-armee.fr/fileadmin/user_upload/Documents/Support-Visite-Fiches-Objets/Fiches-1939-1945/MA_fiche-objet-affiche-18-juin.pdf")),
    # ── Social, travail et salaires ──────────────────────────────────
    ("social", "Avec la baisse de la CSG, combien gagnerait en plus un salarié payé moins de 4 000 € net par mois ?",
     ["Entre 85 et 150 € net par mois", "Entre 10 et 20 € par mois", "Entre 300 et 500 € par mois", "Rien : la mesure ne concerne que les retraités"],
     "La baisse progressive de la CSG est financée par une contribution sur les méga-héritages.",
     (DISCOURS + ", p. 8", U_DISCOURS)),
    ("sante", "En quelle année les ordonnances qui créent la Sécurité sociale sont-elles adoptées ?",
     ["1945", "1936", "1958", "1968"],
     "Les ordonnances des 4 et 19 octobre 1945 créent la Sécurité sociale, au lendemain de la Seconde Guerre mondiale.",
     ("Vie publique, « Qu'est-ce que l'État-providence ? »", "https://www.vie-publique.fr/fiches/24110-quest-ce-que-letat-providence")),
    ("sante", "Quel ministre, ancien ouvrier, a mis en œuvre la Sécurité sociale à partir de 1945 ?",
     ["Ambroise Croizat", "Léon Blum", "Pierre Mendès France", "Jean Jaurès"],
     "Ancien ouvrier ajusteur-outilleur devenu ministre du Travail, Ambroise Croizat a regroupé les assurances sociales dans une caisse unique.",
     ("Hérodote, « La France se dote d'une Sécurité sociale révolutionnaire »", "https://www.herodote.net/4_19_octobre_1945-evenement-19451004.php")),
    ("social", "Combien de salariés sont morts d'un accident du travail en France en 2024 ?",
     ["764", "76", "7 640", "12"],
     "C'est tout l'enjeu de la loi intégrale sur la dignité des travailleurs que propose Raphaël Glucksmann, écrite avec les partenaires sociaux.",
     ("Vie publique, « Accidents du travail mortels : 764 décès en 2024 »", "https://www.vie-publique.fr/en-bref/301137-accidents-du-travail-mortels-764-deces-en-2024")),
    # ── Numérique et économie ────────────────────────────────────────
    ("numerique", "Où le web a-t-il été inventé, en 1989 ?",
     ["Au CERN, à côté de chez nous", "Dans la Silicon Valley", "Au MIT, à Boston", "À Helsinki"],
     "Tim Berners-Lee l'a inventé au CERN, à la frontière franco-suisse, avant que le CERN le mette dans le domaine public.",
     ("CERN, « Où le web est né »", "https://home.cern/fr/science/computing/birth-web/where-web-was-born/")),
    ("numerique", "Sur quel modèle Raphaël Glucksmann veut-il bâtir une communauté européenne de la tech et de l'IA ?",
     ["La CECA, la Communauté européenne du charbon et de l'acier", "Le plan Marshall", "L'OTAN", "Le Concorde"],
     "Comme la CECA en 1951, ce bloc rassemblerait les chercheurs, mutualiserait les puissances de calcul et joindrait les investissements européens.",
     (DISCOURS + ", p. 14", U_DISCOURS)),
    ("numerique", "Que propose Raphaël Glucksmann pour les marchés publics de l'intelligence artificielle ?",
     ["Les réserver aux IA européennes, avec un fonds souverain", "Les ouvrir sans condition", "Les confier aux grandes plateformes américaines", "Les supprimer"],
     "Un fonds souverain pour l'IA et des marchés publics réservés aux IA européennes.",
     (TRACT + ", p. 1", U_TRACT)),
    ("numerique", "Que deviendraient les plateformes qui laissent faire la désinformation, la haine ou la pédocriminalité ?",
     ["Elles seraient sanctionnées, puis suspendues", "Elles seraient subventionnées", "Elles recevraient un simple avertissement", "Elles seraient rachetées par l'État"],
     "Et TikTok serait banni s'il continue de violer nos lois.",
     (TRACT + ", p. 1", U_TRACT)),
    ("numerique", "Quelle part des entreprises françaises utilisaient l'intelligence artificielle en 2025 ?",
     ["18 %", "3 %", "45 %", "70 %"],
     "C'est un peu moins que la moyenne de l'Union européenne (20 %).",
     ("Insee, 2025", "https://www.insee.fr/fr/statistiques/9025878")),
    # ── Laïcité, République et société ───────────────────────────────
    ("laicite", "Quel texte est considéré comme le fondement de la laïcité en France ?",
     ["La loi du 9 décembre 1905 de séparation des Églises et de l'État", "La loi Jules Ferry de 1882", "La Constitution de 1958", "L'édit de Nantes de 1598"],
     "Même sans employer le mot, la loi de 1905 est considérée comme le texte fondateur de la laïcité.",
     ("Vie publique, la loi du 9 décembre 1905", "https://www.vie-publique.fr/fiches/271400-la-loi-du-9-decembre-1905-de-separation-des-eglises-et-de-letat")),
    ("laicite", "Que dit l'article 2 de la loi de 1905 ?",
     ["« La République ne reconnaît, ne salarie ni ne subventionne aucun culte »", "« La République interdit toute religion »", "« La France reconnaît quatre cultes officiels »", "« Chaque commune choisit sa religion »"],
     "L'article 1er, lui, garantit la liberté de conscience et le libre exercice des cultes.",
     ("Vie publique, la loi du 9 décembre 1905", "https://www.vie-publique.fr/fiches/271400-la-loi-du-9-decembre-1905-de-separation-des-eglises-et-de-letat")),
    ("laicite", "Dans quelle partie de la France métropolitaine la loi de 1905 ne s'applique-t-elle pas ?",
     ["En Alsace-Moselle", "En Corse", "En Bretagne", "À Paris"],
     "En Alsace-Moselle, le droit local des cultes vient en grande partie du concordat de 1801.",
     ("Larousse, loi de séparation des Églises et de l'État", "https://www.larousse.fr/encyclopedie/divers/loi_de_s%C3%A9paration_des_%C3%89glises_et_de_l%C3%89tat/143934")),
    ("femmes", "Que propose Raphaël Glucksmann avant toute nouvelle élection législative ?",
     ["Instaurer la proportionnelle", "Supprimer le Sénat", "Allonger le mandat des députés", "Rendre le vote obligatoire"],
     "Avec la proportionnelle, chaque parti obtient un nombre de sièges proportionnel à ses voix.",
     (DISCOURS + ", p. 6", U_DISCOURS)),
    # ── Écologie et climat ───────────────────────────────────────────
    ("ecologie", "Combien d'argent public Raphaël Glucksmann veut-il investir dans la révolution écologique sur le quinquennat ?",
     ["200 milliards d'euros", "2 milliards d'euros", "20 milliards d'euros", "2 000 milliards d'euros"],
     "L'objectif : viser la neutralité carbone en 2050 tout en stabilisant la dette à l'horizon 2032.",
     (LIVRET + ", p. 8", U_LIVRET)),
    ("ecologie", "De combien les Alpes françaises se sont-elles réchauffées entre 1900 et 2016 ?",
     ["+1,97 °C", "+0,2 °C", "+0,5 °C", "+6 °C"],
     "La montagne se réchauffe deux fois plus vite que la moyenne.",
     ("Irstea / INRAE", "https://hal.inrae.fr/hal-02607360/document")),
    ("ecologie", "Combien de pompes à chaleur à 1 € par jour Raphaël Glucksmann propose-t-il ?",
     ["1 million", "10 000", "100 000", "10 millions"],
     "En priorité pour les logements chauffés au fioul ou au gaz, ou les plus exposés aux fortes chaleurs.",
     (LIVRET + ", p. 13", U_LIVRET)),
    ("ecologie", "Qu'est-ce que le « droit à la fraîcheur » ?",
     ["Ombrage, refuges climatiques et piscines gratuites pendant les canicules", "Un climatiseur offert à chaque foyer", "La fermeture des écoles tout l'été", "Une taxe sur la chaleur"],
     "Un plan national avec les collectivités, avec aussi des toitures fraîches et la location de climatiseurs d'urgence.",
     (LIVRET + ", p. 18", U_LIVRET)),
    ("ecologie", "D'ici 2035, Raphaël Glucksmann veut au moins…",
     ["doubler les capacités d'énergies renouvelables", "diviser par deux les énergies renouvelables", "fermer toutes les centrales nucléaires", "importer plus de gaz"],
     "Avec un contrat entre l'État et chaque région, pour produire l'énergie au plus près des territoires.",
     (LIVRET + ", p. 15", U_LIVRET)),
    # ── Droits des femmes et égalité ─────────────────────────────────
    ("femmes", "Quel texte donne le droit de vote aux Françaises ?",
     ["L'ordonnance du 21 avril 1944", "La Déclaration des droits de l'homme de 1789", "La loi de 1905", "La Constitution de 1958"],
     "Son article 17 dispose que « les femmes sont électrices et éligibles dans les mêmes conditions que les hommes ».",
     ("Vie publique, les étapes du droit de vote des femmes", "https://www.vie-publique.fr/fiches/23925-grandes-etapes-de-la-conquete-du-droit-de-vote-des-femmes")),
    ("femmes", "Quelle ministre a porté la loi de 1975 qui autorise l'IVG ?",
     ["Simone Veil", "Gisèle Halimi", "Françoise Giroud", "Édith Cresson"],
     "Ministre de la Santé, elle a défendu le texte devant une Assemblée presque entièrement masculine. La loi est promulguée le 17 janvier 1975.",
     ("Gouvernement, « IVG, la conquête d'un droit »", "https://www.info.gouv.fr/actualite/ivg-il-y-a-50-ans-la-loi-veil-etait-promulguee")),
    ("femmes", "En quelle année la France inscrit-elle la liberté de recourir à l'IVG dans sa Constitution ?",
     ["2024", "1975", "2001", "2017"],
     "Le 4 mars 2024, le Congrès l'adopte par 780 voix contre 72. La France est le premier pays au monde à le faire.",
     ("Vie publique, loi constitutionnelle du 8 mars 2024", "https://www.vie-publique.fr/loi/292357-liberte-recours-ivg-dans-la-constitution-avortement-loi-du-8-mars-2024")),
    ("femmes", "Dans le privé en 2024, de combien le revenu salarial moyen des femmes est-il inférieur à celui des hommes ?",
     ["21,8 %", "2 %", "8 %", "40 %"],
     "À temps de travail égal, l'écart reste de 14 %.",
     ("Insee Focus n° 377, février 2026", "https://insee.fr/fr/statistiques/8743657")),
    ("femmes", "Que propose Raphaël Glucksmann pour les mamans solo ?",
     ["Un statut, pour qu'aucune mère seule ne reste sans solution de garde", "Une prime unique de 100 €", "Un congé maternité plus court", "Rien de particulier"],
     "C'est l'une des mesures annoncées dans le discours du 6 décembre 2026.",
     (DISCOURS + ", p. 8", U_DISCOURS)),
    # ── Territoires et régions ───────────────────────────────────────
    ("territoires", "Combien Genève a-t-elle versé à l'Ain en 2025 au titre de la compensation financière genevoise ?",
     ["98,4 millions d'euros", "9,8 millions d'euros", "984 millions d'euros", "1 million d'euros"],
     "Dont 32,1 millions pour des projets du Pays de Gex et du Pays bellegardien.",
     ("État de Genève", "https://www.ge.ch/document/43703/telecharger")),
    ("territoires", "Quelle part des actifs du Pays de Gex travaille en Suisse ?",
     ["62 %", "12 %", "32 %", "92 %"],
     "Soit 29 400 personnes.",
     ("Insee, 2022", "https://www.insee.fr/fr/statistiques/6444379")),
    ("territoires", "Dans la plupart des territoires de l'Ain, quelle part des trajets domicile-travail se fait en transports en commun ?",
     ["Moins de 5 %", "Environ 25 %", "Environ 50 %", "Plus de 75 %"],
     "D'où l'importance du train à 1 € par jour pour les jeunes et des lignes de covoiturage.",
     ("Préfecture de l'Ain, 2021", "https://www.ain.gouv.fr/contenu/telechargement/17425/122531/file/2021fichedepartementalemobilite.pdf")),
    ("territoires", "Que propose Raphaël Glucksmann dès l'élection pour les finances des communes ?",
     ["Une loi pluriannuelle des finances locales", "La suppression des petites communes", "Une baisse des dotations", "La fusion de tous les départements"],
     "Pour que les collectivités ne subissent plus les à-coups des budgets successifs.",
     (DISCOURS + ", p. 7", U_DISCOURS)),
    ("territoires", "Qu'est-ce que le « train à 1 € par jour » ?",
     ["Un pass pour les moins de 25 ans, dans les trains et les transports urbains", "Un billet TGV Paris-Marseille à 1 €", "Un tarif réservé aux retraités", "Un abonnement valable le week-end seulement"],
     "C'est le Pass Mobilité Durable Jeunes.",
     (LIVRET + ", p. 13", U_LIVRET)),
    # ── Santé ────────────────────────────────────────────────────────
    ("sante", "Combien y a-t-il de médecins pour 100 000 habitants en France, en moyenne ?",
     ["339", "39", "1 339", "3 390"],
     "Une moyenne qui cache de fortes inégalités entre territoires.",
     ("Vie publique, les déserts médicaux en quatre questions", "https://www.vie-publique.fr/questions-reponses/298482-les-deserts-medicaux-en-quatre-questions")),
    ("sante", "Selon un sondage Crédoc de 2025, quelle part des personnes interrogées estiment vivre dans un désert médical ?",
     ["44 %", "4 %", "14 %", "84 %"],
     "Près d'une personne sur deux.",
     ("Vie publique, les déserts médicaux en quatre questions", "https://www.vie-publique.fr/questions-reponses/298482-les-deserts-medicaux-en-quatre-questions")),
    ("sante", "À qui iraient tout de suite les 100 000 premières voitures électriques en leasing social ?",
     ["Aux soignants et aux auxiliaires de vie en zone rurale", "Aux ministres", "Aux étudiants parisiens", "Aux chauffeurs de taxi"],
     "Le leasing social prévoit 1 million de voitures électriques à 100 € par mois, sans apport.",
     (LIVRET + ", p. 13", U_LIVRET)),
    # ── Histoire : la France libre, les luttes sociales et les références de la campagne ──
    ("international", "Quel écrivain Raphaël Glucksmann cite-t-il pour défendre les « États-Unis d'Europe » ?",
     ["Victor Hugo", "Émile Zola", "Albert Camus", "Voltaire"],
     "Face aux massacres en Serbie, en 1876, Hugo écrivait : « En un mot, les États-Unis d'Europe. C'est là le but, c'est là le port. »",
     (DISCOURS + ", p. 14", U_DISCOURS)),
    ("international", "Raphaël Glucksmann cite le « pacte vingt fois séculaire » dont parlait De Gaulle. Que lie ce pacte à la grandeur de la France ?",
     ["La liberté du monde", "La puissance de son armée", "La richesse de son industrie", "La gloire de ses rois"],
     "« Le pacte vingt fois séculaire qui lie la grandeur de la France à la liberté du monde » : il dit l'avoir reçu « comme on transmet une religion ».",
     (DISCOURS + ", p. 4", U_DISCOURS)),
    ("social", "Quelle loi de 1864 reconnaît le droit de grève ?",
     ["La loi Ollivier", "La loi Le Chapelier", "La loi Waldeck-Rousseau", "La loi Falloux"],
     "Elle supprime le délit de coalition. Le droit de grève est aujourd'hui inscrit dans le préambule de la Constitution.",
     ("Vie publique, chronologie du droit de grève", "https://www.vie-publique.fr/eclairage/287738-chronologie-du-droit-de-greve-en-france-de-1791-nos-jours")),
    ("social", "Depuis quelle loi les syndicats sont-ils légaux en France ?",
     ["La loi Waldeck-Rousseau de 1884", "La loi Ollivier de 1864", "La loi de 1905", "Les accords de Grenelle de 1968"],
     "Elle autorise les syndicats de salariés et de patrons : c'est l'acte de naissance du syndicalisme français.",
     ("Vie publique, la loi Waldeck-Rousseau", "https://www.vie-publique.fr/fiches/274791-liberte-syndicale-loi-waldeck-rousseau-du-21-mars-1884")),
    ("social", "Qu'obtiennent les salariés en juin 1936, sous le Front populaire ?",
     ["Deux semaines de congés payés et la semaine de 40 heures", "La retraite à 60 ans", "Le salaire minimum", "Cinq semaines de congés payés"],
     "Ces lois prolongent les accords de Matignon : la semaine de travail passe de 48 à 40 heures, sans baisse de salaire.",
     ("Larousse, Front populaire", "https://www.larousse.fr/encyclopedie/divers/Front_populaire/120463")),
    ("social", "Qui dirige le gouvernement du Front populaire en 1936 ?",
     ["Léon Blum", "Jean Jaurès", "Pierre Mendès France", "Édouard Herriot"],
     "Le socialiste Léon Blum dirige le gouvernement jusqu'en juin 1937. Jean Jaurès, lui, était mort en 1914.",
     ("Universalis, Front populaire", "https://www.universalis.fr/encyclopedie/front-populaire-en-bref/")),
    ("laicite", "« Le courage, c'est de chercher la vérité et de la dire » : qui a prononcé cette phrase, citée par Raphaël Glucksmann ?",
     ["Jean Jaurès", "Victor Hugo", "Léon Blum", "Charles de Gaulle"],
     "Jaurès l'a prononcée dans son « Discours à la jeunesse », au lycée d'Albi, en 1903.",
     (DISCOURS + ", p. 16", U_DISCOURS)),
    ("laicite", "Où Jean Jaurès est-il assassiné, le 31 juillet 1914 ?",
     ["Au café du Croissant, à Paris", "À la Chambre des députés", "Au lycée d'Albi", "Devant la mine de Carmaux"],
     "Il est abattu par Raoul Villain, à la veille de la Première Guerre mondiale. Ses cendres entrent au Panthéon en 1924.",
     ("Assemblée nationale, chronologie de Jean Jaurès", "https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/histoire/1914-1918/hommage-a-jean-jaures/elements-biographiques/chronologie")),
    ("laicite", "Quelle formule célèbre résume la manière de gouverner de Pierre Mendès France ?",
     ["« Gouverner, c'est choisir »", "« Gouverner, c'est prévoir »", "« L'État, c'est moi »", "« Le pouvoir use »"],
     "En juin 1954, il proposa un contrat à l'Assemblée : la paix en Indochine en un mois, ou sa démission.",
     ("Élysée, 40 ans de la disparition de Pierre Mendès France", "https://www.elysee.fr/emmanuel-macron/2022/10/18/40-ans-de-la-disparition-de-pierre-mendes-france")),
    ("femmes", "Pour défendre le référendum d'initiative citoyenne, Raphaël Glucksmann reprend une idée de Pierre Mendès France. Laquelle ?",
     ["La « démocratie de participation »", "La « démocratie d'opinion »", "Le « gouvernement des juges »", "La « monarchie républicaine »"],
     "« Il est temps qu'advienne cette démocratie de participation dont parlait Mendès France. »",
     (DISCOURS + ", p. 7", U_DISCOURS)),
    ("femmes", "En 1936, combien de femmes Léon Blum fait-il entrer au gouvernement, alors qu'elles n'ont pas encore le droit de vote ?",
     ["Trois", "Aucune", "Une", "Douze"],
     "Cécile Brunschvicg, Suzanne Lacore et Irène Joliot-Curie deviennent sous-secrétaires d'État.",
     ("Assemblée nationale, le gouvernement du Front populaire", "https://www2.assemblee-nationale.fr/14/evenements/2016/80eme-anniversaire-de-la-victoire-du-front-populaire-3-mai-2016/le-nouveau-gouvernement/composition-du-gouvernement")),
    # ── Résistance, luttes sociales, République (questions sans enjeu polémique) ──
    ("international", "Qui a créé le Conseil national de la Résistance, à la demande du général de Gaulle ?",
     ["Jean Moulin", "Pierre Brossolette", "Lucie Aubrac", "Jean Zay"],
     "Sa première réunion a lieu le 27 mai 1943 à Paris, en pleine Occupation, pour unifier les mouvements de résistance.",
     ("Ministère des Armées, Chemins de mémoire, le programme du CNR", "https://www.defense.gouv.fr/chemins-memoire/actualites/programme-du-cnr-elaboration-mise-application")),
    ("international", "Comment s'intitule le programme du Conseil national de la Résistance, adopté le 15 mars 1944 ?",
     ["« Les Jours heureux »", "« Le Temps des cerises »", "« La France d'abord »", "« Le Chant des partisans »"],
     "Adopté dans la clandestinité, il prépare les mesures à prendre à la Libération du pays.",
     ("Ministère des Armées, Chemins de mémoire, le programme du CNR", "https://www.defense.gouv.fr/chemins-memoire/actualites/programme-du-cnr-elaboration-mise-application")),
    ("social", "Combien de semaines de congés payés les salariés ont-ils aujourd'hui en France ?",
     ["Cinq", "Deux", "Trois", "Six"],
     "On est passé de deux semaines en 1936 à cinq aujourd'hui, par étapes successives.",
     ("LCP, « Il y a 90 ans, les congés payés »", "https://lcp.fr/index%2ephp/actualites/ces-lois-qui-font-votre-ete-il-y-a-90-ans-les-conges-payes-439778")),
    ("laicite", "Quel journal Jean Jaurès fonde-t-il en 1904 ?",
     ["L'Humanité", "Le Populaire", "Libération", "Le Figaro"],
     "L'année suivante, il intervient dans le débat sur la loi de séparation des Églises et de l'État pour défendre la laïcité.",
     ("Assemblée nationale, chronologie de Jean Jaurès", "https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/histoire/1914-1918/hommage-a-jean-jaures/elements-biographiques/chronologie")),
    ("sante", "Quel est l'âge moyen des médecins en activité au 1er janvier 2025 ?",
     ["49,9 ans", "39,9 ans", "59,9 ans", "64,9 ans"],
     "Les médecins rajeunissent : 31 % ont moins de 40 ans, contre 17 % en 2012.",
     ("Vie publique, la politique contre les déserts médicaux", "https://www.vie-publique.fr/eclairage/24080-sante-quelle-politique-publique-contre-les-deserts-medicaux")),
]

# Séries suivantes : un fichier quiz_serieN.py par série, chacun avec une liste SERIE_N
# au même format. Elles s'ajoutent toutes seules à la banque.
import importlib.util as _iu, pathlib as _pl
for _f in sorted(_pl.Path(__file__).resolve().parent.glob("quiz_serie*.py"),
                 key=lambda f: int(f.stem.replace("quiz_serie", "") or 0)):
    _spec = _iu.spec_from_file_location(_f.stem, _f)
    _mod = _iu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    QUESTIONS += getattr(_mod, "SERIE_" + _f.stem.replace("quiz_serie", ""))

# Classement des militants : le quiz envoie pseudo et score à un formulaire Google
# (« Quiz La Bataille de France - classement »), et lit les réponses dans le classeur
# publié sur le web au format CSV. Tant que « csv » est vide, le classement affiche « bientôt ».
# Classeur des réponses : https://docs.google.com/spreadsheets/d/1AMZVlJ4DXh9bYigwp_cDjz5-0vAwsRJTH5hOWDnd9hU/edit
# (pour retirer un pseudo, supprimer sa ligne dans ce classeur).
CLASSEMENT = {
    "formulaire": "https://docs.google.com/forms/d/e/1FAIpQLSf9H7hrD2LPrUh2WMLWDaAXe8XFGB-pXrujPall9tvnpbsQ5w/formResponse",
    "champs": {"pseudo": "entry.1766588594", "score": "entry.131467172",
               "bonnes": "entry.439742303", "serie": "entry.1170149605"},
    "csv": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTu8SXiwPkTTHxcqZkvOWL6zeffwPsXq0lFQKMdNGOZ0PCyMx8ZH_ILRmR0wqrAH1_wty0PmZfoz3m2/pub?gid=158623985&single=true&output=csv",
}

GRADES = [(0, "Recrue"), (50, "Soldat"), (120, "Caporal"), (250, "Sergent"), (400, "Lieutenant"),
          (600, "Capitaine"), (850, "Commandant"), (1100, "Colonel"), (1400, "Général")]
