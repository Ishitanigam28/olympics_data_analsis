def basic_queries(df):
    print("✔ Athletes by nationality (IND):")
    print(df[df["nationality"] == "IND"][["name", "sport"]].head())

    print("Athletes sorted by gold medals:")
    print(df.sort_values(by="gold", ascending=False)[["name", "gold"]].head())

    print("Top 5 athletes with at least one gold medal:")
    print(df[df["gold"] > 0][["name", "gold"]].head())

    print("Number of athletes by sex:")
    print(df["sex"].value_counts())

    print("Unique sports in dataset:")
    print(df["sport"].unique())

if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("data/clean/athlete_cleaned.csv")
    basic_queries(df)