from src.llm.qwen_agent import ask_qwen


def validate_recommendation(question, evidence, recommendation):
    validation_prompt = f"""
You are a BMW recommendation validation agent.

Your task is to validate whether the recommendation is supported by the evidence.

Question:
{question}

Evidence:
{evidence}

Recommendation:
{recommendation}

Evaluate using this format:

Validation Status: PASS or FAIL

Reason:
Explain briefly whether the recommendation is supported by the evidence.

Missing Evidence:
Mention anything missing or say "None".

Improvement:
If validation fails, suggest how the recommendation should be improved.
"""

    validation_result = ask_qwen(
        context=evidence,
        question=validation_prompt
    )

    status = "PASS"

    if "FAIL" in validation_result.upper():
        status = "FAIL"

    return {
        "status": status,
        "details": validation_result
    }