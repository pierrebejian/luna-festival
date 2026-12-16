import time
from collections import Counter

import requests

URL = "https://musicbrainz.org/ws/2/artist"
# MusicBrainz exige un User-Agent qui identifie l'application
ENTETES = {"User-Agent": "LunaFestival/0.1 (pierre.bejian@gmail.com)"}

artistes = {
    "Adriatique": "252bc5e8-d8e7-4f79-af85-cb7546793405",
    "Worakls": "272deaa4-4699-46ee-abe8-c63f495142d7",
    "Ben Böhmer": "e4f12dfc-1ee7-4250-8e24-549b6d46676d",
}

for nom, mbid in artistes.items():
    for essai in range(3):
        r = requests.get(f"{URL}/{mbid}", headers=ENTETES,
                         params={"inc": "artist-rels+recording-rels+tags+genres",
                                 "fmt": "json"})
        if r.status_code != 503:
            break
        time.sleep(3)  # serveur occupé : on attend puis on réessaie
    r.raise_for_status()
    a = r.json()
    time.sleep(1.1)  # 1 requête par seconde maximum

    print(nom, "|", a.get("type"), "|", a.get("country"),
          "| début :", a["life-span"].get("begin"))
    print("  genres :", [g["name"] for g in a.get("genres", [])])
    types = Counter(rel["type"] for rel in a.get("relations", []))
    print("  relations :", dict(types))
    print()