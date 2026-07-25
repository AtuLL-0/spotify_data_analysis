from __future__ import annotations

import json
from pathlib import Path
import pandas as pd


def get_project_root() -> Path:
    """Return the project root directory."""
    return Path(__file__).resolve().parent.parent


def get_data_dir() -> Path:
    """Return the data directory."""
    return get_project_root() / "data"


def get_artists_path() -> Path:
    """Return the artists CSV path."""
    return get_project_root() / "artists.csv"


def get_tracks_path() -> Path:
    """Return the tracks CSV path."""
    return get_project_root() / "tracks.csv"


def get_artist_dict_path() -> Path:
    """Return the artist dictionary JSON path."""
    return get_project_root() / "dict_artists.json"


def load_artist_metadata() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Load artists, tracks, and artist metadata from the workspace."""
    artists_path = get_artists_path()
    tracks_path = get_tracks_path()
    artist_dict_path = get_artist_dict_path()

    if not artists_path.exists() or not tracks_path.exists() or not artist_dict_path.exists():
        raise FileNotFoundError("One or more Spotify input files are missing.")

    artists = pd.read_csv(artists_path, encoding="utf-8")
    tracks = pd.read_csv(tracks_path, encoding="utf-8")
    with open(artist_dict_path, "r", encoding="utf-8") as handle:
        artist_dict = json.load(handle)

    return artists, tracks, artist_dict
