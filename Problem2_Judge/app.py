from fastapi import FastAPI
from pydantic import BaseModel
from judge import judge_answer

app = FastAPI(title="LLM-as-Judge API")


class JudgeRequest(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {"message": "LLM Judge Running"}


@app.post("/judge")
def judge(request: JudgeRequest):
    result = judge_answer(
        request.question,
        request.answer
    )

    return result