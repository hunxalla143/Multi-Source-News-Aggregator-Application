import requests
from config import NEWS_API_KEY


class NewsAPIService:

    BASE_URL = "https://newsapi.org/v2"

    @staticmethod
    def get_top_headlines(category=None):

        url = f"{NewsAPIService.BASE_URL}/top-headlines"

        params = {
            "country": "us",
            "apiKey": NEWS_API_KEY
        }

        if category:
            params["category"] = category.lower()

        try:
            response = requests.get(url, params=params, timeout=10)

            if response.status_code != 200:
                return []

            data = response.json()

            articles = []

            for article in data.get("articles", []):

                articles.append({
                    "title": article.get("title"),
                    "source": article.get("source", {}).get("name"),
                    "date": article.get("publishedAt"),
                    "description": article.get("description"),
                    "url": article.get("url")
                })

            return articles

        except Exception:
            return []