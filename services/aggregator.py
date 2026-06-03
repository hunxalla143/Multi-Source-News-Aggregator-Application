from services.newsapi_service import NewsAPIService
from services.rss_service import RSSService


class NewsAggregator:

    @staticmethod
    def fetch_all(category=None):

        newsapi_articles = NewsAPIService.get_top_headlines(
            category
        )

        rss_articles = RSSService.fetch(category)

        combined = newsapi_articles + rss_articles

        unique = {}

        for article in combined:

            key = article["title"]

            if key:
                unique[key] = article

        return list(unique.values())