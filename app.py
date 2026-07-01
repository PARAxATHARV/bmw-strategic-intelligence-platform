import streamlit as st
import pandas as pd

from src.storage.sqlite_store import (
    get_document_count,
    get_source_count,
    get_latest_documents
)

from src.storage.vector_store import semantic_search
from src.intelligence.risk_engine import assess_risks
from src.intelligence.opportunity_engine import assess_opportunities
from src.intelligence.trend_engine import detect_trends
from src.intelligence.recommendation_engine import generate_recommendations
from src.intelligence.sentiment_engine import sentiment_summary
from src.llm.ceo_agent import ceo_brief


st.set_page_config(
    page_title="BMW Strategic Intelligence Platform",
    layout="wide",
    page_icon="🏎️"
)

# ==================================================
# CUSTOM BMW THEME
# ==================================================

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #050505 0%, #0b1623 45%, #111111 100%);
        color: #f5f5f5;
    }

    h1, h2, h3 {
        color: #ffffff;
        font-family: Arial, sans-serif;
    }

    .main-title {
        font-size: 42px;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0px;
    }

    .subtitle {
        font-size: 18px;
        color: #9cc9ff;
        margin-bottom: 30px;
    }

    .metric-card {
        background: rgba(255,255,255,0.06);
        padding: 22px;
        border-radius: 18px;
        border: 1px solid rgba(0,102,177,0.5);
        box-shadow: 0px 4px 20px rgba(0,102,177,0.15);
    }

    .section-card {
        background: rgba(255,255,255,0.05);
        padding: 24px;
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.12);
        margin-bottom: 22px;
    }

    .bmw-blue {
        color: #0066B1;
        font-weight: 700;
    }

    .stButton>button {
        background-color: #0066B1;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 1rem;
        font-weight: 600;
    }

    .stButton>button:hover {
        background-color: #1C69D4;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR CONTROLS
# ==================================================

st.sidebar.title("BMW Intelligence Controls")

engine_choice = st.sidebar.radio(
    "Select Intelligence Module",
    [
        "Executive Overview",
        "Risk Engine",
        "Opportunity Engine",
        "Trend Engine",
        "Sentiment Engine",
        "Semantic Search",
        "Recommendation Engine",
        "CEO Agent",
        "Architecture"
    ]
)

top_k = st.sidebar.slider(
    "Retrieval Depth",
    min_value=3,
    max_value=15,
    value=5
)

show_raw_tables = st.sidebar.toggle(
    "Show Detailed Tables",
    value=True
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Company:** BMW")
st.sidebar.markdown("**System:** Autonomous AI Agent")
st.sidebar.markdown("**Planner:** LangChain + Qwen")
st.sidebar.markdown("**Reasoning:** Qwen 2.5")
st.sidebar.markdown("**Validation:** AI Validator")
st.sidebar.markdown("**Vector Store:** ChromaDB")

st.sidebar.markdown("**Embedding:** BGE")

st.sidebar.markdown("**Vector DB:** ChromaDB")

st.sidebar.markdown("**Sentiment:** VADER")

# ==================================================
# HEADER
# ==================================================

st.markdown('<div class="main-title">BMW Strategic Intelligence Platform</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered geopolitical risk, market sentiment, and executive decision-support system</div>',
    unsafe_allow_html=True
)


# ==================================================
# EXECUTIVE OVERVIEW
# ==================================================

if engine_choice == "Executive Overview":

    st.header("Executive Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Documents", get_document_count())

    with col2:
        st.metric("Sources", get_source_count())

    with col3:
        st.metric("Vector DB", "ChromaDB")

    with col4:
        st.metric("LLM", "Qwen 2.5")

    st.markdown("---")

    st.subheader("Latest Intelligence")

    latest_docs = get_latest_documents()

    df_latest = pd.DataFrame(
        latest_docs,
        columns=["Title", "Source", "Date", "URL"]
    )

    st.dataframe(df_latest, use_container_width=True)

    st.subheader("Quick System Summary")

    st.info(
        """
        This platform collects BMW-related geopolitical and automotive intelligence,
        processes it using NLP, indexes it in ChromaDB using BGE embeddings,
        and generates strategic recommendations using Qwen 2.5 through Ollama.
        """
    )


# ==================================================
# RISK ENGINE
# ==================================================

elif engine_choice == "Risk Engine":

    st.header("Risk Engine")

    st.markdown("Detects geopolitical, regulatory, supply-chain, and market risks.")

    risks = assess_risks(top_k=top_k)
    risk_df = pd.DataFrame(risks)

    if show_raw_tables:
        st.dataframe(
            risk_df[["title", "category", "confidence", "source"]],
            use_container_width=True
        )

    st.subheader("Risk Category Distribution")

    if not risk_df.empty:
        risk_counts = risk_df["category"].value_counts()
        st.bar_chart(risk_counts)

    st.subheader("Risk Evidence")

    for _, row in risk_df.iterrows():
        with st.expander(row["title"]):
            st.write(f"**Category:** {row['category']}")
            st.write(f"**Confidence:** {row['confidence']}")
            st.write(f"**Source:** {row['source']}")
            st.write(row["evidence"])


# ==================================================
# OPPORTUNITY ENGINE
# ==================================================

elif engine_choice == "Opportunity Engine":

    st.header("Opportunity Engine")

    st.markdown("Identifies strategic opportunities from retrieved intelligence.")

    opportunities = assess_opportunities(top_k=top_k)
    opp_df = pd.DataFrame(opportunities)

    if show_raw_tables:
        st.dataframe(
            opp_df[["title", "category", "impact", "confidence"]],
            use_container_width=True
        )

    st.subheader("Opportunity Impact Distribution")

    if not opp_df.empty:
        impact_counts = opp_df["impact"].value_counts()
        st.bar_chart(impact_counts)

    for _, row in opp_df.iterrows():
        with st.expander(row["title"]):
            st.write(f"**Category:** {row['category']}")
            st.write(f"**Impact:** {row['impact']}")
            st.write(f"**Confidence:** {row['confidence']}")
            st.write(row["evidence"])


# ==================================================
# TREND ENGINE
# ==================================================

elif engine_choice == "Trend Engine":

    st.header("Trend Engine")

    st.markdown("Tracks recurring strategic topics across collected intelligence.")

    trends = detect_trends()
    trend_df = pd.DataFrame(trends)

    st.dataframe(trend_df, use_container_width=True)

    if not trend_df.empty:
        st.subheader("Trend Mentions")
        st.bar_chart(trend_df.set_index("topic")["mentions"])

        st.subheader("Trend Confidence")
        st.bar_chart(trend_df.set_index("topic")["confidence"])


# ==================================================
# SENTIMENT ENGINE
# ==================================================

elif engine_choice == "Sentiment Engine":

    st.header("Market Sentiment Engine")

    st.markdown("Uses VADER sentiment analysis to classify BMW-related news perception.")

    sentiment = sentiment_summary()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Positive", sentiment["positive"])

    with col2:
        st.metric("Negative", sentiment["negative"])

    with col3:
        st.metric("Neutral", sentiment["neutral"])

    with col4:
        st.metric("Total", sentiment["total_documents"])

    sentiment_df = pd.DataFrame({
        "Sentiment": ["Positive", "Negative", "Neutral"],
        "Count": [
            sentiment["positive"],
            sentiment["negative"],
            sentiment["neutral"]
        ]
    })

    st.subheader("Sentiment Distribution")
    st.bar_chart(sentiment_df.set_index("Sentiment"))


# ==================================================
# SEMANTIC SEARCH
# ==================================================

elif engine_choice == "Semantic Search":

    st.header("Semantic Intelligence Search")

    st.markdown(
        """
        This module demonstrates semantic retrieval using BGE embeddings and ChromaDB.
        It retrieves documents by meaning, not keyword matching.
        """
    )

    semantic_query = st.text_input(
        "Ask a semantic intelligence question",
        "What are BMW's risks in China?"
    )

    if st.button("Run Semantic Search"):

        with st.spinner("Searching ChromaDB using semantic similarity..."):
            results = semantic_search(
                semantic_query,
                top_k=top_k
            )

        documents = results["documents"][0]
        metadata = results["metadatas"][0]

        for i, doc in enumerate(documents):
            with st.expander(f"Semantic Result {i + 1}"):
                st.write(f"**Title:** {metadata[i].get('title', 'Unknown')}")
                st.write(f"**Source:** {metadata[i].get('source', 'Unknown')}")
                st.write("**Retrieved Evidence:**")
                st.write(doc)


# ==================================================
# RECOMMENDATION ENGINE
# ==================================================

elif engine_choice == "Recommendation Engine":

    st.header("Strategic Recommendation Engine")

    st.markdown("Combines risk, opportunity, and trend intelligence into strategic actions.")

    recommendations = generate_recommendations()

    for rec in recommendations:
        with st.expander(rec["recommendation"]):
            st.write(f"**Priority:** {rec['priority']}")
            st.write(f"**Expected Impact:** {rec['expected_impact']}")
            st.write(f"**Risk Level:** {rec['risk_level']}")
            st.write(f"**Confidence:** {rec['confidence']}")

            st.write("**Supporting Evidence:**")
            for evidence in rec["supporting_evidence"]:
                st.write(f"- {evidence}")


# ==================================================
# CEO AGENT
# ==================================================

elif engine_choice == "CEO Agent":

    st.header("BMW CEO Strategic Agent")

    st.markdown(
        """
        Ask executive-level strategic questions. The system retrieves relevant BMW intelligence
        from ChromaDB and generates answers using Qwen 2.5.
        """
    )

    question = st.text_area(
        "Ask the CEO Agent",
        "How can BMW improve sales next year?"
    )

    if st.button("Generate CEO Briefing"):

        with st.spinner("Retrieving intelligence and generating CEO briefing..."):
            answer = ceo_brief(question)

        st.success("CEO Briefing Generated")
        st.markdown(answer)


# ==================================================
# ARCHITECTURE
# ==================================================

elif engine_choice == "Architecture":

    st.title("🏗️ BMW Strategic Intelligence Platform")
    st.subheader("Agentic AI System Architecture")

    st.info(
        "This architecture demonstrates the complete Agentic AI workflow "
        "implemented in the BMW Strategic Intelligence Platform."
    )

    st.image(
        "assets/architecture.png",
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Agent Workflow")

    st.success("""
Goal → Plan → Retrieve → Analyze → Reason → Recommend → Validate
""")

    st.markdown("""
### Workflow Explanation

1. **Goal**
   - User submits a strategic business question.

2. **Plan**
   - Planner Agent creates a dynamic execution plan using LangChain and Qwen.

3. **Retrieve**
   - Semantic Search retrieves relevant evidence from the ChromaDB knowledge repository.

4. **Analyze**
   - Specialized analytical engines evaluate:
     - Risk
     - Opportunity
     - Trends
     - Sentiment

5. **Reason**
   - The Reasoning Agent synthesizes all analytical outputs into strategic recommendations.

6. **Validate**
   - The Validation Agent verifies that recommendations are supported by retrieved evidence.

7. **Report**
   - The validated executive intelligence report is displayed in the Streamlit dashboard.
    """)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Knowledge Repository")

        st.write("• RSS News Sources")
        st.write("• SQLite Database")
        st.write("• Text Cleaning")
        st.write("• Document Chunking")
        st.write("• BGE Embeddings")
        st.write("• ChromaDB")

    with col2:

        st.markdown("### AI Components")

        st.write("• Planner Agent")
        st.write("• Agent Orchestrator")
        st.write("• Shared Agent State")
        st.write("• Reasoning Agent")
        st.write("• Validation Agent")
        st.write("• LangChain + Ollama + Qwen 2.5")