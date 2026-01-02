from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .rps import router as rps_router
from .guess import router as guess_router

app = FastAPI(
    title="MiniGames API",
    description="API for small minigames such as rock-paper-scissors and number guessing.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["meta"])
def root():
    return {
        "project": "MiniGames API",
        "description": "Small minigames as an HTTP API. See /docs for interactive documentation.",
    }


app.include_router(rps_router)
app.include_router(guess_router, prefix="/guess")

__all__ = ["app"]
