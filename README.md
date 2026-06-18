# Crew AI Researcher Agent API

This project exposes a single FastAPI endpoint that accepts a `topic` and runs the existing CrewAI researcher/writer flow to return a generated report and article text.

## Files

- `api.py` - FastAPI app with one endpoint: `POST /research`
- `agent.py`, `crew.py`, `tasks.py`, `tools.py` - current project CrewAI building blocks
- `requirements.txt` - Python dependencies
- `Dockerfile` - container image for running the API

## Setup

1. Create a `.env` file from your existing keys:

```env
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the API:

```bash
uvicorn api:app --reload
```

The API will run on `http://127.0.0.1:8000`.

## API

### `POST /research`

Request body:

```json
{
  "topic": "latest advances in generative AI"
}
```

Response:

```json
{
  "topic": "latest advances in generative AI",
  "output": "..."
}
```

## Run with Docker

### Build

```bash
docker build -t crewai-researcher-api .
```

### Run

```bash
docker run --env-file .env -p 8000:8000 crewai-researcher-api
```

Test:

```bash
curl -X POST "http://localhost:8000/research" ^
  -H "Content-Type: application/json" ^
  -d "{\"topic\": \"autonomous robotics\"}"
```

## Notes

- `GET /` is not defined.
- The endpoint currently returns a single aggregated result from the crew workflow.
