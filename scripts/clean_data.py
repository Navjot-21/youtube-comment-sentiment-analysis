from scripts.database import (
    fetch_all_comments,
    insert_clean_comments_batch
)

from scripts.cleaning.clean_comments import clean_text


comments = fetch_all_comments()

print(f"Total Raw Comments : {len(comments)}")

cleaned_data = []

count = 0

for row in comments:

    comment_id = row[0]
    video_id = row[1]
    author = row[2]
    raw_comment = row[3]
    likes = row[4]
    published = row[5]
    updated = row[6]

    cleaned = clean_text(raw_comment)

    cleaned_data.append((
        comment_id,
        video_id,
        author,
        raw_comment,
        cleaned,
        likes,
        published,
        updated
    ))

    count += 1

    if count % 5000 == 0:
        print(f"Processed {count} comments...")

print("\nSaving cleaned comments...")

insert_clean_comments_batch(cleaned_data)

print("\n🎉 Cleaning Completed Successfully!")