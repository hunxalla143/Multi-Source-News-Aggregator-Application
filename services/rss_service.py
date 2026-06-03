import feedparser
from config import RSS_FEEDS


class RSSService:

    @staticmethod
    def fetch(category=None):

        articles = []

        feeds = RSS_FEEDS

        if category:
            feeds = {category: RSS_FEEDS.get(category, [])}

        for _, urls in feeds.items():

            for url in urls:

                try:

                    feed = feedparser.parse(url)

                    for entry in feed.entries:

                        articles.append({
                            "title": entry.get("title"),
                            "source": feed.feed.get("title"),
                            "date": entry.get("published", "N/A"),
                            "description": entry.get("summary", ""),
                            "url": entry.get("link")
                        })

                except Exception:
                    pass

        return articles