# Enterprise Multi-Agent Task Automation System

An Agentic AI platform where multiple specialized AI agents collaborate to complete complex business tasks autonomously. Built with **LangGraph, FastAPI, React, and ChromaDB**.

![System Architecture](https://placehold.co/800x400/1e293b/ffffff?text=Enterprise+Multi-Agent+System+Architecture)

## Features

- **Multi-Agent Orchestration**: A LangGraph state machine orchestrating a Planner, Researcher, Analyst, Writer, and Reviewer.
- **RAG Pipeline**: Upload PDFs into a ChromaDB vector store for semantic context retrieval by the Research agent.
- **Real-Time Monitoring**: A modern React/TailwindCSS frontend to visualize the agent workflow.
- **Containerized**: Fully deployable via Docker and Docker Compose.

## Architecture

The system is split into two main services:
1. **Backend (FastAPI)**: Exposes REST APIs for document upload, task management, and LangGraph execution. Connects to PostgreSQL for state persistence and ChromaDB for vector storage.
2. **Frontend (React + Vite)**: A Single Page Application (SPA) providing a dashboard, knowledge base uploader, and live agent monitor.

### Agent Workflow (LangGraph)
1. **Planner**: Breaks down the user objective into sub-steps.
2. **Researcher**: Queries ChromaDB for semantic chunks related to the request.
3. **Analyst**: Synthesizes the raw research data into structured insights.
4. **Writer**: Drafts a comprehensive Markdown report based on the insights.
5. **Reviewer**: Evaluates the draft. If rejected, it routes back to the Writer. If approved, it outputs the final report.

## Tech Stack

- **Backend**: Python 3.11, FastAPI, LangGraph, LangChain, OpenAI API, SQLAlchemy, PostgreSQL, ChromaDB
- **Frontend**: React 18, Vite, TypeScript, TailwindCSS, Lucide Icons, React Router
- **Deployment**: Docker, Docker Compose

## Quick Start

### 1. Prerequisites
- Docker and Docker Compose installed.
- An OpenAI API Key.

### 2. Setup Environment Variables
Copy the `.env.example` file to `.env` and configure your API keys:
```bash
cp .env.example .env
```
Ensure you add your `OPENAI_API_KEY` to the `.env` file.

### 3. Deploy locally
Build and start the containers using Docker Compose:
```bash
docker-compose up --build -d
```

### 4. Access the Application
- **Frontend Dashboard**: http://localhost:3000
- **Backend API Docs**: http://localhost:8080/docs
- **ChromaDB**: http://localhost:8000

## API Endpoints

- `POST /api/tasks/`: Submit a new task for the agents.
- `GET /api/tasks/{id}`: Poll for real-time task status.
- `GET /api/tasks/{id}/result`: Retrieve the final output.
- `POST /api/documents/upload`: Upload PDFs to ChromaDB.
- `GET /api/documents/`: List ingested documents.

## Directory Structure
- `/backend`: FastAPI application, LangGraph agents, RAG setup.
- `/frontend`: React application.
- `/docker`: Dockerfiles.
- `/docs`: Additional documentation.
- `/tests`: Pytest suite.
