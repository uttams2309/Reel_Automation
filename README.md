# Reel Automation

This project automates the process of downloading Instagram Reels, extracting audio, transcribing it, generating an AI summary using Google Gemini, and saving the results to a Notion database.

## Features

-   **Download Reels:** Uses `instaloader` to download Instagram Reels.
-   **Audio Extraction:** Uses `moviepy` to extract audio from the video.
-   **Transcription:** Uses OpenAI's `whisper` to transcribe audio to text.
-   **AI Summarization:** Uses Google's `gemini-2.0-flash` model to generate a concise summary combining the transcript and the original Instagram caption.
-   **Notion Integration:** Saves the summary, caption, and tags to a specified Notion database.

## Prerequisites

-   Python 3.10+
-   Notion Integration Token & Database ID
-   Google Gemini API Key

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd Reel_Automation
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables:**
    Copy the template and fill in your own keys:
    ```bash
    cp .env.example .env
    ```
    ```env
    GEMINI_API_KEY=your_gemini_api_key
    NOTION_TOKEN=your_notion_integration_token
    NOTION_DATABASE_ID=your_notion_database_id
    ```

    Where to get each one:

    | Variable | Where |
    |---|---|
    | `GEMINI_API_KEY` | [Google AI Studio → API keys](https://aistudio.google.com/app/apikey) |
    | `NOTION_TOKEN` | [Notion → My integrations](https://www.notion.so/my-integrations) |
    | `NOTION_DATABASE_ID` | the 32-character ID in your Notion database URL |

    `.env` is gitignored. Nothing in this repo reads a hardcoded key — `main.py` and
    `check_models.py` both resolve their config through `os.getenv()` after
    `load_dotenv()`, and exit with a clear message if a variable is missing.

4.  **Notion Setup:**
    -   Create a database in Notion.
    -   Add your Integration (e.g., "Reel Clipper") to the database connections.
    -   Ensure the database has the following properties:
        -   `Name` (Title)
        -   `URL` (URL)
        -   `Summary` (Rich Text)
        -   `Tags` (Rich Text or Multi-select)

## Usage

1.  Open `main.py` and set the `SHORTCODE` variable to the Instagram Reel shortcode you want to process.
    ```python
    SHORTCODE = "DTgZIPSk6FA"
    ```

2.  Run the script:
    ```bash
    python3 main.py
    ```

## Project Structure

```
.
├── main.py              # Entry point
├── .env                 # Environment variables
├── requirements.txt     # Python dependencies
├── downloads/           # Downloaded media files
└── utils/               # Utility modules
    ├── instagram.py     # Instagram downloading logic
    ├── audio.py         # Audio extraction and transcription
    ├── llm.py           # Gemini AI summarization
    └── notion.py        # Notion API interaction
```

## Troubleshooting

-   **Notion Connection Error:** Ensure your integration is added to the specific database page via the `...` > `Connections` menu.
-   **Instaloader 403:** This is common with Instagram scraping. The script usually retries or works if files are already downloaded.
