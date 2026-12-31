import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "recommends_movies.csv"

df = pd.read_csv(DATA_PATH)

df = df.drop(['Unnamed: 0'], axis=1, errors='ignore')

