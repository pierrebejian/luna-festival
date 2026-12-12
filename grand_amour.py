import os
import csv
import time
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("LASTFM_API_KEY")
URL = "https://ws.audioscrobbler.com/2.0/"

artistes = [
    "Kavinsky", "Maceo Plex", "Agoria", "Étienne de Crécy", "Oxia", "Popof", "Space 92",
    "Hypaton", "Ares Carter", "Chicks Luv Us", "Leo CR", "Mark Hoffen",
    "Worakls", "Kas:st", "Aaron Hibell", "Charles B", "Ness Toria", "Olischer", "Carlala",
    "Stephan Bodzin",
]

lignes = []
for nom in artistes:
    params = {"method": "artist.getInfo", "artist": nom, "autocorrect": 1,
              "api_key": API_KEY, "format": "json"}
    data = requests.get(URL, params=params).json()
    if "error" in data:
        print(nom, "→ introuvable")
    else:
        a = data["artist"]
        auditeurs = int(a["stats"]["listeners"])
        ecoutes = int(a["stats"]["playcount"])
        lignes.append({"nom_demande": nom, "nom_lastfm": a["name"],
                       "auditeurs": auditeurs, "ecoutes": ecoutes})
        print(nom, "→ OK")
    time.sleep(0.5)  # max 2 appels par seconde

# écriture du CSV
os.makedirs("data", exist_ok=True)
with open("data/grand_amour.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["nom_demande", "nom_lastfm", "auditeurs", "ecoutes"])
    writer.writeheader()
    writer.writerows(lignes)

print(len(lignes), "artistes enregistrés")