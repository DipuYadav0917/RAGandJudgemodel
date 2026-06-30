# Cost-Efficient RAG Application

## Overview

This project implements a Retrieval-Augmented Generation (RAG) application using ChromaDB as the vector database, Sentence Transformers for embeddings, Ollama (Llama 3.2) as the local LLM, and FastAPI for serving question-answering requests.

The application ingests PDF documents, generates embeddings, stores them in a vector database, retrieves the most relevant chunks for a user query, and generates answers grounded in the retrieved context.

---

## Features

- PDF document ingestion
- Automatic text chunking
- Sentence Transformer embeddings (all-MiniLM-L6-v2)
- ChromaDB persistent vector database
- Semantic similarity search
- Local LLM using Ollama (Llama 3.2)
- FastAPI REST API
- Resume-based question answering

---

## Technologies Used

- Python 3.14
- FastAPI
- ChromaDB
- Sentence Transformers
- Ollama
- LangChain Community
- LangChain Text Splitters

---

## Project Structure

```
Problem1_RAG
│
├── app.py
├── ingest.py
├── query.py
├── requirements.txt
├── README.md
├── .env
├── data/
│   └── sample.pdf
├── chroma_db/
└── venv/
```

---

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

Windows:

```bash
.\venv\Scripts\Activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

Download the model:

```bash
ollama pull llama3.2
```

---

## Running the Project

### Step 1 – Ingest PDF

Place your PDF inside:

```
data/sample.pdf
```

Run:

```bash
python ingest.py
```

---

### Step 2 – Run FastAPI

```bash
uvicorn app:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## Example Questions

- What are my skills?
- List all projects in my resume.
- What programming languages do I know?
- What is my education?
- Which technologies have I worked with?

---

## Architecture

```
PDF
 │
 ▼
PyPDFLoader
 │
 ▼
Text Chunking
 │
 ▼
Sentence Transformer
 │
 ▼
ChromaDB
 │
 ▼
Top-K Retrieval
 │
 ▼
Ollama (Llama 3.2)
 │
 ▼
FastAPI Response
```

---

## Author

Diyanchander Singh
