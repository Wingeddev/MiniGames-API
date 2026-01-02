from pydantic import BaseModel
from typing import Literal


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
