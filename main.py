"""
Point d'entrée du projet : extrait les zip codes, puis récupère les données
de marché RentCast pour ces zip codes.
"""

import os
import subprocess
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()  # Charger les variables d'environnement depuis le fichier .env

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_STEPS = [
    PROJECT_ROOT / "src" / "data" / "fetch_geodata.py",
    PROJECT_ROOT / "src" / "data" / "fetch_propertiesdata.py",
]

print("=== Extraction des zip codes et récupération des données de rentcast ===")

if os.getenv("OVERWRITE_DATA", "False").lower() == "true":
    print("OVERWRITE_DATA est activé. Les données seront écrasées.")
    for step in DATA_STEPS:
        print(f"\n=== Exécution de {step.name} ===")
        # cwd = dossier du script, pour que ses chemins relatifs (Path(__file__)...) restent corrects
        result = subprocess.run([sys.executable, str(step)], cwd=step.parent)
        if result.returncode != 0:
            print(f"Erreur dans {step.name}, arrêt du pipeline.")
            sys.exit(1)
else:
    print("La réecriture des données est désactivée. Le chargement des données sera ignoré.")
    # Vérifie si les fichiers de sortie existent déjà (si raw n'a que .gitkeep, on considère que les données n'ont pas été générées)
    if not any((PROJECT_ROOT / "data" / "raw").glob("*.json")):
        print("Aucun fichier de données trouvé dans data/raw. Veuillez activer OVERWRITE_DATA pour générer les données.")
        sys.exit(1)

print("\n=== Données prêtes ===")
