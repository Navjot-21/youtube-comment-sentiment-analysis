from scripts.database import (
    create_database,
    insert_video,
    insert_comment
)

from scripts.youtube_api import (
    get_video_details,
    get_video_comments
)


def main():

    create_database()

    video = get_video_details()

    insert_video(video)

    comments = get_video_comments()

    print(f"\nSaving {len(comments)} comments...")

    for i, comment in enumerate(comments, start=1):

        insert_comment(comment)

        if i % 1000 == 0:
            print(f"Saved {i} comments...")

    print("\nAll comments saved successfully!")


if __name__ == "__main__":
    main()