import json
from datetime import date
from typing import TypedDict

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from db import get_db, init_app as init_db_app, init_db


class FilmData(TypedDict):
    baslik: str
    yonetmen: str
    yapim_yili: int | None


def validate_film_data() -> FilmData | str:
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return "Gövde geçerli bir JSON nesnesi olmalıdır"

    title = data.get("baslik")
    if not isinstance(title, str) or not title.strip():
        return "baslik boş olmayan bir metin olmalıdır"
    title = title.strip()
    if len(title) > 200:
        return "baslik en fazla 200 karakter olabilir"

    director = data.get("yonetmen")
    if not isinstance(director, str) or not director.strip():
        return "yonetmen boş olmayan bir metin olmalıdır"
    director = director.strip()

    year = data.get("yapim_yili")
    if "yapim_yili" in data:
        if type(year) is not int:
            return "yapim_yili tam sayı olmalıdır"
        current_year = date.today().year
        if not 1888 <= year <= current_year:
            return f"yapim_yili 1888 ile {current_year} arasında olmalıdır"

    return {"baslik": title, "yonetmen": director, "yapim_yili": year}


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(DATABASE="filmler.db")
    if config is not None:
        app.config.update(config)

    app.json.ensure_ascii = False
    app.json.sort_keys = False

    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException):
        return jsonify({"hata": error.description}), error.code

    @app.errorhandler(Exception)
    def handle_unexpected_error(error: Exception):
        app.logger.exception("Beklenmeyen uygulama hatası")
        return jsonify({"hata": "Beklenmeyen bir sunucu hatası oluştu"}), 500

    init_db_app(app)
    with app.app_context():
        init_db()

    @app.get("/")
    def index():
        response_data = {
            "api_adi": "Film Listesi API",
            "aciklama": "İzlenen veya izlenmek istenen filmleri listeleme API'si.",
            "endpointler": [
                {
                    "yontem": "GET",
                    "yol": "/",
                    "aciklama": "API bilgilerini ve endpoint listesini döndürür.",
                },
                {
                    "yontem": "GET",
                    "yol": "/api/filmler",
                    "aciklama": "Filmleri listeler; q parametresiyle başlıkta arar.",
                },
                {
                    "yontem": "GET",
                    "yol": "/api/filmler/<film_id>",
                    "aciklama": "Belirtilen ID'ye sahip filmi döndürür.",
                },
                {
                    "yontem": "POST",
                    "yol": "/api/filmler",
                    "aciklama": "Yeni bir film kaydı oluşturur.",
                },
                {
                    "yontem": "PUT",
                    "yol": "/api/filmler/<film_id>",
                    "aciklama": "Belirtilen film kaydını tamamen günceller.",
                },
                {
                    "yontem": "DELETE",
                    "yol": "/api/filmler/<film_id>",
                    "aciklama": "Belirtilen film kaydını siler.",
                },
            ],
        }
        return app.response_class(
            json.dumps(
                response_data,
                ensure_ascii=False,
                sort_keys=False,
                separators=(",", ":"),
            ),
            mimetype="application/json",
        )

    @app.get("/api/filmler")
    def list_films():
        query = request.args.get("q", "")
        if query:
            rows = get_db().execute(
                """
                SELECT * FROM film
                WHERE instr(normalize(baslik), normalize(?)) > 0
                ORDER BY id
                """,
                (query,),
            ).fetchall()
        else:
            rows = get_db().execute(
                "SELECT * FROM film ORDER BY id"
            ).fetchall()
        return jsonify([dict(row) for row in rows])

    @app.get("/api/filmler/<int(min=1,max=9223372036854775807):film_id>")
    def get_film(film_id: int):
        film = get_db().execute(
            "SELECT * FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        if film is None:
            return jsonify({"hata": "Film bulunamadı"}), 404
        return jsonify(dict(film))

    @app.post("/api/filmler")
    def create_film():
        film_data = validate_film_data()
        if isinstance(film_data, str):
            return jsonify({"hata": film_data}), 400

        connection = get_db()
        cursor = connection.execute(
            """
            INSERT INTO film (baslik, yonetmen, yapim_yili)
            VALUES (?, ?, ?)
            """,
            (film_data["baslik"], film_data["yonetmen"], film_data["yapim_yili"]),
        )
        connection.commit()
        film = connection.execute(
            "SELECT * FROM film WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
        return jsonify(dict(film)), 201

    @app.put("/api/filmler/<int(min=1,max=9223372036854775807):film_id>")
    def update_film(film_id: int):
        film_data = validate_film_data()
        if isinstance(film_data, str):
            return jsonify({"hata": film_data}), 400

        connection = get_db()
        cursor = connection.execute(
            """
            UPDATE film
            SET baslik = ?, yonetmen = ?, yapim_yili = ?
            WHERE id = ?
            """,
            (
                film_data["baslik"],
                film_data["yonetmen"],
                film_data["yapim_yili"],
                film_id,
            ),
        )
        if cursor.rowcount == 0:
            return jsonify({"hata": "Film bulunamadı"}), 404

        connection.commit()
        film = connection.execute(
            "SELECT * FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        return jsonify(dict(film))

    @app.delete("/api/filmler/<int(min=1,max=9223372036854775807):film_id>")
    def delete_film(film_id: int):
        connection = get_db()
        cursor = connection.execute(
            "DELETE FROM film WHERE id = ?",
            (film_id,),
        )
        if cursor.rowcount == 0:
            return jsonify({"hata": "Film bulunamadı"}), 404
        connection.commit()
        return "", 204

    return app


if __name__ == "__main__":
    create_app().run(port=5000, debug=False)
