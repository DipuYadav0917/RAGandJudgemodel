JUDGE_PROMPT = """
You are an expert AI evaluator.

Evaluate the answer below.

Question:
{question}

Answer:
{answer}

Give scores from 0 to 10.

Return ONLY this JSON.

{{
    "correctness": 9,
    "clarity": 8,
    "relevance": 9,
    "overall": 9
}}

Do not explain.
Do not write markdown.
Do not write Python code.
Only return JSON.
"""