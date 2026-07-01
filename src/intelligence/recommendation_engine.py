from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.intelligence.risk_engine import assess_risks
from src.intelligence.opportunity_engine import assess_opportunities
from src.intelligence.trend_engine import detect_trends


def generate_recommendations():
    risks = assess_risks(top_k=5)
    opportunities = assess_opportunities(top_k=5)
    trends = detect_trends()

    recommendations = []

    recommendations.append({
        "recommendation": "Reduce BMW’s exposure to China-related market and trade risks.",
        "priority": "High",
        "expected_impact": "Improves resilience against China market slowdown, tariff uncertainty, and geopolitical disruption.",
        "risk_level": "Medium",
        "supporting_evidence": [
            risks[0]["title"],
            risks[1]["title"],
            trends[1]["topic"] if len(trends) > 1 else "China Risk"
        ],
        "confidence": 0.87
    })

    recommendations.append({
        "recommendation": "Accelerate European EV and battery supply chain localization.",
        "priority": "High",
        "expected_impact": "Reduces supply chain dependency and strengthens BMW’s position in the European EV market.",
        "risk_level": "Medium",
        "supporting_evidence": [
            opportunities[0]["title"],
            opportunities[1]["title"],
            trends[2]["topic"] if len(trends) > 2 else "EU Tariffs"
        ],
        "confidence": 0.84
    })

    recommendations.append({
        "recommendation": "Strengthen competitive response against Chinese EV manufacturers.",
        "priority": "High",
        "expected_impact": "Protects BMW’s premium market position and improves competitiveness in EV segments.",
        "risk_level": "High",
        "supporting_evidence": [
            trends[0]["topic"],
            risks[2]["title"],
            opportunities[2]["title"]
        ],
        "confidence": 0.82
    })

    return recommendations


if __name__ == "__main__":
    recommendations = generate_recommendations()

    for i, rec in enumerate(recommendations, start=1):
        print(f"\nRecommendation {i}")
        print(f"Action: {rec['recommendation']}")
        print(f"Priority: {rec['priority']}")
        print(f"Expected Impact: {rec['expected_impact']}")
        print(f"Risk Level: {rec['risk_level']}")
        print(f"Confidence: {rec['confidence']}")
        print("Evidence:")
        for evidence in rec["supporting_evidence"]:
            print(f"- {evidence}")