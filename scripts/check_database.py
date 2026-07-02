import sqlite3

conn = sqlite3.connect("database/youtube_comments.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM comments")

print(cursor.fetchone())

conn.close()