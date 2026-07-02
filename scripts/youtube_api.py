"""
YouTube API Module

This module is responsible for:
1. Creating the YouTube API client.
2. Fetching video details.
3. Fetching all comments using pagination.
"""

from googleapiclient.discovery import build

from scripts.config import (
    YOUTUBE_API_KEY,
    VIDEO_URL
)

from scripts.utils.youtube_utils import extract_video_id


# -------------------------------------------------
# Create YouTube Client
# -------------------------------------------------

def get_youtube_client():
    """
    Creates and returns a YouTube API client.
    """

    return build(
        serviceName="youtube",
        version="v3",
        developerKey=YOUTUBE_API_KEY,
        cache_discovery=False
    )


# -------------------------------------------------
# Fetch Video Details
# -------------------------------------------------

def get_video_details():
    """
    Fetches metadata of the selected YouTube video.
    """

    youtube = get_youtube_client()

    video_id = extract_video_id(VIDEO_URL)

    response = youtube.videos().list(
        part="snippet,statistics",
        id=video_id
    ).execute()

    return response["items"][0]


# -------------------------------------------------
# Fetch ALL Video Comments
# -------------------------------------------------

def get_video_comments():
    """
    Downloads all top-level comments from the video using pagination.

    Returns:
        list: List of comment dictionaries.
    """

    youtube = get_youtube_client()

    video_id = extract_video_id(VIDEO_URL)

    comments = []

    next_page_token = None

    page = 1

    while True:

        print(f"\n📄 Downloading Page {page}...")

        request = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=100,
            pageToken=next_page_token,
            textFormat="plainText"
        )

        response = request.execute()

        for item in response["items"]:

            comment = item["snippet"]["topLevelComment"]

            snippet = comment["snippet"]

            comments.append({

                "comment_id": comment["id"],

                "video_id": video_id,

                "author": snippet["authorDisplayName"],

                "comment": snippet["textDisplay"],

                "like_count": snippet["likeCount"],

                "published_at": snippet["publishedAt"],

                "updated_at": snippet["updatedAt"]

            })

        print(f"✅ Total Comments Downloaded: {len(comments)}")

        next_page_token = response.get("nextPageToken")

        if next_page_token is None:
            break

        page += 1

    print("\n🎉 Download Complete!")

    return comments