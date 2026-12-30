# OpsMind AI

**AI-Powered Assistant for Operational Knowledge and Automation**

OpsMind AI is a personal AI application project designed to help users access operational knowledge, interact with documents, and retrieve relevant information through natural language conversations.

The project explores the integration of Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), vector databases, and automation capabilities to build an intelligent assistant.

> This project is currently under active development.

## Project Objectives

The main objectives of OpsMind AI are:

- Build an AI-powered assistant capable of understanding and responding to user queries.
- Implement Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents.
- Explore semantic search using embedding models and vector databases.
- Develop a modular backend architecture for AI application development.
- Integrate AI capabilities with automation workflows and external tools.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | Next.js |
| Database | PostgreSQL |
| Vector Database | PostgreSQL + pgvector |
| Embedding Model | BAAI/bge-m3 |
| LLM | OpenAI-compatible API |
| Containerization | Docker |

## System Architecture

```text
                User
                  |
                  v
              Next.js
                  |
                  v
               FastAPI
                  |
          +-------+-------+
          |       |       |
          v       v       v
      PostgreSQL  LLM   RAG Pipeline
                          |
                    +-----+-----+
                    |           |
                    v           v
                Embedding   pgvector
                  Model     Search
```

## Project Structure

```text
opsmind-ai/
├── core/                 # Database engine & session
├── modules/
│   ├── chat/             # Chat sessions, messages, LLM service
│   └── documents/        # Document & chunk models (pgvector)
├── experiments/          # Embedding, chunking & retrieval experiments
├── frontend/             # Next.js (planned)
├── docs/
│   └── LEARNING_LOG.md   # Daily development log
├── migrations/           # Alembic database migrations
├── main.py               # FastAPI entrypoint
├── requirements.txt
├── .env.example
└── README.md
```

*The structure may evolve as the project develops.*

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.12+
- Node.js and npm
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/zgasstar/opsmind-ai.git
cd opsmind-ai
```

### 2. Backend Setup

Create and activate a virtual environment.

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file based on `.env.example` and configure the required environment variables.

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the configuration with your own database credentials and LLM provider settings.

### 4. Database Setup

Start PostgreSQL with pgvector using Docker:

```bash
docker run -d --name opsmind-db \
  -e POSTGRES_USER=opsmind \
  -e POSTGRES_PASSWORD=opsmind \
  -e POSTGRES_DB=opsmind \
  -p 5432:5432 \
  pgvector/pgvector:pg16
```

Run the migrations (creates the `vector` extension, the `chat` and `rag` schemas, and all tables):

```bash
alembic upgrade head
```

After changing a model, create and apply a new migration:

```bash
alembic revision --autogenerate -m "describe your change"
# review the generated file in migrations/versions/ before applying
alembic upgrade head
```

### 5. Run the Backend

From the project root:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

### 6. Run the Frontend (planned)

> The frontend is not implemented yet. Once available, open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at:

```text
http://localhost:3000
```

## Current Development Progress

- [x] FastAPI chatbot backend
- [x] LLM integration
- [x] Chat session and message persistence
- [x] PostgreSQL database integration
- [x] BGE-M3 embedding experimentation
- [x] Semantic search and chunking experiments
- [x] Document and document chunk database models
- [ ] Document upload API
- [ ] Document parsing and processing
- [ ] Embedding generation pipeline
- [ ] Vector similarity search
- [ ] RAG implementation
- [ ] Frontend integration
- [ ] Tool calling and automation integration

## License

This project is currently intended as a personal portfolio and learning project. License terms will be added when the distribution terms are finalized.
