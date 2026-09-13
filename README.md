# SPORTS TRAVEL AI AGENT

An AI-powered sports travel planning system that helps users discover football matches, plan inter-city travel, find nearby hotels, and generate structured itineraries through an LLM-powered agent workflow.

This project demonstrates how to build a more production-oriented AI agent backend using LangGraph, LangChain tools, FastAPI, Pydantic, and Streamlit, with structured outputs, reliability controls, logging, and evaluation.

---

## 📌 Project Overview

The Sports Travel AI Agent takes a user's origin, destination cities, and date range and generates a football-focused travel plan including:

- Football matches in selected cities
- Stadium information
- Train or bus travel options
- Hotel recommendations
- Stadium transport tips
- Day-by-day itinerary

The system uses backend-controlled prompting, so user inputs are validated and injected into a fixed prompt instead of relying on free-form user prompting.

---

## How It Works

The application uses a LangGraph agent loop where the LLM can:

1. Analyze the trip request
2. Decide when tools are required
3. Call web, football, stadium, transport, or date tools
4. Use the tool results to continue reasoning
5. Return a structured JSON response

The workflow includes bounded LLM iterations and tool-call limits to prevent uncontrolled agent loops.

---

## Tech Stack

### Backend
- **Python**
- **FastAPI**
- **Pydantic**
- **LangChain**
- **LangGraph**
- **OpenAI API**
- **Tavily Search API**

### Frontend
- **Streamlit**

### Testing & Observability
- **Pytest**
- Structured logging
- Request tracing
- Latency monitoring
- Agent regression evaluation

### DevOps & Cloud
- **Docker**
- **Jenkins**
- **AWS ECR**
- **AWS ECS Fargate**

---

## Core Design Improvements

- **Bounded agent execution**  
  Added LLM iteration limits and tool-call limits.

- **Reliable external API calls**  
  Added retries, exponential backoff, timeouts, and graceful failure handling.

- **Typed API validation**  
  Pydantic validates both incoming requests and generated AI responses.

- **Observability**  
  Added request IDs, structured logging, tool latency, request latency, and error tracing.

- **Evaluation**  
  Added API tests and a regression evaluation set measuring JSON validity, schema validity, tool usage, iterations, latency, and execution success.

- **Prompt safety**  
  Tool and web results are treated as untrusted data in the system prompt.

---

## Project Structure

- `app/frontend/ui.py` — Streamlit frontend
- `app/backend/api.py` — FastAPI backend
- `app/backend/schemas.py` — Request and response schemas
- `app/core/graph.py` — LangGraph workflow and execution control
- `app/core/state.py` — Shared LangGraph state
- `app/core/tools.py` — Tool definitions and external API logic
- `app/common/logger.py` — Central logging configuration
- `app/common/custom_exception.py` — Custom exception handling
- `app/tests/` — API and agent evaluation tests
- `app/main.py` — Starts the application

---

## Getting Started

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

Add your environment variables to a `.env` file:

```text
OPENAI_API_KEY=your_key
TAVILY_API_KEY=your_key
```

Run the application:

```bash
python -m app.main
```

Run API tests:

```bash
pytest app/tests/test_api.py -v
```

Run the agent evaluation:

```bash
python -m app.tests.evaluation.evaluate_agent
```

---

## 🔄 Application Flow

1. User enters origin, destinations, start date, and end date
2. Streamlit sends structured data to FastAPI
3. FastAPI validates the request and creates a request ID
4. LangGraph runs the agent and tool loop
5. The final JSON output is validated with Pydantic
6. Streamlit renders the travel plan

---

## CI/CD & Deployment

The application is containerized with Docker and deployed using Jenkins CI/CD:

1. Code checkout from GitHub
2. Docker image build
3. Image pushed to AWS ECR
4. Application deployed to AWS ECS Fargate

---

## What This Project Demonstrates

- Agentic AI with tool calling and conditional routing
- Structured LLM outputs for backend APIs
- Reliability controls for LLM and external API calls
- API validation and error handling
- Logging, tracing, and latency monitoring
- Regression testing and AI-agent evaluation
- Dockerized cloud deployment

---

## Future Improvements

- Replace web search with dedicated sports and transport APIs
- Add deeper factual evaluation and groundedness checks
- Expand to additional sports

---

## Author

**Tobi Segun Oluwategbe**  
AI / DevOps Engineer
