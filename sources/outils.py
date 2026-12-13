"""Boîte à outils : documents et visuels à télécharger et partager.

Chaque outil : fichier (dans le dossier outils/), apercu (image dans outils/), titre, description, format.
"jusqu_au" (AAAA-MM-JJ, facultatif) : l'outil se masque tout seul après cette date (visuel d'un rendez-vous passé).
"""

RUBRIQUES = [
    {
        "titre": "Les documents de la campagne",
        "intro": "Les documents officiels de la campagne de Raphaël Glucksmann, à imprimer ou à envoyer.",
        "outils": [
            {"fichier": "tract-france-libre.pdf", "apercu": "apercu-tract-france-libre.jpg",
             "titre": "Tract « France Libre »", "description": "Le tract de la campagne, recto verso.", "format": "PDF · 2 pages"},
            {"fichier": "livret-revolution-ecologique.pdf", "apercu": "apercu-livret-revolution-ecologique.jpg",
             "titre": "Livret « Révolution écologique »", "description": "Le programme pour l’écologie, l’énergie, les transports et l’industrie.", "format": "PDF · 24 pages"},
            {"fichier": "discours-6-decembre-2026.pdf", "apercu": "apercu-discours-6-decembre-2026.jpg",
             "titre": "Discours du 6 décembre 2026", "description": "Le discours de Raphaël Glucksmann au grand meeting de Paris.", "format": "PDF · 18 pages"},
        ],
    },
    {
        "titre": "Pour tracter",
        "intro": "Les fiches du comité pour répondre aux questions sur le terrain.",
        "outils": [
            {"fichier": "fiche-questions-frontaliers.pdf", "apercu": "apercu-fiche-questions-frontaliers.jpg",
             "titre": "Fiche « Questions des frontaliers »", "description": "Les réponses aux questions qu’on nous pose le plus au marché et aux portes.", "format": "PDF · 1 page A4"},
        ],
    },
    {
        "titre": "Les visuels du comité",
        "intro": "À partager sur WhatsApp, Facebook ou Instagram.",
        "outils": [
            {"fichier": "visuel-tractage-gex-19-decembre.png", "apercu": "apercu-visuel-tractage-gex-19-decembre.jpg",
             "titre": "Tractage au marché de Gex, 19 décembre", "description": "Visuel de l’appel au tractage.", "format": "Image · 1080 × 1350", "jusqu_au": "2026-12-19"},
            {"fichier": "visuel-au-coin-du-feu-13-janvier.png", "apercu": "apercu-visuel-au-coin-du-feu-13-janvier.jpg",
             "titre": "Au coin du feu, 13 janvier", "description": "Visuel de la soirée débat sur l’IA.", "format": "Image · 1080 × 1350", "jusqu_au": "2027-01-13"},
            {"fichier": "visuel-reunion-14-janvier.png", "apercu": "apercu-visuel-reunion-14-janvier.jpg",
             "titre": "Réunion de campagne, 14 janvier", "description": "Visuel de la réunion des militants et sympathisants.", "format": "Image · 1080 × 1350", "jusqu_au": "2027-01-14"},
            {"fichier": "qr-groupe-whatsapp.png", "apercu": "qr-groupe-whatsapp.png",
             "titre": "QR code du groupe WhatsApp", "description": "À imprimer ou à ajouter sur vos documents : il mène directement au groupe du comité.", "format": "Image"},
        ],
    },
]
