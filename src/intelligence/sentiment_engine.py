from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from src.storage.document_loader import load_documents
from src.processing.cleaner import clean_text


analyzer = SentimentIntensityAnalyzer()


# ==========================================================
# Analyze one document
# ==========================================================

def analyze_sentiment(text):

    text = clean_text(text)

    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"

    elif compound <= -0.05:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "compound_score": round(compound, 2),
        "positive_score": scores["pos"],
        "negative_score": scores["neg"],
        "neutral_score": scores["neu"]
    }


# ==========================================================
# NEW AGENT FUNCTION
# ==========================================================

def analyze_sentiment_from_context(documents):

    results = []

    for doc in documents:

        sentiment = analyze_sentiment(doc)

        results.append(sentiment)

    positive = sum(1 for r in results if r["sentiment"] == "Positive")
    negative = sum(1 for r in results if r["sentiment"] == "Negative")
    neutral = sum(1 for r in results if r["sentiment"] == "Neutral")

    return {
        "positive": positive,
        "negative": negative,
        "neutral": neutral,
        "total_documents": len(results)
    }


# ==========================================================
# OLD FUNCTIONS (Backward Compatibility)
# ==========================================================

def analyze_all_documents():

    documents = load_documents()

    results = []

    for doc in documents:

        text = f"{doc['title']} {doc['content']}"

        sentiment = analyze_sentiment(text)

        results.append({

            "title": doc["title"],

            "source": doc["source"],

            "sentiment": sentiment["sentiment"],

            "score": sentiment["compound_score"]

        })

    return results


def sentiment_summary():

    results = analyze_all_documents()

    positive = sum(1 for r in results if r["sentiment"] == "Positive")
    negative = sum(1 for r in results if r["sentiment"] == "Negative")
    neutral = sum(1 for r in results if r["sentiment"] == "Neutral")

    return {

        "positive": positive,

        "negative": negative,

        "neutral": neutral,

        "total_documents": len(results)

    }


if __name__ == "__main__":

    print(sentiment_summary())