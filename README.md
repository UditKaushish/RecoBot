# RecoBot

A recommendation chatbot for movies, books and songs, built as a single Jupyter notebook: `Chatbot(Recommendation_System).ipynb`.

| Domain | Method | Data |
|---|---|---|
| Movies | Item-based collaborative filtering: cosine nearest neighbours (scikit-learn `NearestNeighbors`) over the movie x user rating matrix | MovieLens `ml-latest-small` |
| Books | Content-based: TF-IDF of book titles within a genre, ranked by cosine similarity | Goodreads book list (2,382 books) |
| Songs | Content-based: cosine distance between standardised Spotify audio features | Spotify tracks 1921-2020 (170,653 tracks) |

The last cell wraps the three recommenders in a Telegram bot (`/movies`, `/books`, `/songs`).

## Run it

Requires Python 3.9 to 3.12 (the Telegram library the bot uses does not support 3.13+).

```bash
git clone https://github.com/UditKaushish/RecoBot.git
cd RecoBot
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python download_data.py            # fetches the datasets (about 20 MB download)
```

Then either execute the whole notebook from the command line (about a minute):

```bash
jupyter nbconvert --to notebook --execute "Chatbot(Recommendation_System).ipynb" --output executed.ipynb
```

or open it and run the cells yourself:

```bash
jupyter notebook "Chatbot(Recommendation_System).ipynb"
```

The datasets are not part of this repository. `download_data.py` downloads them from their public sources (GroupLens, Kaggle and GitHub) into this folder; each has its own terms of use.

## Telegram bot (optional)

Without a bot token the notebook still runs to the end and simply skips starting the bot. To chat with it:

1. Create a bot with [@BotFather](https://t.me/BotFather) in Telegram and copy its token.
2. Set the token before starting Jupyter, then run all cells and leave the notebook running:

   ```bash
   export TELEGRAM_BOT_TOKEN="<your token>"     # Windows: set TELEGRAM_BOT_TOKEN=<your token>
   jupyter notebook "Chatbot(Recommendation_System).ipynb"
   ```

3. In Telegram, send the bot `/start`, then `/yes`, then one of:

   | Command | Then send | Example |
   |---|---|---|
   | `/movies` | part of a movie title | `Avengers` |
   | `/books` | `title,genre` (genres: `Fiction`, `Business`) | `Pride and Prejudice,Fiction` |
   | `/songs` | `name,year` | `Come As You Are,1991` |

The bot only knows titles that are in the datasets, and the book title and song name must match exactly.
