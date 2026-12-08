from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_levels():
    response = client.get("/api/v1/levels")
    assert response.status_code == 200
    assert {level["slug"] for level in response.json()} == {"variables", "conditionals"}


def test_level_detail():
    response = client.get("/api/v1/levels/variables")
    assert response.status_code == 200
    assert response.json()["title"] == "Variables"
    assert response.json()["lessons"]
    assert response.json()["quests"]


def test_unknown_level():
    response = client.get("/api/v1/levels/missing")
    assert response.status_code == 404
    assert response.json() == {"detail": "Level not found"}


def test_response_shape_and_hidden_tests():
    for summary in client.get("/api/v1/levels").json():
        assert set(summary) == {"slug", "title", "quest_count"}
        level = client.get(f"/api/v1/levels/{summary['slug']}").json()
        assert set(level) == {"slug", "title", "lessons", "quests"}
        assert summary["quest_count"] == len(level["quests"])
        for quest in level["quests"]:
            assert set(quest) == {"id", "difficulty", "prompt", "starter_code", "hints"}
