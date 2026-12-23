"""Download hourly pedestrian counts for Bahnhofstrasse, Zurich.

Source: Open Data Zürich, data by hystreet.com (CC BY).
https://data.stadt-zuerich.ch/dataset/hystreet_fussgaengerfrequenzen
"""


from pathlib import Path
import pandas as pd
import numpy as np
import requests

URL = (
    "https://data.stadt-zuerich.ch/dataset/hystreet_fussgaengerfrequenzen/download/hystreet_fussgaengerfrequenzen_seit2021.csv"
)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Path(): representa una ruta.
# __file__: identifica el archivo Python actual.
# .resolve(): obtiene su ruta absoluta.
# .parent: sube al directorio contenedor.
# /: añade otro componente a la ruta.

CSV_PATH = DATA_DIR / "hystreet_raw.csv"


##### ORDENAMOS EL SCRIPT ########

def download_csv():
    DATA_DIR.mkdir(exist_ok=True)
    response = requests.get(URL, timeout=120)
    response.raise_for_status()
    CSV_PATH.write_bytes(response.content)
    print("Guardado en", CSV_PATH)


def show_summary():
    df = pd.read_csv(CSV_PATH)
    print("Filas:", len(df), "Columnas:", len(df.columns))
    print(df.dtypes)


if __name__ == "__main__":
    download_csv()
    show_summary()