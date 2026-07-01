from langchain_core.tools import tool

from src.storage.vector_store import semantic_search

from src.intelligence.risk_engine import assess_risks_from_context
from src.intelligence.opportunity_engine import assess_opportunities_from_context
from src.intelligence.trend_engine import detect_trends_from_context
from src.intelligence.sentiment_engine import analyze_sentiment_from_context

from src.agents.state import AgentState


# ==========================================================
# Semantic Search Tool
# ==========================================================

@tool
def semantic_search_tool(state: AgentState):

    """
    Retrieve evidence from ChromaDB.
    """

    results = semantic_search(
        state.question,
        top_k=5
    )

    state.documents = results["documents"][0]
    state.metadatas = results["metadatas"][0]

    return "Semantic evidence retrieved."


# ==========================================================
# Risk Tool
# ==========================================================

@tool
def risk_analysis_tool(state: AgentState):

    """
    Analyze geopolitical risks.
    """

    state.risks = assess_risks_from_context(
        state.documents,
        state.metadatas
    )

    return "Risk analysis completed."


# ==========================================================
# Opportunity Tool
# ==========================================================

@tool
def opportunity_analysis_tool(state: AgentState):

    """
    Analyze strategic opportunities.
    """

    state.opportunities = assess_opportunities_from_context(
        state.documents,
        state.metadatas
    )

    return "Opportunity analysis completed."


# ==========================================================
# Trend Tool
# ==========================================================

@tool
def trend_analysis_tool(state: AgentState):

    """
    Analyze market trends.
    """

    state.trends = detect_trends_from_context(
        state.documents
    )

    return "Trend analysis completed."


# ==========================================================
# Sentiment Tool
# ==========================================================

@tool
def sentiment_analysis_tool(state: AgentState):

    """
    Analyze market sentiment.
    """

    state.sentiment = analyze_sentiment_from_context(
        state.documents
    )

    return "Sentiment analysis completed."