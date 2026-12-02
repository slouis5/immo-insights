"""
Extrait les zip codes du fichier geodata.geojson et les sauvegarde dans data/external/san_francisco_zipcodes.txt
Le fichier geodata.geojson contient les données géographiques de la ville souhaitée.

"""

import json
from pathlib import Path

# Racine du projet = deux niveaux au-dessus de ce fichier (src/data/ -> racine)
PROJECT_ROOT = Path(__file__).resolve().parents[2]

GEOJSON_PATH = PROJECT_ROOT / "data" / "external" / "geodata.geojson"
OUTPUT_FILE = PROJECT_ROOT / "data" / "external" / "zip_codes.txt"


try:
    with open(GEOJSON_PATH) as f:
        geojson_data = json.load(f)

    # Affiche les propriétés disponibles sur la première entité (pour vérifier les noms de champs)
    print("Champs disponibles :", list(geojson_data["features"][0]["properties"].keys()))

    zipcodes = set()
    for feature in geojson_data["features"]:
        props = feature["properties"]
        zipcode = str(props.get("zip") or props.get("ZIP") or props.get("zipcode") or "")
        if zipcode:
            zipcodes.add(zipcode)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w") as f:
        for z in sorted(zipcodes):
            f.write(z + "\n")

    print(f"{len(zipcodes)} zip codes sauvegardés dans {OUTPUT_FILE}")
except Exception as e:
    print(f"Erreur lors de l'extraction des zip codes : {e}")