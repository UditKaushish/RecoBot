"""Fetch the datasets the notebook reads and place them next to it.

The notebook expects these files in its own folder. They are third-party
datasets with their own terms of use, so they are downloaded here instead of
being committed to the repository:

    movies.csv, ratings.csv                        MovieLens "ml-latest-small" (GroupLens)
    data.csv, data_by_genres.csv, data_by_year.csv Spotify dataset (Kaggle: vatsalmavani/spotify-dataset)
    data.xlsx                                      Goodreads book descriptions (GitHub: sdhilip200)

Run once, after `pip install -r requirements.txt`:

    python download_data.py
"""
import io
import time
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent

MOVIELENS_URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
SPOTIFY_URL = "https://www.kaggle.com/api/v1/datasets/download/vatsalmavani/spotify-dataset"
BOOKS_URL = (
    "https://raw.githubusercontent.com/sdhilip200/"
    "Content-Based-Recommendation---Good-Reads-data/master/data.csv"
)


def fetch(url, attempts=4):
    """Return the bytes at `url`, retrying a few times on network errors."""
    for attempt in range(1, attempts + 1):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read()
        except OSError as error:
            if attempt == attempts:
                raise
            print(f"  attempt {attempt} failed ({error}); retrying")
            time.sleep(2)


def extract(url, members):
    """Download a zip and write the wanted members ({path in zip: file name})."""
    if all((HERE / name).exists() for name in members.values()):
        print("already present:", ", ".join(members.values()))
        return
    print("downloading", url)
    with zipfile.ZipFile(io.BytesIO(fetch(url))) as archive:
        for member, name in members.items():
            (HERE / name).write_bytes(archive.read(member))
            print("  wrote", name)


def books():
    target = HERE / "data.xlsx"
    if target.exists():
        print("already present: data.xlsx")
        return
    print("downloading", BOOKS_URL)
    frame = pd.read_csv(io.BytesIO(fetch(BOOKS_URL)), index_col=0)
    # The source file labels its novels (To Kill a Mockingbird, 1984, ...) as
    # "Non-Fiction". The notebook, and the chart saved in it, use "Fiction".
    frame["genre"] = frame["genre"].replace({"Non-Fiction": "Fiction"})
    frame.to_excel(target, index=False)
    print("  wrote data.xlsx")


if __name__ == "__main__":
    extract(
        MOVIELENS_URL,
        {
            "ml-latest-small/movies.csv": "movies.csv",
            "ml-latest-small/ratings.csv": "ratings.csv",
        },
    )
    extract(
        SPOTIFY_URL,
        {
            "data/data.csv": "data.csv",
            "data/data_by_genres.csv": "data_by_genres.csv",
            "data/data_by_year.csv": "data_by_year.csv",
        },
    )
    books()
    print("done")
