def advanced_queries(athlete_df, countries_df, events_df):
    print("✔ Average medals per sport:")
    print(athlete_df.groupby("sport")[["gold", "silver", "bronze"]].mean())

    print("✔ Athletes born after 2000:")
    print(athlete_df[athlete_df["dob"] > "2000-01-01"][["name", "dob"]].head())

    print("✔ Countries ranked by GDP per capita:")
    print(countries_df.sort_values(by="gdp_per_capita", ascending=False)[["code", "gdp_per_capita"]].head())

if __name__ == "__main__":
    import pandas as pd
    from src.load_data import load_athlete, load_countries, load_events
    athlete_df = load_athlete()
    countries_df = load_countries()
    events_df = load_events()
    advanced_queries(athlete_df, countries_df, events_df)