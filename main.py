#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import utils
try:
    from utils.instagram import download_reel
    from utils.audio import extract_audio, transcribe_audio
    from utils.llm import generate_summary
    from utils.notion import save_to_notion, check_notion_connection
except ImportError as e:
    print(f"Error importing modules: {e}")
    sys.exit(1)

# Configuration
SHORTCODE = "DTgZIPSk6FA" # Example shortcode
DOWNLOAD_DIR = "downloads"

# Get keys from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
NOTION_TOKEN = os.getenv("NOTION_TOKEN")
NOTION_DATABASE_ID = os.getenv("NOTION_DATABASE_ID")

def main():
    if not all([GEMINI_API_KEY, NOTION_TOKEN, NOTION_DATABASE_ID]):
        print("Error: Missing API keys in .env file.")
        print("Please ensure GEMINI_API_KEY, NOTION_TOKEN, and NOTION_DATABASE_ID are set.")
        sys.exit(1)

    # 0. Check Notion Connection
    check_notion_connection(NOTION_TOKEN)

    # 1. Download
    video_path, caption = download_reel(SHORTCODE, DOWNLOAD_DIR)
    
    # 2. Extract Audio
    audio_path = extract_audio(video_path)
    
    # 3. Transcribe
    transcript = transcribe_audio(audio_path)
    print(f"Transcript: {transcript}")
    
    # 4. Summarize
    llm_summary = generate_summary(transcript, caption, GEMINI_API_KEY)
    
    # 5. Save to Notion
    reel_url = f"https://instagram.com/reel/{SHORTCODE}"
    save_to_notion(
        NOTION_TOKEN, 
        NOTION_DATABASE_ID, 
        "Reel Topic", 
        reel_url, 
        llm_summary, 
        caption,
        ["AI", "Productivity"]
    )

    # Cleanup (optional)
    # os.remove(audio_path)

if __name__ == "__main__":
    main()
