import instaloader
import os
import glob
import sys

def download_reel(shortcode, target_dir):
    print(f"Downloading reel {shortcode}...")
    L = instaloader.Instaloader()
    try:
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        L.download_post(post, target=target_dir)
        
        files = glob.glob(os.path.join(target_dir, "*.mp4"))
        if not files:
            raise FileNotFoundError("No MP4 file found after download.")
        
        return max(files, key=os.path.getctime), post.caption
    except Exception as e:
        print(f"Error downloading reel: {e}")
        sys.exit(1)
