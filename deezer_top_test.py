import time

import requests

URL = "https://api.deezer.com"

for nom in ["Adriatique", "Worakls", "Pisetzky"]:
    # 1. Identifiant Deezer de l'artiste
    r = requests.get(f"{URL}/search/artist", params={"q": nom})
    artiste = r.json()["data"][0]
    time.sleep(0.2)

    # 2. Ses 5 meilleurs morceaux
    r = requests.get(f"{URL}/artist/{artiste['id']}/top", params={"limit": 5})
    morceaux = r.json()["data"]
    time.sleep(0.2)

    print(nom, "→", artiste["name"], "| fans :", artiste["nb_fan"])
    for m in morceaux:
        credits = [c["name"] for c in m.get("contributors", [])]
        print("  ", m["rank"], "|", m["title"], "|", credits)
    print()