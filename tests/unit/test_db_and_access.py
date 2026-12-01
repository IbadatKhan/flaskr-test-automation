import sqlite3

import pytest

from flaskr.db import get_db


@pytest.mark.unit
def test_get_db_reuses_and_closes_connection(app):
    with app.app_context():
        db = get_db()
        assert db is get_db()

    with pytest.raises(sqlite3.ProgrammingError) as exc_info:
        db.execute("SELECT 1")

    assert "closed" in str(exc_info.value)


@pytest.mark.unit
def test_init_db_cli_command(app, monkeypatch):
    called = False

    def fake_init_db():
        nonlocal called
        called = True

    monkeypatch.setattr("flaskr.db.init_db", fake_init_db)
    runner = app.test_cli_runner()
    result = runner.invoke(args=["init-db"])

    assert result.exit_code == 0
    assert "Initialized" in result.output
    assert called


@pytest.mark.unit
@pytest.mark.parametrize("path", ["/1/update", "/1/delete"])
def test_other_user_cannot_modify_post(client, path):
    client.post("/auth/register", data={"username": "user1", "password": "pw1"})
    client.post("/auth/login", data={"username": "user1", "password": "pw1"})
    client.post("/create", data={"title": "User1 Post", "body": "Private edit"})
    client.get("/auth/logout")

    client.post("/auth/register", data={"username": "user2", "password": "pw2"})
    client.post("/auth/login", data={"username": "user2", "password": "pw2"})

    response = client.post(path, data={"title": "Hijacked", "body": "Changed"})
    assert response.status_code == 403
