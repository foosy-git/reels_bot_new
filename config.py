import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Project Settings
VIDEO_DURATION_SECONDS = 20
SCENE_DURATION_SECONDS = 5
NUM_SCENES = VIDEO_DURATION_SECONDS // SCENE_DURATION_SECONDS

# GCP/Gemini Settings
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
GCP_PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "YOUR_GCP_PROJECT_ID")
GCP_LOCATION = os.environ.get("GCP_LOCATION", "us-central1")

# Facebook Graph API Settings for Instagram
IG_USER_ID = os.environ.get("IG_USER_ID", "YOUR_IG_USER_ID")
FB_ACCESS_TOKEN = os.environ.get("FB_ACCESS_TOKEN", "YOUR_FB_ACCESS_TOKEN")

# File paths
OUTPUT_DIR = "output"
