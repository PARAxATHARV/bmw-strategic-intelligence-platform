import streamlit as st

from src.llm.ceo_agent import ceo_brief

st.set_page_config(
    page_title="BMW CEO Agent",
    page_icon="🤖"
)

st.title("🤖 BMW CEO Strategic Agent")

st.markdown(
    "Ask strategic questions about BMW risks, opportunities, sales, markets, and geopolitical developments."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask the CEO Agent..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    history = ""

    for message in st.session_state.messages[-6:]:
        history += (
            f"{message['role']}: "
            f"{message['content']}\n"
        )

    with st.chat_message("assistant"):

        with st.spinner("Analyzing BMW intelligence..."):

           answer = ceo_brief(
           prompt,
           history

)

        st.markdown(answer)
        with st.expander("🤖 Agent Execution Workflow"):

         st.markdown("""
### Autonomous AI Workflow

✅ Goal Identified

↓

✅ Planning Agent

↓

✅ Semantic Retrieval

↓

✅ Risk Analysis

↓

✅ Opportunity Analysis

↓

✅ Trend Analysis

↓

✅ Sentiment Analysis

↓

✅ Strategic Reasoning

↓

✅ Validation Agent

↓

✅ Executive Recommendation
""")

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )