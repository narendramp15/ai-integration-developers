# AI Integration for Developers – Example Project

Production-style **AI Customer Support Bot** built with:

- OpenAI API
- LangChain
- FastAPI
- RAG (Retrieval-Augmented Generation)
- Vector Database (Chroma)

This repository accompanies the ebook **AI Integration for Developers**.

## Features

- Chat API using FastAPI
- RAG pipeline for product documentation
- Order lookup tool
- Conversation memory
- Modular architecture

## Architecture

User → FastAPI API → AI Agent → Tools

Tools include:
- Knowledge base search (vector DB)
- Order lookup

## Installation

```bash
git clone https://github.com/yourname/ai-integration-developers.git
cd ai-integration-developers

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create `.env` file:

```
OPENAI_API_KEY=your_api_key
```

Run server:

```
uvicorn app.api.main:app --reload
```

API endpoint:

```
POST /chat
{
  "message": "Where is my order ORD-001?"
}
```

## License

MIT License