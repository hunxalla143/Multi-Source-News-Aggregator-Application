from tabulate import tabulate
from colorama import init, Fore

from services.aggregator import NewsAggregator
from services.summarizer import NewsSummarizer
from utils.exporter import Exporter

init(autoreset=True)


def display_news(news):

    table = []

    for idx, article in enumerate(news, start=1):

        summary = NewsSummarizer.summarize(
            article["description"]
        )

        table.append([
            idx,
            article["title"],
            article["source"],
            article["date"],
            summary[:100]
        ])

    print(
        tabulate(
            table,
            headers=[
                "No",
                "Headline",
                "Source",
                "Date",
                "Summary"
            ],
            tablefmt="grid"
        )
    )


def latest_news():

    news = NewsAggregator.fetch_all()

    display_news(news)

    return news


def search_news():

    keyword = input(
        "Enter keyword: "
    ).lower()

    news = NewsAggregator.fetch_all()

    filtered = [
        item
        for item in news
        if keyword in item["title"].lower()
    ]

    display_news(filtered)


def category_news():

    print("\n1. Technology")
    print("2. Sports")
    print("3. Business")
    print("4. Entertainment")

    mapping = {
        "1": "Technology",
        "2": "Sports",
        "3": "Business",
        "4": "Entertainment"
    }

    choice = input("Choose: ")

    category = mapping.get(choice)

    if category:

        news = NewsAggregator.fetch_all(
            category
        )

        display_news(news)


def menu():

    while True:

        print(
            Fore.CYAN +
            "\n===== NEWS AGGREGATOR ====="
        )

        print("1. View Latest News")
        print("2. Search News")
        print("3. Select Category")
        print("4. Export News")
        print("5. Exit")

        choice = input("\nChoice: ")

        if choice == "1":
            latest_news()

        elif choice == "2":
            search_news()

        elif choice == "3":
            category_news()

        elif choice == "4":

            news = NewsAggregator.fetch_all()

            Exporter.export_csv(news)
            Exporter.export_txt(news)

            print(
                "Export completed."
            )

        elif choice == "5":
            break

        else:
            print(
                Fore.RED +
                "Invalid choice"
            )


if __name__ == "__main__":
    menu()