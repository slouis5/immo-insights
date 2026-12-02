"""
Récupère les ventes effectives (properties) RentCast pour tous les zip
codes d'une ville et les sauvegarde dans un fichier JSON.

"""

import json
import os
from datetime import date
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

START_DATE = os.getenv("START_DATE", "20230101")  # Format YYYYMMDD

DATERANGE = (date.today() - date(int(START_DATE[:4]), int(START_DATE[4:6]), int(START_DATE[6:8]))).days

API_KEY = os.getenv("RENTCAST_API_KEY")

# Racine du projet = deux niveaux au-dessus de ce fichier (src/data/ -> racine)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
ZIPCODES_FILE = PROJECT_ROOT / "data" / "external" / f"zip_codes.txt"
OUTPUT_FILE = PROJECT_ROOT / "data" / "raw" / f"properties_data.json"

# Charge les zip codes depuis le fichier (un zip code par ligne)
with open(ZIPCODES_FILE) as f:
    ZIPCODES = [line.strip() for line in f if line.strip()]


MAX_ZIPCODES = int(os.getenv("FREE_API_CALL_LIMIT", len(ZIPCODES)))  # Limite le nombre de zip codes à traiter pour respecter la limite d'appels API
ZIPCODES = ZIPCODES[:MAX_ZIPCODES]

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
results = {}

# verifie que START_DATE est bien au format YYYYMMDD
if len(START_DATE) != 8 or not START_DATE.isdigit():
    raise ValueError("START_DATE doit être au format YYYYMMDD, par exemple 20230101")


# 2. Boucle sur les zip codes et appelle l'API (limit=500 pour maximiser chaque requête)
for zipcode in ZIPCODES:
    print(f"Requête pour {zipcode}...")
    response = requests.get(
        "https://api.rentcast.io/v1/properties",
        headers={"X-Api-Key": API_KEY},
        params={"zipCode": zipcode, "limit": 500, "saleDateRange": DATERANGE},
    )
    
    if response.status_code == 200:
        properties = response.json()

        for property in properties:
            # Remove personal and identifying information
            property.pop("owner", None)
            property.pop("ownerOccupied", None)
            property.pop("assessorID", None)
            property.pop("legalDescription", None)

        results[zipcode] = properties

# 3. Sauvegarde tout dans un fichier JSON (compact)
with open(OUTPUT_FILE, "w") as f:
    json.dump(results, f)

print(f"Terminé. Données sauvegardées dans {OUTPUT_FILE}")
