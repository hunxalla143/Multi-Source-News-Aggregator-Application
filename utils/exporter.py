import os
import csv


class Exporter:

    @staticmethod
    def export_csv(news):

        if not news:
            print("No news available to export.")
            return

        export_dir = os.path.join("data", "exports")
        os.makedirs(export_dir, exist_ok=True)

        file_path = os.path.join(export_dir, "news.csv")

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=news[0].keys()
            )

            writer.writeheader()
            writer.writerows(news)

        print(f"Saved: {file_path}")

    @staticmethod
    def export_txt(news):

        if not news:
            print("No news available to export.")
            return

        export_dir = os.path.join("data", "exports")
        os.makedirs(export_dir, exist_ok=True)

        file_path = os.path.join(export_dir, "news.txt")

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            for article in news:

                file.write(
                    f"Title: {article.get('title', 'N/A')}\n"
                )

                file.write(
                    f"Source: {article.get('source', 'N/A')}\n"
                )

                file.write(
                    f"Date: {article.get('date', 'N/A')}\n"
                )

                file.write(
                    f"Description: {article.get('description', 'N/A')}\n"
                )

                file.write(
                    "-" * 80 + "\n"
                )

        print(f"Saved: {file_path}")