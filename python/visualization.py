from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from kpi_analysis import build_kpi_summary, load_cleaned_data


def ensure_output_dir() -> Path:
    """Create the chart output directory if it does not exist."""
    output_dir = Path(__file__).resolve().parent / "charts"
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def plot_total_tracks(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a bar chart for the total number of tracks."""
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(["Tracks"], [len(df)], color="#4C78A8")
    ax.set_title("Total Tracks")
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(output_dir / "total_tracks.png", dpi=200)
    plt.close(fig)


def plot_popularity_distribution(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a histogram for track popularity."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["track_popularity"], bins=20, color="#72B7B2")
    ax.set_title("Track Popularity Distribution")
    ax.set_xlabel("Popularity")
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    fig.savefig(output_dir / "popularity_distribution.png", dpi=200)
    plt.close(fig)


def plot_duration_boxplot(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a boxplot for track duration."""
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.boxplot(df["duration_ms"] / 60000, vert=False)
    ax.set_title("Track Duration Distribution")
    ax.set_xlabel("Minutes")
    fig.tight_layout()
    fig.savefig(output_dir / "duration_boxplot.png", dpi=200)
    plt.close(fig)


def plot_explicit_share(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a pie chart for explicit vs non-explicit tracks."""
    explicit_share = df["explicit"].mean()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie([explicit_share, 1 - explicit_share], labels=["Explicit", "Clean"], autopct="%1.1f%%", startangle=90)
    ax.set_title("Explicit Track Share")
    fig.tight_layout()
    fig.savefig(output_dir / "explicit_share.png", dpi=200)
    plt.close(fig)


def plot_audio_features(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a bar chart of average audio feature scores."""
    features = ["energy", "danceability", "speechiness", "loudness", "tempo"]
    values = [df[column].mean() for column in features]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(features, values, color="#F58518")
    ax.set_title("Average Audio Feature Scores")
    ax.set_ylabel("Average Score")
    plt.xticks(rotation=20)
    fig.tight_layout()
    fig.savefig(output_dir / "audio_features.png", dpi=200)
    plt.close(fig)


def plot_top_artists(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a bar chart for the most frequent artists."""
    counts = df["artists"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=counts.index, y=counts.values, ax=ax, palette="viridis")
    ax.set_title("Top Artists by Track Count")
    ax.set_xlabel("Artist")
    ax.set_ylabel("Track Count")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(output_dir / "top_artists.png", dpi=200)
    plt.close(fig)


def plot_release_years(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a bar chart for the top release years."""
    df = df.copy()
    df["release_year"] = pd.to_datetime(df["release_date"], errors="coerce").dt.year.fillna(0).astype(int)
    counts = df["release_year"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=counts.index.astype(str), y=counts.values, ax=ax, palette="mako")
    ax.set_title("Top Release Years")
    ax.set_xlabel("Year")
    ax.set_ylabel("Track Count")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(output_dir / "release_years.png", dpi=200)
    plt.close(fig)


def plot_popularity_energy_scatter(df: pd.DataFrame, output_dir: Path) -> None:
    """Create a scatter plot for popularity vs energy."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df["energy"], df["track_popularity"], alpha=0.2, color="#5E4FA2")
    ax.set_title("Popularity vs Energy")
    ax.set_xlabel("Energy")
    ax.set_ylabel("Popularity")
    fig.tight_layout()
    fig.savefig(output_dir / "popularity_energy.png", dpi=200)
    plt.close(fig)


def plot_kpi_summary(summary_df: pd.DataFrame, output_dir: Path) -> None:
    """Create a bar chart for the KPI summary."""
    numeric_rows = summary_df[summary_df["kpi_value"].apply(lambda value: isinstance(value, (int, float)))].head(8)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(numeric_rows["kpi_name"], numeric_rows["kpi_value"], color="#B07AA1")
    ax.set_title("Selected KPI Summary")
    ax.set_ylabel("Value")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(output_dir / "kpi_summary.png", dpi=200)
    plt.close(fig)


def build_all_visualizations() -> None:
    """Generate all charts for the Spotify analysis project."""
    sns.set_theme(style="whitegrid")
    output_dir = ensure_output_dir()
    df = load_cleaned_data()
    summary_df = build_kpi_summary(df)

    plot_total_tracks(df, output_dir)
    plot_popularity_distribution(df, output_dir)
    plot_duration_boxplot(df, output_dir)
    plot_explicit_share(df, output_dir)
    plot_audio_features(df, output_dir)
    plot_top_artists(df, output_dir)
    plot_release_years(df, output_dir)
    plot_popularity_energy_scatter(df, output_dir)
    plot_kpi_summary(summary_df, output_dir)


def main() -> None:
    """Run the visualization pipeline."""
    build_all_visualizations()
    print("Charts saved")


if __name__ == "__main__":
    main()
