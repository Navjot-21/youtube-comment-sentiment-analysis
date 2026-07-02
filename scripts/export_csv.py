import sqlite3
import pandas as pd

DATABASE_PATH = "database/youtube_comments.db"

# Connect to database
conn = sqlite3.connect(DATABASE_PATH)

# Read cleaned comments table
df = pd.read_sql_query(
    "SELECT * FROM comments_clean",
    conn
)

conn.close()

# Export to CSV
df.to_csv(
    "data/comments_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("✅ CSV Exported Successfully!")
print("Rows:", len(df))