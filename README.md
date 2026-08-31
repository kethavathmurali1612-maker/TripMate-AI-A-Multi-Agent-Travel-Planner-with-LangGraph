# ✈️ TripMate AI — A Multi-Agent Travel Planner with LangGraph

An open-source AI travel planner that turns a natural-language trip request into a practical travel plan with flight suggestions, hotel ideas, and a day-by-day itinerary. The project uses a multi-agent workflow built with LangGraph, LangChain, and FastAPI.

## Why this project?

Planning a trip usually means jumping between multiple websites, tools, and spreadsheets. This project brings that flow into one experience by combining:

- a flight-search agent,
- a hotel-research agent,
- an itinerary-planning agent, and
- a final response agent,

all coordinated through a LangGraph workflow.

## Features

- ✈️ Flight research using AviationStack
- 🏨 Hotel suggestions using Tavily search
- 🧠 Multi-agent orchestration with LangGraph
- 📝 Structured travel itinerary generation
- 🌐 FastAPI backend with a simple web interface
- 💾 Conversation state persistence using PostgreSQL
- ⚡ LLM-powered responses with Groq

## Tech Stack

- Python 3.10+
- FastAPI
- Jinja2 + HTML/CSS/JavaScript frontend
- LangGraph
- LangChain
- Groq LLMs
- PostgreSQL
- Tavily API
- AviationStack API

## Project Structure

```text
.
├── app.py                # FastAPI app entry point
├── backend.py            # LangGraph travel workflow
├── requirements.txt      # Python dependencies
├── static/               # Static frontend assets
├── templates/            # HTML templates
└── tools/                # Flight and web search integrations
```

## Prerequisites

Before running the project locally, make sure you have:

- Python 3.10 or newer installed
- PostgreSQL running and accessible
- API keys for:
  - Groq
  - Tavily
  - AviationStack

## Environment Variables

Create a .env file in the project root with the following variables:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/travel_db
GROQ_API_KEY=your_groq_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
TAVILY_API_KEY=your_tavily_api_key
DEFAULT_ORIGIN_IATA=DAC
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running the App

Start the FastAPI server:

```bash
python app.py
```

Then open your browser at:

```text
http://127.0.0.1:8000/
```

## API Endpoints

- GET /health - Health check
- POST /api/travel - Submit a travel request

Example request:

```bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{"message":"Plan a 3-day trip to Tokyo with a budget of $1200"}'
```

## How the Workflow Works

1. The user submits a travel request.
2. The flight agent gathers flight-related information.
3. The hotel agent searches for accommodation suggestions.
4. The itinerary agent creates a practical travel plan.
5. The final agent formats the result into a polished response.

## Deploying on Render (Production with Internal Database)

### Option 1: Blueprint Deployment (Recommended — 1-Click)

This project includes a `render.yaml` Blueprint file for automatic 1-click deployment of the FastAPI Web Service and an internal PostgreSQL database on Render.

1. Push this repository to **GitHub**.
2. Log into [Render.com](https://render.com).
3. Click **New +** -> **Blueprint**.
4. Select your repository.
5. Render will automatically detect `render.yaml` and configure:
   - Web Service (`tripmate-ai`)
   - Internal PostgreSQL Database (`tripmate-db`) connected via internal `DATABASE_URL`.
6. Fill in the secret environment variables when prompted:
   - `GROQ_API_KEY`
   - `TAVILY_API_KEY`
   - `AVIATIONSTACK_API_KEY`
7. Click **Apply**. Render will automatically build and deploy your production instance!

---

### Option 2: Manual Render Setup

1. **Create Internal PostgreSQL Database**:
   - Go to Render Dashboard -> **New +** -> **PostgreSQL**.
   - Set Name to `tripmate-db`.
   - Once created, copy the **Internal Database URL** (e.g., `postgres://tripmate_user:...@dpg-xxx-a/tripmate_db`).

2. **Create Web Service**:
   - Go to Render Dashboard -> **New +** -> **Web Service**.
   - Connect your GitHub repository.
   - Set Runtime to **Python 3**.
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app:app --host 0.0.0.0 --port $PORT`

3. **Set Environment Variables in Web Service**:
   - `DATABASE_URL`: Paste your Render **Internal Database URL**.
   - `GROQ_API_KEY`: Your Groq API key.
   - `GROQ_MODEL`: `llama-3.3-70b-versatile` (or preferred model).
   - `TAVILY_API_KEY`: Your Tavily API key.
   - `AVIATIONSTACK_API_KEY`: Your AviationStack API key.

4. Click **Deploy Web Service**.

---

## Contributing

Contributions are welcome. If you want to improve the app, add new travel features, or fix issues:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Open a pull request

## Acknowledgments

This project is built with the help of modern LLM tooling and travel APIs, and it is intended as a practical example of combining LangGraph agents with real-world applications.
