# Problem 2 - LLM-as-Judge Evaluation Pipeline

## Overview

This project implements a simple LLM-as-Judge evaluation pipeline using FastAPI and Ollama (Llama 3.2). It evaluates answers based on predefined criteria and returns structured JSON scores.

## Features

- FastAPI REST API
- Ollama Llama 3.2 integration
- Prompt-based evaluation
- Structured JSON output
- Invalid JSON handling

## Requirements

- Python 3.10+
- Ollama
- Llama 3.2 model

## Installation

```bash
pip install -r requirements.txt
```

## Run Ollama

```bash
ollama serve
```

## Run API

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## Example Request

```json
{
  "question": "What is the capital of France?",
  "answer": "Paris"
}
```

## Example Response

```json
{
  "correctness": 9,
  "clarity": 8,
  "relevance": 9,
  "overall": 9
}
```

## Project Structure

```
Problem2_Judge/
│── app.py
│── judge.py
│── prompts.py
│── evaluator.py
│── requirements.txt
│── README.md
```