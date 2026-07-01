from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.storage.vector_store import semantic_search


OPPORTUNITY_KEYWORDS = {
    "European Battery Partnerships": [
        "battery", "cell", "lithium", "gigafactory", "battery partnership"
    ],
    "EV Market Expansion": [
        "electric vehicle", "ev", "new model", "market expansion", "sales growth"
    ],
    "Supply Chain Localization": [
        "local production", "localization", "european production", "supply chain"
    ],
    "Software-Defined Vehicles": [
        "software", "autonomous", "digital", "connected car", "ai"
    ],
    "China Strategy Adjustment": [
        "china", "chinese market", "tariff", "trade", "local market"
    ],
    "Sustainability Leadership": [
        "sustainability", "emissions", "carbon", "climate", "green"
    ]
}


def classify_opportunity(text):
    text_lower = text.lower()
    scores = {}

    for category, keywords in OPPORTUNITY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in text_lower)
        scores[category] = score

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "General Strategic Opportunity", 0.3

    confidence = min(0.95, 0.5 + scores[best_category] * 0.1)
    return best_category, confidence


def estimate_impact(category):

    high_impact = [
        "European Battery Partnerships",
        "EV Market Expansion",
        "Supply Chain Localization",
        "China Strategy Adjustment"
    ]

    if category in high_impact:
        return "High"

    if category == "General Strategic Opportunity":
        return "Medium"

    return "Medium-High"


# ==========================================================
# NEW AGENT FUNCTION
# ==========================================================

def assess_opportunities_from_context(documents, metadatas):

    opportunities = []

    for i, doc in enumerate(documents):

        metadata = metadatas[i] if i < len(metadatas) else {}

        category, confidence = classify_opportunity(doc)

        opportunities.append({
            "title": metadata.get("title", "Unknown"),
            "source": metadata.get("source", "Unknown"),
            "url": metadata.get("url", ""),
            "category": category,
            "confidence": round(confidence, 2),
            "impact": estimate_impact(category),
            "evidence": doc[:500]
        })

    return opportunities


# ==========================================================
# OLD FUNCTION (Backward Compatibility)
# ==========================================================

def assess_opportunities(
    query="What strategic opportunities should BMW pursue in response to geopolitical risk?",
    top_k=10
):

    results = semantic_search(query, top_k=top_k)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    return assess_opportunities_from_context(
        documents,
        metadatas
    )


if __name__ == "__main__":

    opportunities = assess_opportunities()

    for i, opp in enumerate(opportunities, start=1):

        print(f"\nOpportunity {i}")
        print(f"Title: {opp['title']}")
        print(f"Source: {opp['source']}")
        print(f"Category: {opp['category']}")
        print(f"Impact: {opp['impact']}")
        print(f"Confidence: {opp['confidence']}")
        print(f"Evidence: {opp['evidence'][:250]}")