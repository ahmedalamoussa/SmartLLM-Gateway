from fastapi import FastAPI, HTTPException
from schemas import ChatRequest
from services.llm_service import generate_response
from services.router import (
    select_model,
    update_stats,
    get_stats,
    record_failure
)
from config import MODELS

app = FastAPI(title="SmartLLM Gateway")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/v1/models")
def get_models():
    return {"models": MODELS}


@app.get("/api/stats")
def stats():
    return get_stats()


@app.post("/v1/chat/completions")
def chat(request: ChatRequest):

    model = request.model

    if model == "auto":
        try:
            model = select_model(request.strategy)
        except RuntimeError:
            raise HTTPException(503, "No available models")

    if model not in MODELS:
        raise HTTPException(400, "Unsupported model")

    try:
        result = generate_response(request.prompt, model)

        update_stats(model, result["latency"])

        result["strategy"] = (
            request.strategy
            if request.model == "auto"
            else "manual"
        )

        return result

    except Exception as e:
        record_failure(model)

        print(f"{model}: {type(e).__name__}")

        raise HTTPException(502, "LLM provider request failed")