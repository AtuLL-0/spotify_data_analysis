from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

import pandas as pd

from project_utils import get_project_root, load_artist_metadata


def to_snake_case(column_name: str) -> str:
    """Convert a column name to snake_case."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", str(column_name).strip())
    cleaned = re.sub(r"(?<!^)(?=[A-Z])", "_", cleaned).lower()
    return cleaned.strip("_")


def normalize_text_series(series: pd.Series) -> pd.Series:
    """Trim whitespace and remove accents from text values."""
    normalized = series.astype("string").str.strip()
    normalized = normalized.apply(
        lambda value: unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode("ascii")
        if isinstance(value, str)
        else value
    )
    return normalized.fillna("unknown")


def clean_artists(artists: pd.DataFrame) -> pd.DataFrame:
    """Clean the artists dataset."""
    cleaned = artists.copy()
    cleaned.columns = [to_snake_case(column) for column in cleaned.columns]

    for column in ["name", "genres"]:
        if column in cleaned.columns:
            cleaned[column] = normalize_text_series(cleaned[column])

    cleaned["followers"] = pd.to_numeric(cleaned["followers"], errors="coerce")
    cleaned["popularity"] = pd.to_numeric(cleaned["popularity"], errors="coerce")
    cleaned["followers"] = cleaned["followers"].fillna(cleaned["followers"].median())
    cleaned["popularity"] = cleaned["popularity"].fillna(cleaned["popularity"].median())
    cleaned["name"] = cleaned["name"].fillna("unknown")
    cleaned["genres"] = cleaned["genres"].fillna("[]")
    cleaned = cleaned.drop_duplicates(ignore_index=True)
    return cleaned


def clean_tracks(tracks: pd.DataFrame) -> pd.DataFrame:
    """Clean the tracks dataset."""
    cleaned = tracks.copy()
    cleaned.columns = [to_snake_case(column) for column in cleaned.columns]

    for column in ["name", "artists", "id_artists", "release_date"]:
        if column in cleaned.columns:
            cleaned[column] = normalize_text_series(cleaned[column])

    numeric_columns = [
        "popularity",
        "duration_ms",
        "explicit",
        "danceability",
        "energy",
        "key",
        "loudness",
        "mode",
        "speechiness",
        "acousticness",
        "instrumentalness",
        "liveness",
        "valence",
        "tempo",
        "time_signature",
    ]
    for column in numeric_columns:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    for column in numeric_columns:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].fillna(cleaned[column].median())

    cleaned["name"] = cleaned["name"].fillna("unknown")
    cleaned["release_date"] = cleaned["release_date"].fillna("unknown")
    cleaned = cleaned.drop_duplicates(ignore_index=True)
    return cleaned


def build_analysis_table(artists: pd.DataFrame, tracks: pd.DataFrame) -> pd.DataFrame:
    """Merge cleaned artists and tracks on artist identifiers."""
    merged = tracks.merge(artists[["id", "followers", "popularity", "name"]], left_on="artists", right_on="name", how="left")
    merged = merged.rename(columns={"popularity_x": "track_popularity", "popularity_y": "artist_popularity"})
    merged = merged.drop(columns=["name_y"]) if "name_y" in merged.columns else merged
    return merged


def save_cleaned_outputs(artists: pd.DataFrame, tracks: pd.DataFrame, analysis_table: pd.DataFrame) -> None:
    """Save cleaned files to the project root and data folder."""
    data_dir = get_project_root() / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    artists.to_csv(data_dir / "cleaned_artists.csv", index=False, encoding="utf-8")
    tracks.to_csv(data_dir / "cleaned_tracks.csv", index=False, encoding="utf-8")
    analysis_table.to_csv(data_dir / "analysis_table.csv", index=False, encoding="utf-8")


def main() -> None:
    """Run the data cleaning workflow."""
    artists, tracks, _ = load_artist_metadata()
    cleaned_artists = clean_artists(artists)
    cleaned_tracks = clean_tracks(tracks)
    analysis_table = build_analysis_table(cleaned_artists, cleaned_tracks)
    save_cleaned_outputs(cleaned_artists, cleaned_tracks, analysis_table)
    print("Cleaned Spotify data saved to the data directory")


if __name__ == "__main__":
    main()
