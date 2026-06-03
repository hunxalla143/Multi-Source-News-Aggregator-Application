import json
import os
from datetime import datetime


class Helpers:

    @staticmethod
    def format_date(date_string):
        """
        Convert API date to readable format
        """

        if not date_string:
            return "N/A"

        try:
            dt = datetime.fromisoformat(
                date_string.replace("Z", "+00:00")
            )
            return dt.strftime("%Y-%m-%d %H:%M")

        except Exception:
            return date_string

    @staticmethod
    def clean_text(text):
        """
        Remove extra spaces and newlines
        """

        if not text:
            return ""

        return " ".join(text.split())

    @staticmethod
    def save_json(filepath, data):
        """
        Save data to JSON file
        """

        try:

            os.makedirs(
                os.path.dirname(filepath),
                exist_ok=True
            )

            with open(
                filepath,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except Exception:
            return False

    @staticmethod
    def load_json(filepath):
        """
        Load JSON file
        """

        try:

            if not os.path.exists(filepath):
                return []

            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except Exception:
            return []

    @staticmethod
    def article_exists(title, articles):
        """
        Check duplicate article
        """

        return any(
            article.get("title", "").lower()
            == title.lower()
            for article in articles
        )

    @staticmethod
    def truncate(text, length=100):
        """
        Shorten long text
        """

        if not text:
            return ""

        return (
            text[:length] + "..."
            if len(text) > length
            else text
        )