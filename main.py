from fastapi import FastAPI
from pydantic import BaseModel

from graph.workflow import graph
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ResearchRequest(BaseModel):
    query: str

@app.post("/research")
async def research(
    request: ResearchRequest
):

    result = graph.invoke(
        {
            "query": request.query
        }
    )

    return {
    "report": result["report"],
    "sources": result["urls"]
}