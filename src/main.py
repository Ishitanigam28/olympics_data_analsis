from src.load_data import load_athlete, load_countries, load_events
from src.queries_basic import basic_queries
from src.queries_intermediate import intermediate_queries
from src.queries_advanced import advanced_queries


def main():
    # Load data
    athlete_df = load_athlete()
    countries_df = load_countries()
    events_df = load_events()

    print("\nRunning Basic Queries...")
    basic_queries(athlete_df)

    print("\nRunning Intermediate Queries...")
    intermediate_queries(athlete_df)

    print("\nRunning Advanced Queries...")
    advanced_queries(athlete_df, countries_df, events_df)


if __name__ == "__main__":
    main()