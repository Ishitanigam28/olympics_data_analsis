import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ---------------------------------------------------------
# INTERNAL: Safely Load CSV
# ---------------------------------------------------------
def load_csv_safe(path):
    if not os.path.exists(path):
        print(f"❌ File Not Found: {path}")
        return None
    try:
        df = pd.read_csv(path)
        print(f"✔ Loaded {path} | Shape = {df.shape}")
        return df
    except Exception as e:
        print(f"❌ ERROR reading {path}: {e}")
        return None


# ---------------------------------------------------------
# 1️⃣ MEDAL DISTRIBUTION BAR CHART
# ---------------------------------------------------------
def plot_medal_distribution(athlete_df):
    print("\n📊 Plotting Medal Distribution by Sport...")

    medal_sum = (
        athlete_df.groupby("sport")[["gold", "silver", "bronze"]]
        .sum()
        .sort_values("gold", ascending=False)
        .head(10)
    )

    medal_sum.plot(kind="bar", figsize=(12, 6))
    plt.title("Top 10 Sports by Medal Count")
    plt.xlabel("Sport")
    plt.ylabel("Medals")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------
# 2️⃣ GDP COMPARISON BAR CHART
# ---------------------------------------------------------
def plot_top_gdp_countries(countries_df):
    print("\n📊 Plotting Top GDP per Capita Countries...")

    top_gdp = countries_df.sort_values("gdp_per_capita", ascending=False).head(10)

    plt.figure(figsize=(10, 5))
    sns.barplot(x="country", y="gdp_per_capita", data=top_gdp)
    plt.xticks(rotation=45)
    plt.title("Top 10 Countries by GDP Per Capita")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------
# 3️⃣ ATHLETE AGE DISTRIBUTION
# ---------------------------------------------------------
def plot_athlete_age_distribution(athlete_df):
    print("\n📊 Plotting Athlete Age Distribution...")

    athlete_df["dob"] = pd.to_datetime(athlete_df["dob"], errors="coerce")
    athlete_df["age"] = (pd.Timestamp.today() - athlete_df["dob"]).dt.days // 365

    plt.figure(figsize=(10, 5))
    sns.histplot(athlete_df["age"].dropna(), bins=30, kde=True)
    plt.title("Athlete Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------
# 4️⃣ EVENT COUNT BY SPORT
# ---------------------------------------------------------
def plot_events_per_sport(events_df):
    print("\n📊 Plotting Events per Sport...")

    count_sport = (
        events_df["sport"]
        .value_counts()
        .sort_values(ascending=False)
        .head(15)
    )

    plt.figure(figsize=(12, 6))
    sns.barplot(x=count_sport.index, y=count_sport.values)
    plt.xticks(rotation=45)
    plt.title("Number of Events per Sport")
    plt.ylabel("Events Count")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------
# 5️⃣ GENDER PARTICIPATION
# ---------------------------------------------------------
def plot_gender_distribution(athlete_df):
    print("\n📊 Plotting Gender Participation...")

    gender = athlete_df["sex"].value_counts()

    plt.figure(figsize=(6, 6))
    plt.pie(
        gender.values,
        labels=gender.index,
        autopct="%1.1f%%",
        startangle=140
    )
    plt.title("Gender Distribution in Athletes")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------
# ⭐ MASTER FUNCTION — RUN ALL VISUALS
# ---------------------------------------------------------
def run_all_visuals(athlete_df, countries_df, events_df):
    print("\n==================== VISUALIZATION START ====================")

    plot_medal_distribution(athlete_df)
    plot_top_gdp_countries(countries_df)
    plot_athlete_age_distribution(athlete_df)
    plot_events_per_sport(events_df)
    plot_gender_distribution(athlete_df)

    print("\n==================== VISUALIZATION COMPLETE ===================")



# ---------------------------------------------------------
# RUN DIRECTLY (for testing)
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Loading CSVs...")

    athlete_df = load_csv_safe("data/clean/athlete_cleaned.csv")
    countries_df = load_csv_safe("data/clean/countries_cleaned.csv")
    events_df = load_csv_safe("data/clean/events_cleaned.csv")

    if athlete_df is not None and countries_df is not None and events_df is not None:
        run_all_visuals(athlete_df, countries_df, events_df)
    else:
        print("❌ Unable to load datasets for visualization.")