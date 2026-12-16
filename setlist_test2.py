import csv
import os
import random
import time

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.setlist.fm/rest/1.0"
ENTETES = {
    "x-api-key": os.getenv("SETLISTFM_API_KEY"),
    "Accept": "application/json",
}


def chercher_mbid(nom):
    r = requests.get(f"{URL}/search/artists", headers=ENTETES,
                     params={"artistName": nom, "sort": "relevance"})
    time.sleep(0.6)
    if r.status_code == 404:  # aucun artiste trouvé
        return None, None
    r.raise_for_status()
    premier = r.json()["artist"][0]
    return premier["mbid"], premier["name"]


def page_setlists(mbid):
    r = requests.get(f"{URL}/artist/{mbid}/setlists", headers=ENTETES,
                     params={"p": 1})
    time.sleep(0.6)
    if r.status_code == 404:  # aucun concert
        return {"total": 0, "setlist": []}
    r.raise_for_status()
    return r.json()


# 1. Trois confidentiels au hasard (1 000 à 10 000 auditeurs)
with open("data/collecte_tag.csv", encoding="utf-8") as f:
    lignes = list(csv.DictReader(f))

confidentiels = [l["nom"] for l in lignes if 1000 <= int(l["auditeurs"]) <= 10000]
random.seed(1)
echantillon = random.sample(confidentiels, 3)

for nom in echantillon:
    mbid, nom_setlist = chercher_mbid(nom)
    if mbid is None:
        print(nom, "→ introuvable sur setlist.fm")
        continue
    total = page_setlists(mbid)["total"]
    print(nom, "→", nom_setlist, "| concerts :", total)

# 2. Les lieux d'une page d'Adriatique : festivals reconnaissables ?
print()
donnees = page_setlists("252bc5e8-d8e7-4f79-af85-cb7546793405")
for s in donnees["setlist"]:
    v = s["venue"]
    print(s["eventDate"], "|", v["name"], "|", v["city"]["name"], "|",
          v["city"]["country"]["name"], "|", s.get("tour", {}).get("name", ""))