import os
import csv
import time
import requests

URL = "https://api.deezer.com/search/artist"

# Lecture des artistes déjà collectés sur Last.fm
artistes = []
with open("data/tetes_affiche.csv", encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        artistes.append(ligne)

lignes = []
for art in artistes:
    nom = art["nom_demande"]
    data = requests.get(URL, params={"q": nom}).json()
    if len(data["data"]) == 0:
        print(nom, "→ introuvable sur Deezer")
        continue
    d = data["data"][0]  # premier résultat
    identique = d["name"].lower() == nom.lower()
    lignes.append({"nom": nom, "nom_deezer": d["name"], "identique": identique,
                   "auditeurs_lastfm": int(art["auditeurs"]), "fans_deezer": d["nb_fan"]})
    print(nom, "|", d["name"], "|", art["auditeurs"], "|", d["nb_fan"], "|", identique)
    time.sleep(0.2)

# Écriture du CSV
os.makedirs("data", exist_ok=True)
with open("data/comparaison_deezer.csv", "w", newline="", encoding="utf-8") as f:
    champs = ["nom", "nom_deezer", "identique", "auditeurs_lastfm", "fans_deezer"]
    writer = csv.DictWriter(f, fieldnames=champs)
    writer.writeheader()
    writer.writerows(lignes)

print(len(lignes), "artistes enregistrés")