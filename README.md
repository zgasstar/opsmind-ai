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
├── backend/
│   ├── core/
│   ├── modules/
│   │   ├── chat/
│   │   └── documents/
│   ├── experiments/
│   └── main.py
├── frontend/
├── docs/
├── .env.example
├── .gitignore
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
git clone https://github.com/YOUR_USERNAME/opsmind-ai.git
cd opsmind-ai
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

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

Start the PostgreSQL and pgvector services using Docker.

Follow the database configuration provided in the project documentation.

### 5. Run the Backend

From the backend directory:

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

### 6. Run the Frontend

Open another terminal:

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
