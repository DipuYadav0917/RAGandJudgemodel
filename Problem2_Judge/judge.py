import requests
import json
from prompts import JUDGE_PROMPT


def judge_answer(question, answer):
    prompt = JUDGE_PROMPT.format(
        question=question,
        answer=answer
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        }
    )

    result = response.json()["response"]

    try:
        return json.loads(result)
    except Exception:
        return {
            "error": "Invalid JSON",
            "raw_response": result
        }