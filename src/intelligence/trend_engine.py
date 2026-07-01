from pathlib import Path
import sys
from collections import Counter

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.storage.document_loader import load_documents
from src.processing.cleaner import clean_text


TREND_TOPICS = {
    "China Risk": ["china", "chinese", "china market", "slowdown"],
    "EU Tariffs": ["tariff", "tariffs", "eu", "trade"],
    "Supply Chain": ["supply chain", "shortage", "logistics", "production delay"],
    "Battery": ["battery", "lithium", "cobalt", "cell"],
    "EV Competition": ["tesla", "byd", "nio", "xpeng", "electric vehicle", "ev"],
    "Semiconductors": ["semiconductor", "chip", "chips", "nexperia"],
    "Software and AI": ["software", "ai", "autonomous", "digital", "connected"],
    "Geopolitical Conflict": ["war", "iran", "russia", "conflict", "sanctions"]
}


def classify_strength(count, total_documents):

    ratio = count / max(total_documents, 1)

    if ratio >= 0.30:
        return "Strong"

    elif ratio >= 0.15:
        return "Moderate"

    elif ratio >= 0.05:
        return "Emerging"

    return "Weak"


# ==========================================================
# NEW AGENT FUNCTION
# ==========================================================

def detect_trends_from_context(documents):

    trend_counter = Counter()

    for doc in documents:

        text = clean_text(doc)
        text_lower = text.lower()

        for topic, keywords in TREND_TOPICS.items():

            if any(keyword in text_lower for keyword in keywords):
                trend_counter[topic] += 1

    trends = []

    for topic, count in trend_counter.most_common():

        trends.append({

            "topic": topic,

            "mentions": count,

            "trend_strength": classify_strength(
                count,
                len(documents)
            ),

            "confidence": round(
                min(
                    0.95,
                    count / max(len(documents), 1) + 0.4
                ),
                2
            )
        })

    return trends


# ==========================================================
# OLD FUNCTION (Backward Compatibility)
# ==========================================================

def detect_trends():

    documents = load_documents()

    cleaned_docs = []

    for doc in documents:

        cleaned_docs.append(

            clean_text(
                f"{doc['title']} {doc['content']}"
            )

        )

    return detect_trends_from_context(cleaned_docs)


if __name__ == "__main__":

    trends = detect_trends()

    for trend in trends:

        print(

            f"{trend['topic']} | "

            f"Mentions: {trend['mentions']} | "

            f"Strength: {trend['trend_strength']} | "

            f"Confidence: {trend['confidence']}"

        )