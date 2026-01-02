from fastapi.testclient import TestClient
import pytest

from minigames import app
from minigames import store

client = TestClient(app)


def test_guess_start_and_correct():
    # Start a new game
    resp = client.post("/guess/start")
    assert resp.status_code == 200
    game_id = resp.json().get("game_id")
    assert game_id

    # Access store to find the secret so tests are deterministic
    secret = store.GAMES[game_id]["secret"]

    # Make correct guess
    resp2 = client.post(f"/guess/{game_id}", json={"guess": secret})
    assert resp2.status_code == 200
    data = resp2.json()
    assert data["result"] == "correct"
    assert data["attempts"] == 1


def test_guess_status_and_not_found():
    # Start and make one wrong guess
    resp = client.post("/guess/start")
    game_id = resp.json()["game_id"]
    # purposefully guess outside range to be either low or high
    resp2 = client.post(f"/guess/{game_id}", json={"guess": 0})
    assert resp2.status_code == 200

    # status should show attempts = 1
    status = client.get(f"/guess/{game_id}")
    assert status.status_code == 200
    assert status.json()["attempts"] == 1

    # unknown game id returns 404
    nf = client.get("/guess/not-a-real-id")
    assert nf.status_code == 404
