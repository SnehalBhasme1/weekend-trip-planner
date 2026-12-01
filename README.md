# AI Weekend Trip Planner

An AI-powered weekend trip planner built using Python, LangChain, LangGraph, and Groq API. It generates personalized travel itineraries based on destination, budget, trip duration, and user preferences.

## Features

- Generates day-wise travel itineraries.
- Uses an LLM to review itineraries against budget and preferences.
- Automatically revises itineraries when the review identifies issues.
- Limits revisions to prevent infinite loops.
- Validates user inputs and enforces budget limits.
- Supports retry handling for LLM failures.
- Logs application activity and user approval decisions.
- Uses environment variables to protect API credentials.
- Includes automated tests for routing and validation.
- Docker support for containerized execution.

## Tech Stack

- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- Pytest
- Docker

## Architecture

User Input → Validation → Generate Itinerary → Review Itinerary → Conditional Routing

- Approved: Return the itinerary.
- Needs revision: Revise and review again.
- Maximum revisions reached: Stop the workflow.

## Run Locally
```
git clone <your-repository-url>
cd weekend-trip-planner

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file and add:
```
GROQ_API_KEY=your_api_key
```

Run:
```
python -m app.main
```

## Run Tests
```
PYTHONPATH=. python -m pytest tests/ -v
```

## Run with Docker
```
docker compose build
docker compose run --rm trip-planner
```

## Project Structure
```
weekend-trip-planner/
├── app/
│   ├── config.py
│   ├── graph.py
│   ├── logger.py
│   ├── main.py
│   ├── nodes.py
│   ├── state.py
│   └── validation.py
├── tests/
├── logs/
├── .env
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Reliability and Security

- Input validation and budget limits.
- Retry handling for transient LLM errors.
- Bounded workflow revisions.
- API keys stored in environment variables.
- Application logs and approval audit records.
- Automated tests for validation and graph routing.

## Learning Outcome

Built a stateful AI workflow using LangGraph, with conditional routing, LLM-based review, revision cycles, validation, logging, and automated testing.  after this?