"""Agenda du comité : fichiers .ics (un par rendez-vous + agenda.ics complet) et liste HTML de l'accueil.

Utilisé par build_site.py ; peut aussi être lancé seul pour régénérer les fichiers d'agenda.
"""
import csv, html, importlib.util, io, os, re, unicodedata, urllib.parse, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = "https://glucksmann-ain.github.io"
PARIS = ZoneInfo("Europe/Paris")
JOURS = ["Lun.", "Mar.", "Mer.", "Jeu.", "Ven.", "Sam.", "Dim."]
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
# Lien du formulaire d'inscription ; {id} est remplacé par l'identifiant du rendez-vous. None = pas de bouton.
INSCRIPTION = "https://docs.google.com/forms/d/e/1FAIpQLScbOFkrZ2X6pKB0fBgw4TmC_8GqlzMnl5WjwIMIxzHIUNwxtA/viewform?usp=pp_url&entry.1520978998={id}"
# Actions proposées par les militants : formulaire « Proposer une action » et onglet « Publié » de son classeur
# (seulement les lignes au statut « publié », sans nom de famille ni téléphone), publié sur le web en CSV.
# None = pas encore en place (pas de bouton, pas de lecture).
PROPOSER = "https://docs.google.com/forms/d/e/1FAIpQLSfOMztw_Odw-VId3xr0hWK4m4oyTNH2B1p_-rEbeFe7Gsd85w/viewform"
PROPOSITIONS_CSV = (os.environ.get("PROPOSITIONS_CSV") or
    "https://docs.google.com/spreadsheets/d/e/2PACX-1vR6FbAFgh-QtfWlN3dIula2uuwjxs2hYy4ewIBETOYnEOtGRRRogyOkmMnBjMeTx3_BeH5idTATfDRL/pub?gid=1885783883&single=true&output=csv")
MOIS_LONGS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def _norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _slug(t):
    return _norm(t).replace(" ", "-")[:50].strip("-")


# Intitulé de colonne (début, sans accents) -> clé
COLONNES = [("type", "type"), ("titre", "titre"), ("date", "date"), ("heure de debut", "debut"), ("heure de fin", "fin"),
            ("commune", "commune"), ("lieu", "lieu"), ("circonscription", "circo"), ("description", "description"), ("prenom", "prenom")]


def _date(t):
    t = (t or "").strip()
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
    if m:
        return date(int(m[3]), int(m[2]), int(m[1]))
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", t)
    return date(int(m[1]), int(m[2]), int(m[3])) if m else None


def _heure(t):
    m = re.match(r"\s*(\d{1,2})[:h](\d{2})?", t or "")
    return f"{int(m[1]):02d}:{m[2] or '00'}" if m else None


def _hfr(h):
    hh, mm = h.split(":")
    return f"{int(hh)}h{mm if mm != '00' else ''}"


def proposition(ligne):
    """Une ligne de l'onglet « Publié » -> rendez-vous au format d'agenda.py (None si incomplète)."""
    v = {}
    for entete, val in ligne.items():
        n = _norm(entete)
        for debut, cle in COLONNES:
            if n.startswith(debut) and cle not in v:
                v[cle] = (val or "").strip(); break
    d, h1 = _date(v.get("date")), _heure(v.get("debut"))
    commune = v.get("commune", "")
    if not d or not h1 or not commune:
        return None
    h2 = _heure(v.get("fin"))
    if not h2 or h2 <= h1:
        h2 = f"{min(int(h1[:2]) + 2, 23):02d}:{h1[3:]}"
    titre = v.get("titre") or f"{v.get('type') or 'Action'} à {commune}"
    lieu = v.get("lieu", "")
    ou = f"{lieu}, {commune}" if lieu and _norm(commune) not in _norm(lieu) else (lieu or commune)
    detail = f"{_hfr(h1)} à {_hfr(h2)} · {ou}"
    if v.get("prenom"):
        detail += f" · avec {v['prenom']}"
    if v.get("description"):
        detail += f" · {v['description']}"
    return {"id": f"{d.isoformat()}-{_slug(titre)}", "titre": titre, "debut": f"{d.isoformat()}T{h1}",
            "fin": f"{d.isoformat()}T{h2}", "lieu": ou, "detail": detail, "inscription": True,
            "circo": v.get("circo", ""), "propose": True}


def propositions():
    if not PROPOSITIONS_CSV:
        return []
    try:
        with urllib.request.urlopen(PROPOSITIONS_CSV, timeout=20) as r:
            texte = r.read().decode("utf-8-sig")
    except Exception as err:  # hors ligne : on publie sans les propositions plutôt que d'échouer
        print("Propositions non lues :", err)
        return []
    return [e for e in map(proposition, csv.DictReader(io.StringIO(texte))) if e]


