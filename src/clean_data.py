import pandas as pd
import os

RAW_PATH = "data/raw/"
CLEAN_PATH = "data/clean/"

# Ensure cleaned folder exists
os.makedirs(CLEAN_PATH, exist_ok=True)

def clean_csv(filename, output_filename):
    try:
        # Try UTF-8 first
        df = pd.read_csv(f"{RAW_PATH}{filename}", encoding="utf-8")
    except UnicodeDecodeError:
        print(f"⚠ UTF-8 decoding failed for {filename}, trying latin1...")
        df = pd.read_csv(f"{RAW_PATH}{filename}", encoding="latin1")

    # Drop duplicates and missing values
    df = df.dropna().drop_duplicates()

    # Save cleaned file
    df.to_csv(f"{CLEAN_PATH}{output_filename}", index=False)
    print(f"✔ {output_filename} cleaned and saved! Shape: {df.shape}")

if __name__ == "__main__":
    clean_csv("athlete.csv", "athlete_cleaned.csv")
    clean_csv("countries.csv", "countries_cleaned.csv")
    clean_csv("events.csv", "events_cleaned.csv")

    print("\nALL FILES CLEANED SUCCESSFULLY!")