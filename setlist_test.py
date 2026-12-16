import json
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.setlist.fm/rest/1.0"
ENTETES = {
    "x-api-key": os.getenv("SETLISTFM_API_KEY"),
    "Accept": "application/json",  # sinon XML
}

artistes = ["Adriatique", "Worakls", "Ben Böhmer"]

for nom in artistes:
    # 1. Trouver l'artiste et son MBID
    r = requests.get(f"{URL}/search/artists",
                     headers=ENTETES,
                     params={"artistName": nom, "sort": "relevance"})
    r.raise_for_status()
    premier = r.json()["artist"][0]
    mbid = premier["mbid"]
    time.sleep(0.6)

    # 2. Première page de ses setlists
    r = requests.get(f"{URL}/artist/{mbid}/setlists",
                     headers=ENTETES, params={"p": 1})
    r.raise_for_status()
    donnees = r.json()
    time.sleep(0.6)

    print(nom, "→", premier["name"], "| mbid :", mbid)
    print("Nombre total de concerts :", donnees["total"])
    print()

# Structure complète d'une setlist (le dernier artiste)
print(json.dumps(donnees["setlist"][0], indent=2, ensure_ascii=False))