def evenements():
    spec = importlib.util.spec_from_file_location("agenda", HERE / "agenda.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    evs = list(mod.EVENEMENTS)
    ids = {e["id"] for e in evs}
    evs += [e for e in propositions() if e["id"] not in ids and not ids.add(e["id"])]
    return sorted(evs, key=lambda e: e.get("debut") or e["jour"])


def _local(s):
    return datetime.fromisoformat(s).replace(tzinfo=PARIS)


def _jour(e):
    return date.fromisoformat(e["jour"]) if "jour" in e else _local(e["debut"]).date()


def _fin_paris(e):
    """Fin de l'événement (heure de Paris), pour masquer côté navigateur les rendez-vous passés."""
    if "jour" in e:
        return datetime.combine(_jour(e) + timedelta(days=1), datetime.min.time(), PARIS)
    return _local(e["fin"])


def _esc(t):
    return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line):
    out, cur = [], b""
    for ch in line:
        c = ch.encode("utf-8")
        if len(cur) + len(c) > (75 if not out else 74):
            out.append(cur.decode("utf-8")); cur = b""
        cur += c
    out.append(cur.decode("utf-8"))
    return "\r\n ".join(out)


def _utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def vevent(e, stamp):
    desc = f"{e['detail']}\nComités de soutien Glucksmann 2027 de l’Ain : {SITE}"
    lines = ["BEGIN:VEVENT", f"UID:{e['id']}@glucksmann-ain.github.io", f"DTSTAMP:{stamp}"]
    if "jour" in e:
        d = _jour(e)
        lines += [f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{d + timedelta(days=1):%Y%m%d}"]
    else:
        lines += [f"DTSTART:{_utc(_local(e['debut']))}", f"DTEND:{_utc(_local(e['fin']))}"]
    lines += [f"SUMMARY:{_esc(e['titre'])}", f"LOCATION:{_esc(e['lieu'])}", f"DESCRIPTION:{_esc(desc)}", f"URL:{SITE}/", "END:VEVENT"]
    return lines


def calendrier(evs, nom):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Comite Glucksmann 2027 Ain//Agenda//FR", "CALSCALE:GREGORIAN",
             "METHOD:PUBLISH", f"X-WR-CALNAME:{_esc(nom)}", "X-WR-TIMEZONE:Europe/Paris"]
    for e in evs:
        lines += vevent(e, stamp)
    lines.append("END:VCALENDAR")
    return "\r\n".join(_fold(l) for l in lines) + "\r\n"


def google(e):
    if "jour" in e:
        d = _jour(e); dates = f"{d:%Y%m%d}/{d + timedelta(days=1):%Y%m%d}"
    else:
        dates = f"{_utc(_local(e['debut']))}/{_utc(_local(e['fin']))}"
    q = {"action": "TEMPLATE", "text": e["titre"], "dates": dates, "location": e["lieu"], "details": f"{e['detail']}\n{SITE}/"}
    return "https://calendar.google.com/calendar/render?" + urllib.parse.urlencode(q)


def ecrire_ics():
    evs = evenements()
    dossier = ROOT / "agenda"
    dossier.mkdir(exist_ok=True)
    for old in dossier.glob("*.ics"):
        old.unlink()
    for e in evs:
        (dossier / f"{e['id']}.ics").write_text(calendrier([e], e["titre"]), encoding="utf-8", newline="")
    (ROOT / "agenda.ics").write_text(calendrier(evs, "Comité Glucksmann 2027 · Ain"), encoding="utf-8", newline="")
    return evs


def liste_html():
    e_ = html.escape
    items = []
    for e in ecrire_ics():
        d = _jour(e)
        actions = ['<span class="lab">Ajouter à mon agenda :</span>',
                   f'<a class="act" href="agenda/{e["id"]}.ics">iPhone, Outlook</a>',
                   f'<a class="act" href="{e_(google(e))}" target="_blank" rel="noopener">Google</a>']
        if INSCRIPTION and e.get("inscription"):
            actions.insert(0, f'<a class="act ins" href="{e_(INSCRIPTION.format(id=urllib.parse.quote(f"{e['titre']} ({d.day} {MOIS_LONGS[d.month - 1]})")))}" target="_blank" rel="noopener">Je m’inscris</a>')
        items.append(f"""      <li class="ev" data-id="{e_(e['id'])}" data-debut="{e.get('debut') or e['jour']}" data-fin="{_fin_paris(e).isoformat()}">
        <div class="date"><span class="d">{JOURS[d.weekday()]}</span><span class="n">{d.day}</span><span class="m">{MOIS[d.month - 1]}</span></div>
        <div class="what"><p class="t">{e_(e['titre'])}</p><p class="s">{e_(e['detail'])}</p>
          <p class="acts">{''.join(actions)}</p></div>
      </li>""")
    return "\n".join(items)


if __name__ == "__main__":
    print(len(ecrire_ics()), "rendez-vous écrits dans agenda/ et agenda.ics")
