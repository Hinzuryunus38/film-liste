from datetime import date

import pytest

from app import create_app


def test_t01_empty_film_list(client):
    response = client.get("/api/filmler")

    assert response.status_code == 200
    assert response.get_json() == []


def test_t02_valid_post_returns_created_film(client):
    response = client.post(
        "/api/filmler",
        json={"baslik": "Örnek Film", "yonetmen": "Örnek Yönetmen"},
    )

    assert response.status_code == 201
    film = response.get_json()
    assert film["id"] == 1
    assert film["baslik"] == "Örnek Film"
    assert film["yonetmen"] == "Örnek Yönetmen"
    assert film["yapim_yili"] is None
    assert film["olusturma"]


def test_t03_post_without_title_returns_json_error(client):
    response = client.post("/api/filmler", json={"yonetmen": "Örnek Yönetmen"})

    assert response.status_code == 400
    assert "hata" in response.get_json()


def test_t04_get_missing_film_returns_404(client):
    response = client.get("/api/filmler/9999")

    assert response.status_code == 404
    assert "hata" in response.get_json()


def test_t05_put_changes_director_and_get_returns_new_value(client):
    created = client.post(
        "/api/filmler",
        json={"baslik": "Örnek Film", "yonetmen": "Eski Yönetmen"},
    ).get_json()

    updated = client.put(
        f"/api/filmler/{created['id']}",
        json={"baslik": "Örnek Film", "yonetmen": "Yeni Yönetmen"},
    )
    fetched = client.get(f"/api/filmler/{created['id']}")

    assert updated.status_code == 200
    assert fetched.status_code == 200
    assert fetched.get_json()["yonetmen"] == "Yeni Yönetmen"


def test_t06_delete_returns_204_then_get_returns_404(client):
    created = client.post(
        "/api/filmler",
        json={"baslik": "Silinecek Film", "yonetmen": "Yönetmen"},
    ).get_json()

    deleted = client.delete(f"/api/filmler/{created['id']}")
    fetched = client.get(f"/api/filmler/{created['id']}")

    assert deleted.status_code == 204
    assert deleted.data == b""
    assert fetched.status_code == 404


def test_t07_search_matches_case_insensitive_title_fragment(client):
    client.post(
        "/api/filmler",
        json={"baslik": "The Dark Knight", "yonetmen": "Christopher Nolan"},
    )
    client.post(
        "/api/filmler",
        json={"baslik": "Arrival", "yonetmen": "Denis Villeneuve"},
    )

    response = client.get("/api/filmler?q=dArK")

    assert response.status_code == 200
    assert [film["baslik"] for film in response.get_json()] == ["The Dark Knight"]


def test_t08_recreating_app_preserves_database_records(tmp_path):
    database = str(tmp_path / "persistent-test.db")
    config = {"TESTING": True, "DATABASE": database}
    first_client = create_app(config).test_client()
    created = first_client.post(
        "/api/filmler",
        json={"baslik": "Kalıcı Film", "yonetmen": "Yönetmen"},
    )
    second_client = create_app(config).test_client()

    response = second_client.get("/api/filmler")

    assert created.status_code == 201
    assert [film["baslik"] for film in response.get_json()] == ["Kalıcı Film"]


def test_t09_malformed_json_post_returns_400(client):
    response = client.post(
        "/api/filmler",
        data="{",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert "hata" in response.get_json()


def test_t10_root_returns_api_name_and_endpoint_list(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b'"/api/filmler/<film_id>"' in response.data
    assert b"\\u003C" not in response.data
    assert b"\\u003E" not in response.data
    body = response.get_json()
    assert body["api_adi"] == "Film Listesi API"
    assert isinstance(body["endpointler"], list)
    assert body["endpointler"]


@pytest.mark.parametrize(
    "year",
    [True, "2020", None, 1887, date.today().year + 1],
)
def test_invalid_yapim_yili_returns_400(client, year):
    response = client.post(
        "/api/filmler",
        json={"baslik": "Film", "yonetmen": "Yönetmen", "yapim_yili": year},
    )

    assert response.status_code == 400
    assert "hata" in response.get_json()


def test_title_longer_than_200_characters_returns_400(client):
    response = client.post(
        "/api/filmler",
        json={"baslik": "x" * 201, "yonetmen": "Yönetmen"},
    )

    assert response.status_code == 400
    assert "hata" in response.get_json()


def test_search_normalizes_turkish_characters(client):
    client.post(
        "/api/filmler",
        json={"baslik": "İstanbul'da Bir Gece", "yonetmen": "Yönetmen"},
    )

    response = client.get("/api/filmler?q=ıSTANBUL")

    assert response.status_code == 200
    assert [film["baslik"] for film in response.get_json()] == ["İstanbul'da Bir Gece"]
