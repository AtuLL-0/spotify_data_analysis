# Spotify Music Analytics Project

This project analyzes the provided Spotify artist and track data to uncover patterns in popularity, release timing, audio characteristics, and explicit-content distribution. The workflow covers data cleaning, KPI generation, visualization, and dashboard-ready exports for Tableau and Power BI.

## Dataset Description

- Source: Local Spotify-related CSV and JSON files in the workspace.
- Files: artists.csv, tracks.csv, and dict_artists.json.
- Key columns: artist identifiers, followers, genres, popularity, track audio features, release dates, and artist names.

## Project Structure

- python/: reusable scripts for cleaning, KPI analysis, and chart generation.
- notebook/: Jupyter notebook with the end-to-end workflow.
- tableau/: cleaned CSV and dashboard notes for Tableau.
- powerbi/: cleaned CSV and dashboard notes for Power BI.
- requirements.txt: Python dependencies.

## Setup

```bash
pip install -r requirements.txt
```

## Run the Analysis

```bash
python python/data_cleaning.py
python python/kpi_analysis.py
python python/visualization.py
```

## KPIs Included

- Total tracks
- Average track popularity
- Average track duration
- Explicit-track share
- Average energy score
- Average danceability score
- Most common artist
- Most common release year
- Popularity-energy correlation
- Average loudness
- Average tempo
- Average speechiness

## Tech Stack

- Python
- pandas
- matplotlib
- seaborn
- Jupyter
- Tableau
- Power BI
