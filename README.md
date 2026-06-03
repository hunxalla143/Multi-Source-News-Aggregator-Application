# Multi-Source News Aggregator Application

## Overview

Multi-Source News Aggregator is a Python-based application that collects news from multiple sources and displays them in one unified interface. The application fetches news from NewsAPI and RSS feeds, allows category-based filtering, keyword searching, news summarization, bookmarking, and exporting articles to files.

This project demonstrates API integration, data aggregation, NLP-based summarization, file handling, modular software architecture, and error handling.

---

## Features

### Multi-Source News Collection

* Fetch news from NewsAPI
* Fetch news from RSS feeds
* Combine results from multiple sources
* Remove duplicate articles automatically

### News Display

* Headline
* Source
* Publication Date
* Short Description
* Summarized Content

### Category Filtering

Available categories:

* Technology
* Sports
* Business
* Entertainment

### Search Functionality

* Search news using keywords
* Display matching articles

### Export Options

* Export news to CSV
* Export news to TXT

### Advanced Features

* NLP-based summarization using Sumy
* Logging system
* Modular architecture
* Error handling
* Clean CLI interface

---

## Project Structure

Multi-Source News Aggregator Application/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── bookmarks.json
│   └── exports/
│
├── logs/
│   └── app.log
│
├── services/
│   ├── __init__.py
│   ├── aggregator.py
│   ├── newsapi_service.py
│   ├── rss_service.py
│   └── summarizer.py
│
├── utils/
│   ├── __init__.py
│   ├── exporter.py
│   ├── helpers.py
│   └── logger.py
│
└── database/
    └── news.db
```

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd Multi-Source-News-Aggregator
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Requirements

```txt
requests
feedparser
tabulate
colorama
python-dotenv
sumy
schedule
```

---

## NewsAPI Configuration

Create a NewsAPI account and generate an API key.

Update `config.py`:

```python
NEWS_API_KEY = "YOUR_NEWSAPI_KEY"
```

Get an API key from:

https://newsapi.org

---

## Running the Application

```bash
python main.py
```

---

## Menu Options

```text
===== NEWS AGGREGATOR =====

1. View Latest News
2. Search News
3. Select Category
4. Export News
5. Exit
```

---

## Example Workflow

### View Latest News

```text
Choice: 1
```

Displays latest articles from all configured sources.

### Search News

```text
Choice: 2
Keyword: AI
```

Displays articles containing the keyword.

### Category Selection

```text
Choice: 3
```

Choose:

* Technology
* Sports
* Business
* Entertainment

### Export News

```text
Choice: 4
```

Exports:

* `data/exports/news.csv`
* `data/exports/news.txt`

---

## Error Handling

The application handles:

* API request failures
* Invalid API keys
* Network errors
* Empty responses
* Missing RSS feeds
* Duplicate articles
* Export failures

---

## Technologies Used

* Python 3.10+
* NewsAPI
* RSS Feeds
* Requests
* Feedparser
* Sumy
* Tabulate
* Colorama
* CSV
* JSON

---

## Future Improvements

* SQLite Database
* User Authentication
* Bookmarks Management
* Streamlit Dashboard
* Email News Digest
* AI-powered Summarization
* Sentiment Analysis
* Auto Refresh Scheduler
* Docker Deployment
* Unit Testing with Pytest

---

## Learning Outcomes

This project demonstrates:

* REST API Integration
* RSS Feed Parsing
* Data Aggregation
* NLP Summarization
* File Exporting
* Modular Programming
* Error Handling
* Software Architecture Design

---