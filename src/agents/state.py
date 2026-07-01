from dataclasses import dataclass, field


@dataclass
class AgentState:

    # User Goal
    question: str = ""

    # Planner Output
    plan: str = ""

    # Retrieved Evidence
    documents: list = field(default_factory=list)
    metadatas: list = field(default_factory=list)

    # Analysis Results
    risks: list = field(default_factory=list)
    opportunities: list = field(default_factory=list)
    trends: list = field(default_factory=list)
    sentiment: dict = field(default_factory=dict)

    # Generated Recommendation
    recommendation: str = ""

    # Validation
    validation: dict = field(default_factory=dict)

    # Final Answer
    final_response: str = ""