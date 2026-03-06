from fastapi import FastAPI
from pydantic import BaseModel
import requests
from rag import add_data, search_data
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#  Add CORS middleware (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#  Load FAQ only once at startup
@app.on_event("startup")
def startup_event():
    add_data()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):

    # Step 1: Search relevant data from vector DB
    context = search_data(request.message)

    # Step 2: Create prompt properly
    prompt = f"""
Answer based ONLY on this context:
{context}

Question: {request.message}
"""

    # Step 3: Call Ollama
    response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "phi3:mini",
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 60,   # limit output size
            "temperature": 0.3
        }
    }
)

    return {"response": response.json()["response"]}