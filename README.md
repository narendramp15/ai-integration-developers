# AI Integration for Developers – Production AI Support Bot

A production-style AI customer support assistant using:

- OpenAI API
- LangChain
- RAG (Retrieval Augmented Generation)
- Chroma Vector Database
- FastAPI backend
- Simple Chat UI
- Docker deployment

This repository accompanies the ebook **AI Integration for Developers**.

---

## Features

• AI customer support chatbot  
• Document search using vector embeddings  
• Order lookup tool  
• REST API with FastAPI  
• Modular agent architecture  
• Production-ready project structure

---

## Architecture

User → Web UI → FastAPI → AI Agent

Agent Tools:
- Knowledge Base Search (RAG)
- Order Lookup Service

---

## Quick Start

```bash
git clone https://github.com/yourname/ai-integration-developers.git
cd ai-integration-developers

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create `.env` file

```
OPENAI_API_KEY=your_api_key
```

Run server

```
uvicorn app.api.main:app --reload
```

---

## Docker

```
docker build -t ai-support-bot .
docker run -p 8000:8000 ai-support-bot
```

---

## API

POST `/chat`

Example:

```json
{
  "message": "Where is my order ORD-1001?"
}
```

---

## License

MIT License