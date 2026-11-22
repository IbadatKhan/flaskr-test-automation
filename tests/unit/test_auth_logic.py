import pytest
from flask import g, session
from werkzeug.security import check_password_hash

from flaskr.db import get_db


@pytest.mark.unit
@pytest.mark.smoke
def test_register_valid_user_hashes_password(client, app):
    response = client.post(
        "/auth/register",
        data={"username": "ibadat", "password": "secret123"},
    )

    assert response.status_code == 302
    assert response.headers["Location"] == "/auth/login"

    with app.app_context():
        user = get_db().execute(
            "SELECT * FROM user WHERE username = ?", ("ibadat",)
        ).fetchone()
        assert user is not None
        assert user["password"] != "secret123"
        assert check_password_hash(user["password"], "secret123")


@pytest.mark.unit
@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("", "secret123", b"Username is required."),
        ("ibadat", "", b"Password is required."),
        ("", "", b"Username is required."),
    ],
)
def test_register_missing_fields_shows_error(client, username, password, expected_message):
    response = client.post(
        "/auth/register",
        data={"username": username, "password": password},
    )

    assert response.status_code == 200
    assert expected_message in response.data


@pytest.mark.unit
def test_register_duplicate_username_rejected(client):
    client.post("/auth/register", data={"username": "alice", "password": "pw1"})
    response = client.post(
        "/auth/register",
        data={"username": "alice", "password": "pw2"},
    )

    assert response.status_code == 200
    assert b"User alice is already registered." in response.data


@pytest.mark.unit
@pytest.mark.parametrize("username", ["a", "u" * 64])
def test_register_username_length_boundaries(client, app, username):
    response = client.post(
        "/auth/register",
        data={"username": username, "password": "valid_password"},
    )

    assert response.status_code == 302
    with app.app_context():
        row = get_db().execute(
            "SELECT username FROM user WHERE username = ?", (username,)
        ).fetchone()
        assert row["username"] == username


@pytest.mark.unit
@pytest.mark.smoke
def test_login_valid_credentials_sets_session(client):
    client.post("/auth/register", data={"username": "ibadat", "password": "secret123"})

    with client:
        response = client.post(
            "/auth/login",
            data={"username": "ibadat", "password": "secret123"},
        )
        assert response.status_code == 302
        assert response.headers["Location"] == "/"
        assert session.get("user_id") is not None

        client.get("/")
        assert g.user["username"] == "ibadat"


@pytest.mark.unit
@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("unknown_user", "secret123", b"Incorrect username."),
        ("ibadat", "wrong_pass", b"Incorrect password."),
        ("", "secret123", b"Incorrect username."),
        ("ibadat", "", b"Incorrect password."),
    ],
)
def test_login_invalid_credentials_shows_error(client, username, password, expected_message):
    client.post("/auth/register", data={"username": "ibadat", "password": "secret123"})

    response = client.post(
        "/auth/login",
        data={"username": username, "password": password},
    )

    assert response.status_code == 200
    assert expected_message in response.data


@pytest.mark.unit
def test_logout_clears_user_session(client):
    client.post("/auth/register", data={"username": "ibadat", "password": "secret123"})

    with client:
        client.post("/auth/login", data={"username": "ibadat", "password": "secret123"})
        assert "user_id" in session

        response = client.get("/auth/logout")
        assert response.status_code == 302
        assert response.headers["Location"] == "/"
        assert "user_id" not in session


@pytest.mark.unit
def test_protected_route_redirects_anonymous_user(client):
    response = client.get("/create")

    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]
