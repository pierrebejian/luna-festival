import time
from collections import Counter

import requests

URL = "https://musicbrainz.org/ws/2/artist"
ENTETES = {"User-Agent": "LunaFestival/0.1 (pierre.bejian@gmail.com)"}


def appeler(url, params):
    # 3 essais si le serveur est occupé (503)
    for essai in range(3):
        r = requests.get(url, headers=ENTETES, params=params)
        time.sleep(1.1)
        if r.status_code != 503:
            break
        time.sleep(3)
    r.raise_for_status()
    return r.json()


for nom in ["Mossano", "Pisetzky", "Ben Weber"]:
    # 1. Recherche par nom
    res = appeler(URL, {"query": f'artist:"{nom}"', "fmt": "json"})
    print(nom, "| résultats :", res["count"])
    if res["count"] == 0:
        print()
        continue
    premier = res["artists"][0]
    print("  1er :", premier["name"], "| score :", premier["score"],
          "|", premier.get("disambiguation", ""))

    # 2. Fiche complète du premier résultat
    a = appeler(f"{URL}/{premier['id']}",
                {"inc": "artist-rels+recording-rels+tags+genres", "fmt": "json"})
    print("  ", a.get("type"), "|", a.get("country"),
          "| début :", a.get("life-span", {}).get("begin"))
    print("   genres :", [g["name"] for g in a.get("genres", [])])
    print("   relations :", dict(Counter(rel["type"] for rel in a.get("relations", []))))
    print()