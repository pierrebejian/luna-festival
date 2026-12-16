import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://ws.audioscrobbler.com/2.0/"

for nom in ["Adriatique", "Worakls", "Pisetzky"]:
    r = requests.get(URL, params={
        "method": "artist.getTopTracks",
        "artist": nom,
        "limit": 5,
        "api_key": os.getenv("LASTFM_API_KEY"),
        "format": "json",
    })
    morceaux = r.json()["toptracks"]["track"]
    time.sleep(0.5)

    print(nom)
    for m in morceaux:
        print("  ", m["playcount"], "écoutes |", m["listeners"], "auditeurs |", m["name"])
    print()