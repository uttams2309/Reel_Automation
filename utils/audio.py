import os
import sys
import whisper
from moviepy import VideoFileClip

def extract_audio(video_path):
    print(f"Extracting audio from {video_path}...")
    try:
        audio_path = os.path.splitext(video_path)[0] + ".mp3"
        video = VideoFileClip(video_path)
        video.audio.write_audiofile(audio_path, logger=None)
        video.close() # Close to release file
        return audio_path
    except Exception as e:
        print(f"Error extracting audio: {e}")
        sys.exit(1)

def transcribe_audio(audio_path):
    print(f"Transcribing {audio_path}...")
    try:
        model = whisper.load_model("base")
        result = model.transcribe(audio_path)
        return result["text"]
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        sys.exit(1)
