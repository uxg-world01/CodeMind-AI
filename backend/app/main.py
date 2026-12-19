from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from fastapi.middleware.cors import CORSMiddleware

from .ai_engine import generate_response
from .workspace import read_file

app = FastAPI(
    title="CodeMind AI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    history: list[dict] = Field(default_factory=list)


class ReadRequest(BaseModel):
    path: str


@app.get("/")
def home():
    return {
        "name": "CodeMind AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        answer = generate_response(
            request.message,
            request.history
        )

        return {
            "model": "CodeMind AI",
            "response": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"AI engine error: {error}"
        )


@app.post("/workspace/read")
def workspace_read(request: ReadRequest):
    try:
        return {
            "path": request.path,
            "content": read_file(request.path)
        }

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )