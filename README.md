# Agentic Career Coach (ACC)

## Overview

The Agentic Career Coach (ACC) is a multi-agent internship search assistant built on Google Cloud Platform.

The system demonstrates:
- Agent-to-Agent (A2A) communication
- MCP (Model Context Protocol)
- JSON-RPC style interactions
- Server-Sent Events (SSE)
- Firestore persistence
- Cloud Run deployment

---

## Architecture

User
↓
Lead-Orchestrator (Supervisor Agent)
↓ A2A Delegation
Career-Specialist (Worker Agent)
↓ MCP over SSE
Cloud Run MCP Server
↓
Cloud Firestore

---

## Components

### Supervisor Agent
- Handles user requests
- Delegates tasks
- Combines responses

### Specialist Agent
- Fetches internships
- Updates internship pipeline
- Reads Firestore data

### MCP Server
Hosted on Cloud Run using FastAPI.

Endpoints:
- `/fetch_jobs`
- `/sync_pipeline`
- `/list_pipeline`
- `/events`

### Firestore
Stores:
- internships
- statuses
- notes
- deadlines

---

## Technologies Used

- Google Cloud Run
- Google Firestore
- FastAPI
- Python
- Vertex AI concepts
- SSE (Server-Sent Events)

---

## Deployment Steps

### Run Locally

```bash
uvicorn main:app --reload --port 8080
```

### Deploy to Cloud Run

```bash
gcloud run deploy acc-mcp-server \
--source . \
--region us-central1 \
--allow-unauthenticated
```

---

## Example Request

```bash
curl https://acc-mcp-server-913327461034.us-central1.run.app/fetch_jobs
```

---

## Authors

INFO 520 Capstone Project