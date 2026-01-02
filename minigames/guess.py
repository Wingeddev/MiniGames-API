from fastapi import APIRouter, HTTPException

from .models import (
    GuessStartResponse,
    GuessRequest,
    GuessResponse,
)
from .store import create_guess_game, get_game, increment_attempts, delete_game

router = APIRouter()


@router.post("/start", response_model=GuessStartResponse, tags=["guess"])
def start_guess():
    game_id = create_guess_game()
    return {"game_id": game_id}


@router.post("/{game_id}", response_model=GuessResponse, tags=["guess"])
def make_guess(game_id: str, body: GuessRequest):
    game = get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")

    attempts = increment_attempts(game_id)
    guess = body.guess
    secret = game["secret"]

    if guess == secret:
        delete_game(game_id)
        return {"result": "correct", "attempts": attempts}
    elif guess < secret:
        return {"result": "low", "attempts": attempts}
    else:
        return {"result": "high", "attempts": attempts}


@router.get("/{game_id}", tags=["guess"])
def guess_status(game_id: str):
    game = get_game(game_id)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return {"attempts": game["attempts"]}
