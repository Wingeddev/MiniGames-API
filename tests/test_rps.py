from fastapi.testclient import TestClient
import pytest

from minigames import app

client = TestClient(app)


def test_rps_valid_choice():
    resp = client.post("/rps", json={"player": "rock"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["player"] == "rock"
    assert data["computer"] in ["rock", "paper", "scissors"]
    assert data["result"] in ["win", "lose", "draw"]


def test_rps_invalid_choice():
    # invalid literal should produce a 422 Unprocessable Entity
    resp = client.post("/rps", json={"player": "lizard"})
    assert resp.status_code == 422
