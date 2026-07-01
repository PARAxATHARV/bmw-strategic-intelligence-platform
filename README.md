# 🚗 BMW Strategic Intelligence Platform

An **Agentic AI Decision Support System** for strategic business intelligence, designed to help executives analyze geopolitical risks, market opportunities, industry trends, and strategic recommendations using Retrieval-Augmented Generation (RAG) and autonomous AI agents.

---

## 📌 Overview

The platform combines semantic retrieval, autonomous planning, specialized analytical tools, and LLM-based reasoning to generate evidence-backed executive recommendations.

Unlike a traditional RAG chatbot, the system follows an **agentic workflow**:

**Goal → Plan → Retrieve → Analyze → Reason → Validate → Report**

---

## 🏗️ System Architecture

![Architecture](assets/architecture.png)

---

## 🚀 Agent Workflow

```text
User Goal
     │
     ▼
Planner Agent
     │
     ▼
Semantic Search
     │
     ▼
Risk Analysis
Opportunity Analysis
Trend Analysis
Sentiment Analysis
     │
     ▼
Reasoning Agent
     │
     ▼
Validation Agent
     │
     ▼
Executive Intelligence Report
```

---

## 🧠 AI Components

### Planner Agent
- Understands the user's objective.
- Generates a dynamic execution plan.
- Selects the analytical tools required for the task.

### Agent Orchestrator
- Coordinates the complete AI workflow.
- Executes tools according to the planner's output.
- Maintains the shared workflow state.

### Shared Agent State
Stores:
- User question
- Execution plan
- Retrieved evidence
- Risk analysis
- Opportunity analysis
- Trend analysis
- Sentiment analysis
- Recommendation
- Validation result

### Reasoning Agent
- Uses **Qwen 2.5 (7B)** via **LangChain + Ollama**.
- Synthesizes structured intelligence into executive recommendations.

### Validation Agent
- Verifies that recommendations are supported by retrieved evidence before presentation.

---

## 🔧 Analytical Tools

The platform includes specialized analytical tools:

- Risk Analysis
- Opportunity Analysis
- Trend Detection
- Sentiment Analysis
- Semantic Retrieval

These tools generate structured intelligence that supports the reasoning process.

---

## 📚 Knowledge Repository

The knowledge repository consists of two layers.

### Raw Knowledge
- RSS News Sources
- SQLite Database

### Semantic Knowledge

Documents are:

- Cleaned
- Chunked
- Embedded using **BAAI/bge-base-en-v1.5**
- Stored in **ChromaDB**

Semantic search retrieves the most relevant evidence for every user query.

---

## 🛠️ Technology Stack

### AI & NLP

- LangChain
- Ollama
- Qwen 2.5 (7B)
- Sentence Transformers
- BAAI/bge-base-en-v1.5
- VADER Sentiment

### Vector Database

- ChromaDB

### Database

- SQLite

### Frontend

- Streamlit

### Programming

- Python

---

## 📂 Project Structure

```text
src/
│
├── agents/
│   ├── planner.py
│   ├── orchestrator.py
│   ├── validator.py
│   └── state.py
│
├── intelligence/
│   ├── risk_engine.py
│   ├── opportunity_engine.py
│   ├── trend_engine.py
│   └── sentiment_engine.py
│
├── llm/
│   ├── qwen_agent.py
│   └── ceo_agent.py
│
├── storage/
│   ├── vector_store.py
│   └── document_loader.py
│
├── processing/
│   ├── cleaner.py
│   └── chunker.py
```

---

## 🎯 Features

- Agentic AI workflow
- Retrieval-Augmented Generation (RAG)
- Semantic Search using ChromaDB
- Autonomous planning
- Evidence-based recommendations
- Geopolitical risk analysis
- Opportunity detection
- Trend analysis
- Sentiment analysis
- Interactive Streamlit dashboard
- Recommendation validation

---

## ▶️ Running the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama serve
```

### Pull Qwen

```bash
ollama pull qwen2.5:7b
```

### Launch Streamlit

```bash
streamlit run app.py
```

---

## 💡 Future Improvements

- LLM-powered analytical tools
- Multi-agent collaboration
- LangGraph workflow execution
- Financial forecasting module
- Real-time news ingestion
- Multi-modal document support

---

## 👨‍💻 Author

**Atharv Sawant**

Master's Student — AI Engineering

Agentic AI • Retrieval-Augmented Generation • NLP • LLM Applications