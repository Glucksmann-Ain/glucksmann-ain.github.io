"""Rendez-vous du comité, dans l'ordre chronologique.

id : identifiant (sert au nom du fichier agenda/<id>.ics)
debut / fin : "AAAA-MM-JJTHH:MM", heure de Paris ; ou "jour": "AAAA-MM-JJ" pour un événement sur toute la journée
lieu : adresse mise dans le fichier d'agenda ; detail : ligne affichée sous le titre sur le site
inscription : True si le bouton « Je m'inscris » doit apparaître (quand le formulaire existe)
"""

EVENEMENTS = [
    {
        "id": "2026-12-19-tractage-gex",
        "titre": "Tractage au marché de Gex",
        "debut": "2026-12-19T10:30", "fin": "2026-12-19T12:30",
        "lieu": "Marché de Gex, 01170 Gex",
        "detail": "10h30 à 12h30 · Marché de Gex",
        "inscription": True,
    },
    {
        "id": "2026-12-20-tractage-thoiry",
        "titre": "Tractage au marché de Thoiry",
        "debut": "2026-12-20T10:30", "fin": "2026-12-20T12:30",
        "lieu": "Marché de Thoiry, rue Briand Stresemann, 01710 Thoiry",
        "detail": "10h30 à 12h30 · Marché de Thoiry · avec Martine",
        "inscription": True,
    },
    {
        "id": "2026-12-26-tractage-belley",
        "titre": "Tractage au marché de Belley",
        "debut": "2026-12-26T10:30", "fin": "2026-12-26T12:30",
        "lieu": "Marché de Belley, 01300 Belley",
        "detail": "10h30 à 12h30 · Marché de Belley · avec Claude",
        "inscription": True,
    },
    {
        "id": "2027-01-07-meeting-annemasse",
        "titre": "Meeting de campagne à Annemasse",
        "debut": "2027-01-07T19:00", "fin": "2027-01-07T21:00",
        "lieu": "Espace Martin Luther King, rue du Docteur Francis Baud, 74100 Annemasse",
        "detail": "19h · Espace Martin Luther King, Annemasse · avec Pierre Jouvet et Fanny Lacroix · covoiturage possible depuis l’Ain, à préciser à l’inscription",
        "inscription": True,
    },
    {
        "id": "2027-01-09-tractage-ferney-voltaire",
        "titre": "Tractage au marché de Ferney-Voltaire",
        "debut": "2027-01-09T10:30", "fin": "2027-01-09T12:30",
        "lieu": "Marché de Ferney-Voltaire, 01210 Ferney-Voltaire",
        "detail": "10h30 à 12h30 · Marché de Ferney-Voltaire · avec Sylvie · appel à volontaires pour former des équipes de 3 à 4 personnes",
        "inscription": True,
    },
    {
        "id": "2027-01-10-tractage-divonne",
        "titre": "Tractage au marché de Divonne-les-Bains",
        "debut": "2027-01-10T10:30", "fin": "2027-01-10T12:30",
        "lieu": "Marché de Divonne-les-Bains, 01220 Divonne-les-Bains",
        "detail": "10h30 à 12h30 · Marché de Divonne-les-Bains · avec Sylvie · appel à volontaires pour former des équipes de 3 à 4 personnes",
        "inscription": True,
    },
    {
        "id": "2027-01-13-au-coin-du-feu-ia",
        "titre": "Au coin du feu : l’IA, faut-il lutter contre ou faire avec ?",
        "debut": "2027-01-13T19:30", "fin": "2027-01-13T22:00",
        "lieu": "Valserhône (adresse sur demande au 06 52 61 57 46)",
        "detail": "19h30 · Valserhône · adresse sur demande au 06 52 61 57 46",
        "inscription": True,
    },
    {
        "id": "2027-01-14-reunion-campagne",
        "titre": "Réunion de campagne",
        "debut": "2027-01-14T19:00", "fin": "2027-01-14T21:30",
        "lieu": "Salle Jean Monnet, Saint-Genis-Pouilly",
        "detail": "19h · Salle Jean Monnet, Saint-Genis-Pouilly · militants et sympathisants · buffet canadien",
        "inscription": True,
    },
    {
        "id": "2027-01-31-meeting-toulouse",
        "titre": "Grand meeting populaire à Toulouse",
        "jour": "2027-01-31",
        "lieu": "Toulouse",
        "detail": "Covoiturage possible depuis l’Ain : signalez-vous sur le groupe WhatsApp",
        "inscription": True,
    },
]
