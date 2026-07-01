import json

from src.llm.qwen_agent import ask_qwen


def create_plan(question: str):

    planner_prompt = f"""
You are the Planning Agent inside BMW's Strategic Intelligence Platform.

Your ONLY task is to create an execution plan.

Available tools:

semantic_search
risk_analysis
opportunity_analysis
trend_analysis
sentiment_analysis
reasoning
validation

Rules:

1. Select ONLY the tools required.

2. Always begin with semantic_search.

3. Always finish with validation.

4. Return ONLY valid JSON.

Format:

{{
    "goal":"...",
    "steps":[
        "semantic_search",
        "risk_analysis",
        "reasoning",
        "validation"
    ]
}}

Question:

{question}
"""

    response = ask_qwen(
        context="",
        question=planner_prompt
    )

    try:
        return json.loads(response)

    except Exception:

        return {

            "goal": question,

            "steps": [

                "semantic_search",

                "risk_analysis",

                "opportunity_analysis",

                "trend_analysis",

                "sentiment_analysis",

                "reasoning",

                "validation"

            ]
        }


if __name__ == "__main__":

    plan = create_plan(
        "How should BMW respond to Chinese EV manufacturers?"
    )

    print(plan)