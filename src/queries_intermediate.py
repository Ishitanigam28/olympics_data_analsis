def intermediate_queries(df):
    print("Count athletes by sport:")
    print(df.groupby("sport").size().reset_index(name="athlete_count"))

    print("Total medals earned by each athlete:")
    df["total_medals"] = df["gold"] + df["silver"] + df["bronze"]
    print(df[["athlete_id", "name", "total_medals"]].sort_values(by="total_medals", ascending=False).head())

    print("Athletes with more than 5 total medals:")
    top_athletes = df[df["total_medals"] > 5]
    print(top_athletes[["name", "total_medals"]].sort_values(by="total_medals", ascending=False).head())

    print("Number of athletes per sex:")
    print(df["sex"].value_counts())

    print("Top 3 sports by average total medals:")
    sport_medals = df.groupby("sport")["total_medals"].mean().sort_values(ascending=False).head(3)
    print(sport_medals)

if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("data/clean/athlete_cleaned.csv")
    intermediate_queries(df)