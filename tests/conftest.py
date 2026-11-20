import os
import threading

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from werkzeug.serving import make_server

from flaskr import create_app
from flaskr.db import init_db


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Selenium browser tests in headless mode.",
    )


@pytest.fixture
def app(tmp_path):
    """Create a Flaskr app backed by an isolated temporary SQLite database."""
    db_file = tmp_path / "test_flaskr.sqlite"
    flask_app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(db_file),
            "SECRET_KEY": "test-secret-key",
        }
    )

    with flask_app.app_context():
        init_db()

    return flask_app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def base_url(app):
    """Run the test Flaskr app on an ephemeral local port for Selenium tests."""
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    yield f"http://127.0.0.1:{server.server_port}"

    server.shutdown()


@pytest.fixture
def driver(request):
    """Provide a configured Chrome WebDriver instance and close it on teardown."""
    headless = request.config.getoption("--headless") or os.getenv("CI") == "true"

    options = Options()
    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1280,800")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
