from src.agents.state import AgentState
from src.agents.planner import create_plan
from src.agents.validator import validate_recommendation

from src.storage.vector_store import semantic_search

from src.intelligence.risk_engine import assess_risks_from_context
from src.intelligence.opportunity_engine import assess_opportunities_from_context
from src.intelligence.trend_engine import detect_trends_from_context
from src.intelligence.sentiment_engine import analyze_sentiment_from_context

from src.llm.qwen_agent import ask_qwen


def semantic_search_step(state: AgentState):
    results = semantic_search(state.question, top_k=5)
    state.documents = results["documents"][0]
    state.metadatas = results["metadatas"][0]
    return state


def risk_analysis_step(state: AgentState):
    state.risks = assess_risks_from_context(
        state.documents,
        state.metadatas
    )
    return state


def opportunity_analysis_step(state: AgentState):
    state.opportunities = assess_opportunities_from_context(
        state.documents,
        state.metadatas
    )
    return state


def trend_analysis_step(state: AgentState):
    state.trends = detect_trends_from_context(
        state.documents
    )
    return state


def sentiment_analysis_step(state: AgentState):
    state.sentiment = analyze_sentiment_from_context(
        state.documents
    )
    return state


def build_context(state: AgentState):
    context = ""

    context += "QUESTION:\n"
    context += state.question + "\n\n"

    context += "EXECUTION PLAN:\n"
    context += str(state.plan) + "\n\n"

    context += "RISKS:\n"
    for risk in state.risks:
        context += (
            f"- {risk['category']} | "
            f"Confidence: {risk['confidence']} | "
            f"Title: {risk['title']} | "
            f"Source: {risk['source']} | "
            f"Evidence: {risk['evidence']}\n"
        )

    context += "\nOPPORTUNITIES:\n"
    for opp in state.opportunities:
        context += (
            f"- {opp['category']} | "
            f"Impact: {opp['impact']} | "
            f"Confidence: {opp['confidence']} | "
            f"Title: {opp['title']} | "
            f"Source: {opp['source']} | "
            f"Evidence: {opp['evidence']}\n"
        )

    context += "\nTRENDS:\n"
    for trend in state.trends:
        context += (
            f"- {trend['topic']} | "
            f"Mentions: {trend['mentions']} | "
            f"Strength: {trend['trend_strength']} | "
            f"Confidence: {trend['confidence']}\n"
        )

    context += "\nSENTIMENT:\n"
    if state.sentiment:
        context += (
            f"Positive: {state.sentiment.get('positive', 0)} | "
            f"Negative: {state.sentiment.get('negative', 0)} | "
            f"Neutral: {state.sentiment.get('neutral', 0)} | "
            f"Total: {state.sentiment.get('total_documents', 0)}\n"
        )
    else:
        context += "No sentiment analysis selected.\n"

    context += "\nRETRIEVED EVIDENCE:\n"
    for i, doc in enumerate(state.documents):
        meta = state.metadatas[i] if i < len(state.metadatas) else {}

        context += (
            f"\nEvidence {i + 1}\n"
            f"Title: {meta.get('title', 'Unknown')}\n"
            f"Source: {meta.get('source', 'Unknown')}\n"
            f"URL: {meta.get('url', '')}\n"
            f"Text: {doc}\n"
        )

    return context


def reasoning_step(state: AgentState):
    context = build_context(state)

    reasoning_prompt = f"""
You are BMW's Strategic Intelligence Reasoning Agent.

Use the provided evidence and analysis to answer the user's goal.

You must produce:

1. Executive Summary
2. Key Risks
3. Strategic Opportunities
4. Recommended Actions
5. Supporting Evidence
6. Final Strategic Decision

Rules:
- Use only the provided evidence.
- Do not invent facts.
- Make recommendations specific to BMW.
- Explain why each recommendation is useful.
- Mention evidence sources where available.

User Goal:
{state.question}
"""

    state.recommendation = ask_qwen(
        context=context,
        question=reasoning_prompt
    )

    return state


def validation_step(state: AgentState):
    context = build_context(state)

    state.validation = validate_recommendation(
        question=state.question,
        evidence=context,
        recommendation=state.recommendation
    )

    return state


TOOLS = {
    "semantic_search": semantic_search_step,
    "risk_analysis": risk_analysis_step,
    "opportunity_analysis": opportunity_analysis_step,
    "trend_analysis": trend_analysis_step,
    "sentiment_analysis": sentiment_analysis_step,
    "reasoning": reasoning_step,
    "validation": validation_step,
}


def normalize_plan(plan):
    if not isinstance(plan, dict):
        return {
            "goal": "Strategic intelligence analysis",
            "steps": [
                "semantic_search",
                "risk_analysis",
                "opportunity_analysis",
                "trend_analysis",
                "sentiment_analysis",
                "reasoning",
                "validation",
            ],
        }

    steps = plan.get("steps", [])

    if "semantic_search" not in steps:
        steps.insert(0, "semantic_search")

    if "reasoning" not in steps:
        steps.append("reasoning")

    if "validation" not in steps:
        steps.append("validation")

    cleaned_steps = []

    for step in steps:
        if step in TOOLS and step not in cleaned_steps:
            cleaned_steps.append(step)

    return {
        "goal": plan.get("goal", "Strategic intelligence analysis"),
        "steps": cleaned_steps,
    }


def run_agent(question: str):
    state = AgentState()
    state.question = question

    print("=" * 70)
    print("BMW AGENT STARTED")
    print("=" * 70)

    print("Step 1: Planning")
    raw_plan = create_plan(question)
    state.plan = normalize_plan(raw_plan)

    print("Execution Plan:")
    print(state.plan)

    for step in state.plan["steps"]:
        print(f"Executing: {step}")
        tool_function = TOOLS.get(step)

        if tool_function:
            state = tool_function(state)

    if state.validation.get("status") == "FAIL":
        print("Validation failed. Regenerating improved recommendation...")

        repair_context = build_context(state)

        repair_prompt = f"""
The previous recommendation failed validation.

Validation details:
{state.validation.get("details", "")}

Improve the recommendation so that it is fully supported by the evidence.

User Goal:
{state.question}
"""

        state.recommendation = ask_qwen(
            context=repair_context,
            question=repair_prompt
        )

        state = validation_step(state)

    state.final_response = f"""
# BMW Agentic Strategic Intelligence Report

## Goal

{state.plan.get("goal", state.question)}

---

## Agent Execution Plan

{chr(10).join([f"{i + 1}. {step}" for i, step in enumerate(state.plan["steps"])])}

---

## Final Strategic Recommendation

{state.recommendation}

---

## Validation Result

**Status:** {state.validation.get("status", "UNKNOWN")}

{state.validation.get("details", "")}
"""

    print("=" * 70)
    print("BMW AGENT COMPLETED")
    print("=" * 70)

    return state


if __name__ == "__main__":
    result = run_agent(
        "How should BMW respond to increasing competition from Chinese EV manufacturers?"
    )

    print(result.final_response)