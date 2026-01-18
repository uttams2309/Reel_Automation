import google.generativeai as genai
import os

GEMINI_API_KEY = "AIzaSyBOZsbhWTvZqteE2SiwG7FpMa9SUO8BWa8"
genai.configure(api_key=GEMINI_API_KEY)

print("Available models:")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(f"Error listing models: {e}")
