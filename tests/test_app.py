import logging
from datetime import date

import pytest

from app import create_app
from db import get_db


@pytest.fixture
def client(tmp_path):
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(tmp_path / "test.db"),
        }
    )
    return app.test_client()


def test_post_creates_and_returns_complete_film(client):
    response = client.post(
        "/api/filmler",
        json={"baslik": "  Örnek Film  ", "yonetmen": "  Yönetmen  ", "yapim_yili": 2020},
    )

    assert response.status_code == 201
    film = response.get_json()
    assert film["id"] == 1
    assert film["baslik"] == "Örnek Film"
    assert film["yonetmen"] == "Yönetmen"
    assert film["yapim_yili"] == 2020
    assert film["olusturma"]


def test_put_updates_film_without_changing_id_or_creation_time(client):
    created = client.post(
        "/api/filmler",
        json={"baslik": "İlk Film", "yonetmen": "İlk Yönetmen"},
    ).get_json()

    response = client.put(
        f"/api/filmler/{created['id']}",
        json={"baslik": "Yeni Film", "yonetmen": "Yeni Yönetmen"},
    )

    assert response.status_code == 200
    updated = response.get_json()
    assert updated["id"] == created["id"]
    assert updated["olusturma"] == created["olusturma"]
    assert updated["baslik"] == "Yeni Film"
    assert updated["yapim_yili"] is None


def test_delete_returns_empty_body_and_missing_id_returns_json_404(client):
    created = client.post(
        "/api/filmler",
        json={"baslik": "Silinecek Film", "yonetmen": "Yönetmen"},
    ).get_json()

    deleted = client.delete(f"/api/filmler/{created['id']}")
    missing = client.delete(f"/api/filmler/{created['id']}")

    assert deleted.status_code == 204
    assert deleted.data == b""
    assert missing.status_code == 404
    assert "hata" in missing.get_json()


@pytest.mark.parametrize(
    "payload",
    [
        None,
        [],
        {"baslik": 1, "yonetmen": "Yönetmen"},
        {"baslik": " ", "yonetmen": "Yönetmen"},
        {"baslik": "x" * 201, "yonetmen": "Yönetmen"},
        {"baslik": "Film", "yonetmen": ""},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": True},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": "2020"},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": None},
        {"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": 1887},
        {
            "baslik": "Film",
            "yonetmen": "Yönetmen",
            "yapim_yili": date.today().year + 1,
        },
    ],
)
@pytest.mark.parametrize("method", ["post", "put"])
def test_post_and_put_reject_invalid_film_data(client, payload, method):
    request_method = getattr(client, method)
    response = request_method("/api/filmler/1" if method == "put" else "/api/filmler", json=payload)

    assert response.status_code == 400
    assert "hata" in response.get_json()


def test_post_and_put_reject_malformed_json(client):
    for method, path in (
        (client.post, "/api/filmler"),
        (client.put, "/api/filmler/1"),
    ):
        response = method(
            path,
            data="{",
            content_type="application/json",
        )
        assert response.status_code == 400
        assert "hata" in response.get_json()


def test_put_and_delete_return_json_404_for_missing_film(client):
    put_response = client.put(
        "/api/filmler/1",
        json={"baslik": "Film", "yonetmen": "Yönetmen"},
    )
    delete_response = client.delete("/api/filmler/1")

    assert put_response.status_code == 404
    assert "hata" in put_response.get_json()
    assert delete_response.status_code == 404
    assert "hata" in delete_response.get_json()


@pytest.mark.parametrize(
    ("method", "path", "status_code"),
    [
        ("get", "/bilinmeyen-yol", 404),
        ("post", "/", 405),
        ("get", "/api/filmler/9223372036854775808", 404),
    ],
)
def test_http_errors_are_json(client, method, path, status_code):
    response = getattr(client, method)(path)

    assert response.status_code == status_code
    assert response.is_json
    assert "hata" in response.get_json()


def test_unexpected_error_is_logged_and_details_are_hidden(client, caplog):
    def raise_unexpected_error():
        raise RuntimeError("secret internal detail")

    client.application.add_url_rule(
        "/test-error",
        view_func=raise_unexpected_error,
    )

    with caplog.at_level(logging.ERROR):
        response = client.get("/test-error")

    assert response.status_code == 500
    assert response.get_json() == {"hata": "Beklenmeyen bir sunucu hatası oluştu"}
    assert "secret internal detail" not in response.get_data(as_text=True)
    assert "secret internal detail" in caplog.text


def test_connection_is_closed_if_sqlite_function_registration_fails(client, monkeypatch):
    class FailingConnection:
        closed = False

        def create_function(self, *_args):
            raise RuntimeError("registration failed")

        def close(self):
            self.closed = True

    connection = FailingConnection()
    monkeypatch.setattr("db.sqlite3.connect", lambda _database: connection)

    with client.application.app_context(), pytest.raises(RuntimeError):
        get_db()

    assert connection.closed
