from __future__ import annotations

import os
import uvicorn
from crew import run_research_crew
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


load_dotenv(override=True)

# Keep runtime-compatible defaults and compatibility flags used by this project.
os.environ.setdefault("LITELLM_CACHE", "False")
os.environ.setdefault("LITELLM_DISABLE_OPTIONAL_PARAMS", "True")

app = FastAPI(title="Researcher Agent API")


class TopicRequest(BaseModel):
    topic: str


class TopicResponse(BaseModel):
    topic: str
    output: str


@app.post("/research", response_model=TopicResponse)
def research_topic(body: TopicRequest):
    topic = (body.topic or "").strip()
    if not topic:
        raise HTTPException(status_code=400, detail="`topic` must be a non-empty string")

    try:
        output = run_research_crew(topic)
        return TopicResponse(topic=topic, output=output)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)