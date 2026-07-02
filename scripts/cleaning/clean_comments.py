import re
import emoji
import sqlite3
import contractions
from bs4 import BeautifulSoup
import warnings
from bs4 import MarkupResemblesLocatorWarning

warnings.filterwarnings(
    "ignore",
    category=MarkupResemblesLocatorWarning
)

DATABASE_PATH = "database/youtube_comments.db"


def clean_text(text):

    if text is None:
        return ""

    # Lowercase
    text = text.lower()

    # HTML entities
    text = BeautifulSoup(text, "html.parser").get_text()

    # Expand contractions
    text = contractions.fix(text)

    # Remove URLs
    text = re.sub(r"http\\S+|www\\S+", "", text)

    # Remove emojis
    text = emoji.replace_emoji(text, replace="")

    # Remove punctuation
    text = re.sub(r"[^a-zA-Z\\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\\s+", " ", text).strip()

    return text