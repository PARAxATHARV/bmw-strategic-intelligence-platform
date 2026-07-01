from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

# ==========================================================
# Qwen LLM via LangChain + Ollama
# ==========================================================

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0.3,
)


def ask_qwen(context: str, question: str) -> str:
    """
    General-purpose LLM interface used throughout the agent.
    """

    messages = [
        SystemMessage(
            content="""
You are BMW's Strategic Intelligence AI Agent.

Your responsibilities are:

- Think strategically.
- Use ONLY the provided evidence.
- Never invent facts.
- Produce executive-level recommendations.
- Explain your reasoning clearly.
"""
        ),
        HumanMessage(
            content=f"""
Context:

{context}

Question:

{question}
"""
        ),
    ]

    response = llm.invoke(messages)

    return response.content


if __name__ == "__main__":

    answer = ask_qwen(
        context="BMW faces increasing EV competition from China.",
        question="How should BMW respond?"
    )

    print(answer)