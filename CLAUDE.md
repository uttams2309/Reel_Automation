# reel-automation

An end-to-end content pipeline: download an Instagram reel → extract the audio →
transcribe it → have Gemini summarise it against the original caption → file the result
into a Notion database.

A good small example of chaining models and APIs into one automation — squarely on the
agentic-AI track.

- **Repo:** `github.com/uttams2309/Reel_Automation`. 1 commit (Jan 2026), clean tree.
- **State:** paused, but complete and working as written.

## Stack

Python 3.10+ · `instaloader` (download) · `moviepy` (audio extraction) ·
`openai-whisper` (transcription) · `google-generativeai` — `gemini-2.0-flash`
(summarisation) · `notion-client` (storage) · python-dotenv.

## Setup and run

```sh
pip install -r requirements.txt
# create .env with:
#   GEMINI_API_KEY=...
#   NOTION_TOKEN=...
#   NOTION_DATABASE_ID=...
python main.py
```

`python check_models.py` lists the Gemini models your key can reach — run it first if
`gemini-2.0-flash` errors out, model names change.

## Notion setup (required, easy to miss)

1. Create a Notion database.
2. Connect your integration (e.g. "Reel Clipper") to that database — an integration token
   alone is not enough, the database must be explicitly shared with it.
3. The database needs at least the properties `Name` (Title) and `URL` (URL).

See the README for the full property list.

## Layout

- `main.py` — the pipeline
- `utils/` — helpers
- `check_models.py` — Gemini model availability probe
- `downloads/` — working directory for fetched reels; disposable

## Gotchas

- `.env` with live keys **exists on disk**. Gitignored; don't commit or copy it.
- Whisper downloads model weights on first run (hundreds of MB, cached in `~/.cache`).
- `moviepy` needs `ffmpeg` on `PATH` (`brew install ffmpeg`).
