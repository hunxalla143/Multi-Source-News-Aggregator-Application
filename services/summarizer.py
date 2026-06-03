from sumy.summarizers.lsa import LsaSummarizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer


class NewsSummarizer:

    @staticmethod
    def summarize(text):

        if not text:
            return "No summary available."

        try:

            parser = PlaintextParser.from_string(
                text,
                Tokenizer("english")
            )

            summarizer = LsaSummarizer()

            summary = summarizer(parser.document, 2)

            return " ".join(str(sentence) for sentence in summary)

        except Exception:
            return text[:200]