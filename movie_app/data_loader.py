import pandas as pd
from pathlib import Path

def load_movies():
    # Get project root directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Build absolute path to CSV
    data_path = BASE_DIR / "data" / "movies.csv"

    df = pd.read_csv(data_path)

    # Clean and prepare features
    df["genres"] = df["genres"].replace("(no genres listed)", "", regex=True)
    df["combined_features"] = df["title"] + " " + df["genres"]

    return df
