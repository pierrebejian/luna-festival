import os
import csv
import time
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("LASTFM_API_KEY")
URL = "https://ws.audioscrobbler.com/2.0/"
TAG = "melodic techno"

# 1. Liste des artistes du tag (100 par page)
noms = []
page = 1
nb_pages = 1
while page <= nb_pages:
    params = {"method": "tag.getTopArtists", "tag": TAG, "limit": 100, "page": page,
              "api_key": API_KEY, "format": "json"}
    data = requests.get(URL, params=params).json()
    nb_pages = int(data["topartists"]["@attr"]["totalPages"])
    for artiste in data["topartists"]["artist"]:
        noms.append(artiste["name"])
    print("page", page, "/", nb_pages)
    page = page + 1
    time.sleep(0.5)

print(len(noms), "artistes dans le tag")

# 2. Statistiques de chaque artiste
lignes = []
for rang, nom in enumerate(noms, start=1):
    params = {"method": "artist.getInfo", "artist": nom,
              "api_key": API_KEY, "format": "json"}
    data = requests.get(URL, params=params).json()
    if "error" in data:
        print(nom, "→ erreur")
    else:
        a = data["artist"]
        tags_brut = a.get("tags")
        if isinstance(tags_brut, dict):
            liste = tags_brut.get("tag", [])
            if isinstance(liste, dict):  # un seul tag → objet au lieu de liste
                liste = [liste]
        else:
            liste = []  # aucun tag
        tags = [t["name"] for t in liste]
        lignes.append({"rang_tag": rang, "nom": a["name"],
                       "auditeurs": int(a["stats"]["listeners"]),
                       "ecoutes": int(a["stats"]["playcount"]),
                       "tags": ";".join(tags)})
    if rang % 10 == 0:
        print(".", end="", flush=True)  # un point tous les 10 artistes
    if rang % 50 == 0:
        print("", rang, "/", len(noms))
    time.sleep(0.5)  # max 2 appels par seconde

# 3. Écriture du CSV
os.makedirs("data", exist_ok=True)
with open("data/collecte_tag.csv", "w", newline="", encoding="utf-8") as f:
    champs = ["rang_tag", "nom", "auditeurs", "ecoutes", "tags"]
    writer = csv.DictWriter(f, fieldnames=champs)
    writer.writeheader()
    writer.writerows(lignes)

print(len(lignes), "artistes enregistrés")