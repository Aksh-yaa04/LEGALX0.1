from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="LegalX AI Assistant")


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def serve_home():
    return FileResponse("index.html")


@app.post("/ask")
def ask_legal_question(payload: QueryRequest):
    q = payload.question.strip().lower()

    # Starter keyword logic — replace this block with an LLM/RAG call
    # (e.g., Gemini API, OpenAI, or Ollama + LangChain) when ready.
    if "nda" in q or "non-disclosure" in q:
        answer = (
            "A Non-Disclosure Agreement (NDA) legally binds parties to keep "
            "shared information confidential. Always check the duration, "
            "definition of confidential info, and permitted exclusions."
        )
    elif "contract" in q or "breach" in q:
        answer = (
            "A valid contract requires offer, acceptance, consideration, and "
            "mutual intent. A breach occurs when one party fails to fulfill a "
            "material term without a lawful excuse."
        )
    else:
        answer = (
            f"LegalX received your query: '{payload.question}'. "
            "Connect an AI model in app.py to generate full legal research "
            "responses. (Note: For informational purposes only, not legal advice.)"
        )

    return {"question": payload.question, "answer": answer}
