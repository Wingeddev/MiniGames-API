from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
import random
import uuid

from fastapi.middleware.cors import CORSMiddleware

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

# In-memory store for simple game sessions (demo / development only)
GAMES: dict = {}


class RPSRequest(BaseModel):
	player: Literal["rock", "paper", "scissors"]


class RPSResponse(BaseModel):
	player: str
	computer: str
	result: Literal["win", "lose", "draw"]


class GuessStartResponse(BaseModel):
	game_id: str


class GuessRequest(BaseModel):
	guess: int


class GuessResponse(BaseModel):
	result: Literal["low", "high", "correct"]
	attempts: int


@app.get("/", tags=["meta"])
def root():
	return {
		"project": "MiniGames API",
		"description": "Small minigames as an HTTP API. See /docs for interactive documentation.",
	}


@app.post("/rps", response_model=RPSResponse, tags=["rps"])
def play_rps(body: RPSRequest):
	choices = ["rock", "paper", "scissors"]
	comp = random.choice(choices)
	player = body.player

	if player == comp:
		outcome = "draw"
	elif (player == "rock" and comp == "scissors") or (
		player == "scissors" and comp == "paper"
	) or (player == "paper" and comp == "rock"):
		outcome = "win"
	else:
		outcome = "lose"

	return {"player": player, "computer": comp, "result": outcome}


@app.post("/guess/start", response_model=GuessStartResponse, tags=["guess"])
def start_guess():
	game_id = str(uuid.uuid4())
	secret = random.randint(1, 100)
	GAMES[game_id] = {"secret": secret, "attempts": 0}
	return {"game_id": game_id}


@app.post("/guess/{game_id}", response_model=GuessResponse, tags=["guess"])
def make_guess(game_id: str, body: GuessRequest):
	game = GAMES.get(game_id)
	if not game:
		raise HTTPException(status_code=404, detail="Game not found")

	game["attempts"] += 1
	guess = body.guess
	secret = game["secret"]

	if guess == secret:
		# end game
		attempts = game["attempts"]
		del GAMES[game_id]
		return {"result": "correct", "attempts": attempts}
	elif guess < secret:
		return {"result": "low", "attempts": game["attempts"]}
	else:
		return {"result": "high", "attempts": game["attempts"]}


@app.get("/guess/{game_id}", tags=["guess"])
def guess_status(game_id: str):
	game = GAMES.get(game_id)
	if not game:
		raise HTTPException(status_code=404, detail="Game not found")
	return {"attempts": game["attempts"]}


if __name__ == "__main__":
	import uvicorn

	uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

