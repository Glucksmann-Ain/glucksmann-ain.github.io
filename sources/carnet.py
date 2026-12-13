"""Billets du carnet de campagne, du plus récent au plus ancien.

Chaque billet : slug (identifiant dans l'adresse), date (AAAA-MM-JJ), titre, lieu, auteur,
photos (fichiers dans le dossier carnet/, avec texte alternatif), corps (liste de paragraphes,
liens <a> autorisés). Un billet avec "brouillon": True n'est pas publié.
"""

BILLETS = [
    {
        "slug": "meeting-6-decembre",
        "date": "2026-12-06",
        "titre": "Ce que je retiens du meeting du 6 décembre",
        "lieu": "Paris Event Center, La Villette (Paris)",
        "auteur": "Aurélien Monchambert",
        "photos": [
            {"fichier": "meeting-6-decembre-salle.jpg",
             "alt": "La salle comble pendant le discours, drapeaux levés, Raphaël Glucksmann sur l’écran géant",
             "legende": "Pendant le discours. Photo : Aurélien Monchambert"},
            {"fichier": "meeting-6-decembre-avant.jpg",
             "alt": "Le Paris Event Center se remplit avant le meeting, sous l’écran annonçant le grand meeting du 6 décembre",
             "legende": "Avant le début, la salle se remplit. Photo : Aurélien Monchambert"},
        ],
        "brouillon": False,
        "corps": [
            "Dimanche 6 décembre, j’étais au meeting de Raphaël Glucksmann. Salle blindée, des gens à fond, et des drapeaux partout : français, européens, ukrainiens, ceux de Place Publique, du PS, de GRS, et même quelques drapeaux écolos. On sentait une vraie envie de se rassembler et d’avancer. Franchement, ça fait du bien.",
            "Avant lui, plusieurs voix ont pris la parole. Gros coup de cœur pour Aurore Lalucq, comme d’habitude. Elle a parlé de cyberattaques et de chiffrement. Pas le sujet le plus festif pour un meeting, je vous l’accorde, mais l’intelligence artificielle, c’est maintenant, et nous avons besoin de dirigeants qui comprennent ces sujets et qui veulent un numérique européen souverain. Karim Bouamrane, avec l’énergie qu’on lui connaît, a rappelé que la gauche est présente depuis longtemps dans les quartiers, auprès de la jeunesse et pour la démocratie, et qu’elle n’a plus à avoir honte de le dire. Yannick Jadot, la force tranquille, a insisté sur l’Europe : sans Europe forte, pas d’écologie, et pas de puissance non plus.",
            "Puis Raphaël Glucksmann a fait sa première annonce : « Sitôt élu président, j’instaurerai la proportionnelle. Avant toute nouvelle élection législative. » Une Assemblée qui ressemble enfin à ce que les gens votent, où chaque voix compte. Démocratiquement, c’est exactement ce qu’il faut.",
            "Il a ensuite développé trois grandes idées. La première, l’indépendance industrielle et énergétique : financer l’industrie, obliger l’Europe à acheter européen, faire respecter nos normes aux produits importés. Dans l’Ain, qui compte parmi les départements les plus industriels de France, cela parle directement à nos entreprises et à leurs salariés.",
            "La deuxième, une Europe beaucoup plus unie, capable de protéger notre industrie, notre numérique et notre sécurité. Il est resté réaliste : « Si ce n’est pas à 27, nous le ferons à 20, ou à 15, ou à 10. Comme nous avons fait l’euro. » Ici, à la frontière, nous savons ce que l’Europe change dans une vie : plus de 20 000 habitants de l’Ain la traversent chaque jour pour aller travailler à Genève.",
            "La troisième est pour moi l’idée la plus neuve de la campagne : le combat contre le capitalisme algorithmique, celui des grandes plateformes qui captent notre attention, nos données et jusqu’à notre sommeil. Ça sonne compliqué. En vrai, c’est fondamental, et j’ai tenté de l’expliquer dans <a href=\"https://x.com/AMonchambert/status/2129640029362491557\" target=\"_blank\" rel=\"noopener\">une courte vidéo</a>. Je pense que c’est une idée fondatrice pour la gauche du XXIe siècle.",
            "Et puis il y a le slogan, « La France libre ». Simple et fort, il permet de reparler de souveraineté et de liberté, et de reprendre des symboles qui appartiennent à tout le monde.",
            "En sortant, une phrase m’est restée : « Il nous reste 133 jours pour la faire gagner. » C’est maintenant que ça se joue, et ça se joue aussi chez nous, dans le Pays de Gex et le Pays bellegardien. Si vous voulez donner un coup de main, même une heure, rejoignez le groupe WhatsApp du comité ou venez à notre réunion de campagne du 14 janvier à Saint-Genis-Pouilly.",
        ],
    },
]
