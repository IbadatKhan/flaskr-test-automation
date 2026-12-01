import pytest

from flaskr.db import get_db


def _register_and_login(client, username="author1", password="password123"):
    client.post("/auth/register", data={"username": username, "password": password})
    client.post("/auth/login", data={"username": username, "password": password})


@pytest.mark.unit
@pytest.mark.smoke
def test_index_displays_posts_newest_first(client, app):
    _register_and_login(client)
    with app.app_context():
        db = get_db()
        db.execute(
            "INSERT INTO post (title, body, author_id, created)"
            " VALUES (?, ?, ?, ?)",
            ("Older Post", "First body", 1, "2026-01-01 10:00:00"),
        )
        db.execute(
            "INSERT INTO post (title, body, author_id, created)"
            " VALUES (?, ?, ?, ?)",
            ("Newer Post", "Second body", 1, "2026-01-02 10:00:00"),
        )
        db.commit()

    response = client.get("/")
    assert response.status_code == 200
    assert response.data.index(b"Newer Post") < response.data.index(b"Older Post")
    assert b"by author1" in response.data


@pytest.mark.unit
@pytest.mark.smoke
def test_create_valid_post_saves_to_database(client, app):
    _register_and_login(client)

    response = client.post(
        "/create",
        data={"title": "First Blog", "body": "Testing Flaskr CRUD"},
    )
    assert response.status_code == 302
    assert response.headers["Location"] == "/"

    with app.app_context():
        post = get_db().execute("SELECT * FROM post WHERE id = 1").fetchone()
        assert post is not None
        assert post["title"] == "First Blog"
        assert post["body"] == "Testing Flaskr CRUD"


@pytest.mark.unit
@pytest.mark.parametrize("endpoint", ["/create", "/1/update"])
def test_empty_title_rejected_on_create_and_update(client, endpoint):
    _register_and_login(client)
    client.post("/create", data={"title": "Seed Post", "body": "Seed body"})

    response = client.post(endpoint, data={"title": "", "body": "Updated body"})
    assert response.status_code == 200
    assert b"Title is required." in response.data


@pytest.mark.unit
def test_update_existing_post_modifies_record(client, app):
    _register_and_login(client)
    client.post("/create", data={"title": "Old Title", "body": "Old Body"})

    response = client.post(
        "/1/update",
        data={"title": "Updated Title", "body": "Updated Body"},
    )
    assert response.status_code == 302
    assert response.headers["Location"] == "/"

    with app.app_context():
        post = get_db().execute("SELECT * FROM post WHERE id = 1").fetchone()
        assert post["title"] == "Updated Title"
        assert post["body"] == "Updated Body"


@pytest.mark.unit
def test_delete_existing_post_removes_record(client, app):
    _register_and_login(client)
    client.post("/create", data={"title": "To Delete", "body": "Temp body"})

    response = client.post("/1/delete")
    assert response.status_code == 302
    assert response.headers["Location"] == "/"

    with app.app_context():
        post = get_db().execute("SELECT * FROM post WHERE id = 1").fetchone()
        assert post is None


@pytest.mark.unit
@pytest.mark.parametrize("endpoint", ["/999/update", "/999/delete"])
def test_nonexistent_post_returns_404(client, endpoint):
    _register_and_login(client)

    response = client.post(endpoint, data={"title": "Test", "body": "Body"})
    assert response.status_code == 404


@pytest.mark.unit
@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("GET", "/create"),
        ("POST", "/create"),
        ("GET", "/1/update"),
        ("POST", "/1/update"),
        ("POST", "/1/delete"),
    ],
)
def test_blog_routes_require_login(client, method, path):
    response = client.open(path, method=method)
    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]
