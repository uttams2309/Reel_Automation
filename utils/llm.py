import google.generativeai as genai

def generate_summary(transcript, caption, api_key):
    if not api_key:
        print("Warning: GEMINI_API_KEY is not set. Using mock summary.")
        return f"Summary of content: {transcript[:100]}..."
    
    print("Generating summary with Gemini...")
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        prompt = f"""
        You are an AI assistant summarizing an Instagram Reel.
        
        Here is the Caption of the post:
        "{caption}"

        Here is the Transcript of the audio:
        "{transcript}"
        
        Please provide a concise summary of the reel's content, combining insights from both the audio and the caption.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Error generating summary: {e}")
        return f"Summary (Fallback): {transcript[:100]}..."
