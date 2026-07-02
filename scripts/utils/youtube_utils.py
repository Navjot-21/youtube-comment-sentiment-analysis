"""
Utility functions for YouTube.
"""

from urllib.parse import urlparse, parse_qs


def extract_video_id(video_url: str) -> str:
    """
    Extract the YouTube Video ID from different URL formats.

    Supported:
    https://youtu.be/VIDEO_ID
    https://www.youtube.com/watch?v=VIDEO_ID
    """

    parsed_url = urlparse(video_url)

    # Short URL
    if parsed_url.hostname == "youtu.be":
        return parsed_url.path[1:]

    # Normal YouTube URL
    if parsed_url.hostname in ("www.youtube.com", "youtube.com"):
        return parse_qs(parsed_url.query)["v"][0]

    raise ValueError("Invalid YouTube URL")