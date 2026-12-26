from flask import Flask, jsonify, request

from db import get_db, init_app as init_db_app, init_db


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(DATABASE="filmler.db")
    if config is not None:
        app.config.update(config)

    app.json.ensure_ascii = False
    app.json.sort_keys = False

    init_db_app(app)
    with app.app_context():
        init_db()

    @app.get("/")
    def index():
        return jsonify(
            {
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
                ],
            }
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

    @app.get("/api/filmler/<int:film_id>")
    def get_film(film_id: int):
        film = get_db().execute(
            "SELECT * FROM film WHERE id = ?",
            (film_id,),
        ).fetchone()
        if film is None:
            return jsonify({"hata": "Film bulunamadı"}), 404
        return jsonify(dict(film))

    return app


if __name__ == "__main__":
    create_app().run(port=5000, debug=False)
