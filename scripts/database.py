"""
Database Module

This module is responsible for:
1. Creating the SQLite database.
2. Creating the required tables.
3. Inserting video details.
4. Inserting comments.
5. Viewing stored videos.
"""

import sqlite3

# Database file location
DATABASE_PATH = "database/youtube_comments.db"


# ---------------------------------------------------
# Create Database & Tables
# ---------------------------------------------------

def create_database():
    """
    Creates the SQLite database and required tables.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # -------------------------
    # Videos Table
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS videos(

        video_id TEXT PRIMARY KEY,

        title TEXT,

        channel_title TEXT,

        published_at TEXT,

        view_count INTEGER,

        like_count INTEGER,

        comment_count INTEGER

    )
    """)

    # -------------------------
    # Comments Table
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS comments(

        comment_id TEXT PRIMARY KEY,

        video_id TEXT,

        author TEXT,

        comment TEXT,

        like_count INTEGER,

        published_at TEXT,

        updated_at TEXT,

        FOREIGN KEY(video_id)
        REFERENCES videos(video_id)

    )
    """)

    cursor.execute("""
CREATE TABLE IF NOT EXISTS comments_clean(

    comment_id TEXT PRIMARY KEY,

    video_id TEXT,

    author TEXT,

    raw_comment TEXT,

    clean_comment TEXT,

    like_count INTEGER,

    published_at TEXT,

    updated_at TEXT,

    FOREIGN KEY(video_id)
    REFERENCES videos(video_id)

)
""")

    conn.commit()
    conn.close()

    print("✅ Database Created Successfully")


# ---------------------------------------------------
# Insert Video
# ---------------------------------------------------

def insert_video(video):
    """
    Inserts video details into the videos table.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO videos(

        video_id,
        title,
        channel_title,
        published_at,
        view_count,
        like_count,
        comment_count

    )

    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (

        video["id"],
        video["snippet"]["title"],
        video["snippet"]["channelTitle"],
        video["snippet"]["publishedAt"],
        int(video["statistics"].get("viewCount", 0)),
        int(video["statistics"].get("likeCount", 0)),
        int(video["statistics"].get("commentCount", 0))

    ))

    conn.commit()
    conn.close()

    print("✅ Video Details Saved Successfully")


# ---------------------------------------------------
# Insert Comment
# ---------------------------------------------------

def insert_comment(comment):
    """
    Inserts a single comment into the comments table.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO comments(

        comment_id,
        video_id,
        author,
        comment,
        like_count,
        published_at,
        updated_at

    )

    VALUES (?, ?, ?, ?, ?, ?, ?)

    """, (

        comment["comment_id"],
        comment["video_id"],
        comment["author"],
        comment["comment"],
        comment["like_count"],
        comment["published_at"],
        comment["updated_at"]

    ))

    conn.commit()
    conn.close()


# ---------------------------------------------------
# View Videos
# ---------------------------------------------------

def view_videos():
    """
    Returns all videos stored in the database.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM videos")

    rows = cursor.fetchall()

    conn.close()

    return rows

def fetch_all_comments():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        comment_id,
        video_id,
        author,
        comment,
        like_count,
        published_at,
        updated_at
    FROM comments
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows

def insert_clean_comments_batch(data):
    """
    Inserts all cleaned comments in one batch.
    """

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.executemany("""
    INSERT OR REPLACE INTO comments_clean(
        comment_id,
        video_id,
        author,
        raw_comment,
        clean_comment,
        like_count,
        published_at,
        updated_at
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()

    print(f"✅ Saved {len(data)} cleaned comments.")