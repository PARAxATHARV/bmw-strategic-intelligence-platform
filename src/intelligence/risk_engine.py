from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.storage.vector_store import semantic_search


RISK_KEYWORDS = {
    "China Market Risk": [
        "china", "chinese market", "slowdown", "lockdown", "demand decline"
    ],
    "Geopolitical Risk": [
        "war", "conflict", "sanctions", "tariff", "trade tension", "iran", "russia"
    ],
    "Regulatory Risk": [
        "regulation", "eu", "emissions", "tariffs", "policy", "compliance"
    ],
    "Supply Chain Risk": [
        "supply chain", "shortage", "production delay", "semiconductor", "logistics"
    ],
    "EV Competition Risk": [
        "tesla", "byd", "nio", "xpeng", "electric vehicle competition", "ev competition"
    ],
    "Battery Material Risk": [
        "battery", "lithium", "cobalt", "raw materials", "cell production"
    ]
}


def classify_risk(text):
    text_lower = text.lower()
    scores = {}

    for category, keywords in RISK_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in text_lower)
        scores[category] = score

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "General Strategic Risk", 0.3

    confidence = min(0.95, 0.5 + scores[best_category] * 0.1)
    return best_category, confidence


def assess_risks_from_context(documents, metadatas):
    risks = []

    for i, doc in enumerate(documents):
        metadata = metadatas[i] if i < len(metadatas) else {}

        category, confidence = classify_risk(doc)

        risks.append({
            "title": metadata.get("title", "Unknown"),
            "source": metadata.get("source", "Unknown"),
            "url": metadata.get("url", ""),
            "category": category,
            "confidence": round(confidence, 2),
            "evidence": doc[:500]
        })

    return risks


def assess_risks(query="What are the biggest geopolitical risks for BMW?", top_k=10):
    results = semantic_search(query, top_k=top_k)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    return assess_risks_from_context(documents, metadatas)


if __name__ == "__main__":
    risks = assess_risks()

    for i, risk in enumerate(risks, start=1):
        print(f"\nRisk {i}")
        print(f"Title: {risk['title']}")
        print(f"Source: {risk['source']}")
        print(f"URL: {risk['url']}")
        print(f"Category: {risk['category']}")
        print(f"Confidence: {risk['confidence']}")
        print(f"Evidence: {risk['evidence'][:250]}")