# Multi-Agent AI Research & Email Assistant

A containerized, multi-agent AI backend built with **FastAPI**, **LangGraph**, and **Google Gemini**, deployed on **Railway**. 

Users submit a plain-text prompt via the built-in web interface or REST API, and a hierarchical multi-agent workflow automatically researches the topic, drafts a structured summary, and delivers it directly to the user's email inbox.

---

## Live Deployment

* **Web Interface & Base URL:** `https://docker-ai-agent-python-production-c29f514c.up.railway.app/`
* **Interactive API Docs (Swagger):** `https://docker-ai-agent-python-production-c29f514c.up.railway.app/docs`
* **Chat Endpoint:** `POST /api/chats/`

---

## Architecture & Workflow

This project implements a **Supervisor Multi-Agent Architecture** using `langgraph-supervisor` and LangChain tools:

```text
User Prompt (Web UI / POST /api/chats/)
       │
       ▼
┌─────────────────────┐
│  Supervisor Agent   │  ◄── Coordinates workflow & delegates tasks
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
┌─────────┐ ┌─────────┐
│Research │ │  Email  │
│  Agent  │ │  Agent  │
└────┬────┘ └────┬────┘
     │           │
     ▼           ▼
[research_email] [send_me_email / get_unread_emails]

-Supervisor Agent: Receives the incoming user request, breaks down multi-step instructions, and routes tasks to the appropriate specialist sub-agent.

-Research Agent: Uses custom research tools (research_email) powered by Gemini structured outputs (Pydantic) to gather information and format a subject and body.

-Email Agent: Uses custom SMTP/IMAP email tools (send_me_email, get_unread_emails) to dispatch the researched content to the user's inbox or inspect unread messages.

-Runtime Context (RunnableConfig): Passes user-specific metadata (such as the sender's name) securely at runtime into tools without exposing it in the user prompt.

Tech Stack
-Backend Framework: FastAPI, Uvicorn

-AI & Agent Orchestration: LangGraph, langgraph-supervisor, LangChain, Google Gemini (langchain-google-genai)

-Database & ORM: PostgreSQL / SQLite, SQLModel, Pydantic

-Containerization & Deployment: Docker, Docker Compose, Railway
