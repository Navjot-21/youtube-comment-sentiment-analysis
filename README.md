# 📺 YouTube Comment Sentiment Analysis using NLP

## 📌 Project Overview

This project performs an end-to-end Natural Language Processing (NLP) analysis of YouTube comments collected from an episode of **India's Got Latent** using the **YouTube Data API v3**.

The objective is to understand audience engagement by analyzing viewer comments, identifying the most discussed personalities, measuring audience sentiment, and generating business insights from approximately **90,000 YouTube comments**.

The project demonstrates a complete data pipeline, starting from data collection to visualization and insight generation.

---

## 🎯 Objectives

- Collect YouTube comments using the YouTube Data API.
- Store raw comments in an SQLite database.
- Export the collected data into CSV format.
- Clean and preprocess textual data.
- Perform Exploratory Data Analysis (EDA).
- Analyze comment patterns using NLP techniques.
- Identify the most mentioned judges and contestants.
- Perform sentiment analysis on viewer comments.
- Generate business insights based on audience engagement.

---

# 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- WordCloud
- SQLite
- YouTube Data API v3
- Jupyter Notebook

---

# 📂 Project Structure

```
youtube-comment-sentiment-analysis/
│
├── data/
│   └── comments_final.csv
│
├── database/
│   └── youtube_comments.db
│
├── notebooks/
│   └── YouTube_Comment_Sentiment_Analysis.ipynb
│
├── reports/
│
├── scripts/
│   ├── cleaning/
│   ├── utils/
│   ├── youtube_api.py
│   ├── database.py
│   ├── export_csv.py
│   ├── clean_data.py
│   ├── data_quality.py
│   ├── check_database.py
│   ├── config.py
│   └── main.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Workflow

```
YouTube Data API
        │
        ▼
SQLite Database
        │
        ▼
CSV Export
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Natural Language Processing
        │
        ▼
Mention Analysis
        │
        ▼
Sentiment Analysis
        │
        ▼
Business Insights
```

---

# 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Dataset Overview
- Missing Value Analysis
- Duplicate Detection
- Comment Length Analysis
- Word Count Analysis
- Like Count Analysis
- Most Active Commenters

---

# 🧠 NLP Analysis

The project includes multiple Natural Language Processing techniques:

- Text Cleaning
- Stopword Removal
- Abusive Word Filtering
- Word Frequency Analysis
- Word Cloud
- Bigram Analysis
- Trigram Analysis
- Personality Mention Analysis
- Audience Engagement Analysis
- Sentiment Analysis

---

# 📈 Key Insights

The analysis identified several interesting audience engagement patterns:

- Viral contestants generated exceptionally high audience engagement.
- The Donald Trump impersonator received the highest number of mentions and total likes.
- Samay Raina was the most discussed judge.
- Alia Bhatt remained one of the most frequently mentioned personalities.
- Most comments were classified as Neutral or Positive.
- Frequent phrases reflected memorable performances and recurring jokes from the episode.
- Combining mentions, likes, and sentiment provides a more comprehensive measure of audience engagement.

---

# 📊 Visualizations

The notebook contains multiple visualizations, including:

- Histograms
- Bar Charts
- Word Cloud
- Bigram Frequency Plots
- Trigram Frequency Plots
- Personality Mention Charts
- Sentiment Distribution Charts
- Audience Engagement Charts

---

# 💾 Database

Comments were initially stored in an **SQLite database** before being exported to CSV for analysis.

SQLite was chosen because it is lightweight, serverless, and suitable for efficiently storing and querying large volumes of API data.

---



# 📌 Future Improvements

- Named Entity Recognition (NER) for automatic personality detection.
- Emotion analysis beyond positive, negative, and neutral sentiments.
- Interactive dashboards using Power BI or Streamlit.
- Topic Modeling (LDA).
- Real-time YouTube comment monitoring.
- Multi-language sentiment analysis.

---

