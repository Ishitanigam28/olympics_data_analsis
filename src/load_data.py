import pandas as pd

CLEAN_PATH = "data/clean/"

def load_athlete():
    df = pd.read_csv(f"{CLEAN_PATH}athlete_cleaned.csv")
    print(f"✔ athlete_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_countries():
    df = pd.read_csv(f"{CLEAN_PATH}countries_cleaned.csv")
    print(f"✔ countries_cleaned.csv loaded! Shape: {df.shape}")
    return df

def load_events():
    df = pd.read_csv(f"{CLEAN_PATH}events_cleaned.csv")
    print(f"✔ events_cleaned.csv loaded! Shape: {df.shape}")
    return df

if __name__ == "__main__":
    athlete_df = load_athlete()
    countries_df = load_countries()
    events_df = load_events()

    print("\nALL CLEANED FILES LOADED SUCCESSFULLY!")