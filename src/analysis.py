import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.load_data import load_athlete, load_countries, load_events


# ---------------------------
# 1. Summary Statistics
# ---------------------------

def summary_statistics(athlete_df, countries_df, events_df):
    print("\n===== DATA SUMMARY =====")

    print("\n🏃 Athlete Dataset Summary:")
    print(athlete_df.describe(include="all"))

    print("\n🌍 Countries Dataset Summary:")
    print(countries_df.describe(include="all"))

    print("\n🎯 Events Dataset Summary:")
    print(events_df.describe(include="all"))


# ---------------------------
# 2. Merge Athlete + Country
# ---------------------------

def merge_athlete_country(athlete_df, countries_df):
    """
    Merge athletes with country info based on nationality → code
    """
    print("\nMerging Athlete + Country Information...")

    merged_df = athlete_df.merge(
        countries_df,
        left_on="nationality",     # athlete column
        right_on="code",           # country column
        how="left"
    )

    print("✔ Merge completed. Shape:", merged_df.shape)
    return merged_df


# ---------------------------
# 3. Medal Analysis
# ---------------------------

def medals_by_country(athlete_df):
    print("\n===== TOTAL MEDALS BY COUNTRY =====")

    medal_summary = (
        athlete_df.groupby("nationality")[["gold", "silver", "bronze"]]
        .sum()
        .sort_values(by="gold", ascending=False)
    )

    print(medal_summary.head(15))
    return medal_summary


def plot_top_countries_medals(athlete_df):
    medal_summary = (
        athlete_df.groupby("nationality")[["gold", "silver", "bronze"]]
        .sum()
        .sort_values(by="gold", ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    medal_summary.plot(kind="bar")
    plt.title("Top 10 Countries by Total Medals")
    plt.xlabel("Country Code")
    plt.ylabel("Medals Count")
    plt.tight_layout()
    plt.show()


# ---------------------------
# 4. Events Analysis
# ---------------------------

def events_per_sport(events_df):
    print("\n===== EVENTS PER SPORT =====")

    count_df = events_df["sport"].value_counts()
    print(count_df)

    plt.figure(figsize=(10, 5))
    sns.barplot(x=count_df.index, y=count_df.values)
    plt.xticks(rotation=45)
    plt.title("Number of Events by Sport")
    plt.xlabel("Sport")
    plt.ylabel("Total Events")
    plt.tight_layout()
    plt.show()


# ---------------------------
# 5. Run Full Analysis
# ---------------------------

def run_full_analysis():
    athlete_df = load_athlete()
    countries_df = load_countries()
    events_df = load_events()

    # 1. Summary
    summary_statistics(athlete_df, countries_df, events_df)

    # 2. Merging Data
    merged_df = merge_athlete_country(athlete_df, countries_df)

    # 3. Medal Analysis
    medals_by_country(athlete_df)
    plot_top_countries_medals(athlete_df)

    # 4. Events Analysis
    events_per_sport(events_df)

    print("\n✨ FULL ANALYSIS COMPLETED SUCCESSFULLY ✨")


if __name__ == "__main__":
    run_full_analysis()