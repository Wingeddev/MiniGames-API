from fastapi import APIRouter
import random

from .models import RPSRequest, RPSResponse

router = APIRouter()


@router.post("/rps", response_model=RPSResponse, tags=["rps"])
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
