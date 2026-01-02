import random
import uuid
from typing import Dict, Optional


# Simple in-memory store for demo/dev
GAMES: Dict[str, Dict] = {}


def create_guess_game(min_val: int = 1, max_val: int = 100) -> str:
    game_id = str(uuid.uuid4())
    secret = random.randint(min_val, max_val)
    GAMES[game_id] = {"secret": secret, "attempts": 0}
    return game_id


def get_game(game_id: str) -> Optional[Dict]:
    return GAMES.get(game_id)


def increment_attempts(game_id: str) -> int:
    game = GAMES.get(game_id)
    if not game:
        return 0
    game["attempts"] += 1
    return game["attempts"]


def delete_game(game_id: str) -> None:
    if game_id in GAMES:
        del GAMES[game_id]
