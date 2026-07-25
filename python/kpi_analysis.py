from __future__ import annotations

import pandas as pd

from project_utils import get_project_root


def load_cleaned_data() -> pd.DataFrame:
    """Load the merged analysis table from the data folder."""
    path = get_project_root() / "data" / "analysis_table.csv"
    if not path.exists():
        raise FileNotFoundError("Cleaned analysis table not found. Run data_cleaning.py first.")
    return pd.read_csv(path, encoding="utf-8")


def calculate_total_tracks(df: pd.DataFrame) -> int:
    """Return the total number of tracks."""
    return int(df.shape[0])


def calculate_average_track_popularity(df: pd.DataFrame) -> float:
    """Return the average track popularity."""
    return round(float(df["track_popularity"].mean()), 2)


def calculate_average_duration_minutes(df: pd.DataFrame) -> float:
    """Return the average track duration in minutes."""
    return round(float(df["duration_ms"].mean() / 60000), 2)


def calculate_explicit_share(df: pd.DataFrame) -> float:
    """Return the share of explicit tracks."""
    return round(float(df["explicit"].mean() * 100), 2)


def calculate_average_energy(df: pd.DataFrame) -> float:
    """Return the average energy score."""
    return round(float(df["energy"].mean()), 2)


def calculate_average_danceability(df: pd.DataFrame) -> float:
    """Return the average danceability score."""
    return round(float(df["danceability"].mean()), 2)


def calculate_top_artist(df: pd.DataFrame) -> str:
    """Return the most frequent artist in the dataset."""
    artist_counts = df["artists"].value_counts()
    return f"{artist_counts.idxmax()} ({int(artist_counts.iloc[0])} tracks)"


def calculate_top_release_year(df: pd.DataFrame) -> str:
    """Return the most common release year."""
    df = df.copy()
    df["release_year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year.fillna(0).astype(int)
    year_counts = df["release_year"].value_counts()
    return f"{int(year_counts.idxmax())} ({int(year_counts.iloc[0])} tracks)"


def calculate_popularity_correlation(df: pd.DataFrame) -> float:
    """Return the correlation between track popularity and energy."""
    return round(float(df["track_popularity"].corr(df["energy"])), 2)


def calculate_loudness_mean(df: pd.DataFrame) -> float:
    """Return the mean loudness score."""
    return round(float(df["loudness"].mean()), 2)


def calculate_tempo_mean(df: pd.DataFrame) -> float:
    """Return the mean tempo score."""
    return round(float(df["tempo"].mean()), 2)


def calculate_speechiness_mean(df: pd.DataFrame) -> float:
    """Return the mean speechiness score."""
    return round(float(df["speechiness"].mean()), 2)


def build_kpi_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Build a dataframe containing all KPI values."""
    summary_rows = [
        {"kpi_name": "total_tracks", "kpi_value": calculate_total_tracks(df), "unit": "tracks"},
        {"kpi_name": "average_track_popularity", "kpi_value": calculate_average_track_popularity(df), "unit": "score"},
        {"kpi_name": "average_duration_minutes", "kpi_value": calculate_average_duration_minutes(df), "unit": "minutes"},
        {"kpi_name": "explicit_share", "kpi_value": calculate_explicit_share(df), "unit": "%"},
        {"kpi_name": "average_energy", "kpi_value": calculate_average_energy(df), "unit": "score"},
        {"kpi_name": "average_danceability", "kpi_value": calculate_average_danceability(df), "unit": "score"},
        {"kpi_name": "top_artist", "kpi_value": calculate_top_artist(df), "unit": "artist"},
        {"kpi_name": "top_release_year", "kpi_value": calculate_top_release_year(df), "unit": "year"},
        {"kpi_name": "popularity_energy_correlation", "kpi_value": calculate_popularity_correlation(df), "unit": "correlation"},
        {"kpi_name": "average_loudness", "kpi_value": calculate_loudness_mean(df), "unit": "db"},
        {"kpi_name": "average_tempo", "kpi_value": calculate_tempo_mean(df), "unit": "bpm"},
        {"kpi_name": "average_speechiness", "kpi_value": calculate_speechiness_mean(df), "unit": "score"},
    ]
    return pd.DataFrame(summary_rows)


def save_kpi_summary(summary_df: pd.DataFrame) -> None:
    """Save KPI results to the data directory."""
    output_path = get_project_root() / "data" / "kpi_summary.csv"
    summary_df.to_csv(output_path, index=False, encoding="utf-8")


def main() -> None:
    """Generate KPI summaries for the cleaned data."""
    df = load_cleaned_data()
    summary_df = build_kpi_summary(df)
    save_kpi_summary(summary_df)
    print("KPI summary saved")


if __name__ == "__main__":
    main()
