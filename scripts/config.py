from dotenv import load_dotenv
import os

# Load variables from the .env file
load_dotenv()

# Read the YouTube API key
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# Check if the key was loaded
if YOUTUBE_API_KEY:
    print("✅ API Key Loaded Successfully!")
else:
    print("❌ API Key Not Found!")