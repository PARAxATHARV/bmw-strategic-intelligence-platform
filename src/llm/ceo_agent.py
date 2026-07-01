from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT))

from src.agents.orchestrator import run_agent


def ceo_brief(question, history=""):

    full_question = f"""
Previous Conversation:

{history}

Current Question:

{question}
"""

    state = run_agent(full_question)

    return state.final_response


if __name__ == "__main__":

    answer = ceo_brief(
        "How should BMW respond to Chinese EV manufacturers?"
    )

    print(answer)