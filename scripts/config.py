"""
Configuration file for the project.

This module loads all environment variables from the .env file
and makes them available to the rest of the project.
"""

import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# -------------------------------
# API Configuration
# -------------------------------

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# -------------------------------
# Project Configuration
# -------------------------------

VIDEO_URL = os.getenv("VIDEO_URL")

# -------------------------------
# Validation
# -------------------------------

if not YOUTUBE_API_KEY:
    raise ValueError(
        "❌ YOUTUBE_API_KEY not found. Check your .env file."
    )

if not VIDEO_URL:
    raise ValueError(
        "❌ VIDEO_URL not found. Check your .env file."
    )