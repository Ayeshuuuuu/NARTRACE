import os
from dotenv import load_dotenv
# Load environment variables
load_dotenv()
# Application configuration
APP_NAME = os.getenv("APP_NAME", "NARTRACE")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# Project directories
DATA_DIR = "data"
OUTPUT_DIR = "outputs"
ORIGINAL_STORIES_DIR = os.path.join(
    DATA_DIR, "original_stories"
)
MODIFIED_STORIES_DIR = os.path.join(
    DATA_DIR, "modified_stories"
)
ANNOTATIONS_DIR = os.path.join(
    DATA_DIR, "annotations"
)