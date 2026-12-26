# Film Listesi REST API — Proje Raporu

## 1. Kapak

**Hazırlayan:** Yunus Emre Baran  
**Öğrenci numarası:** [25015221011]<br>
**Ders:** BPR281 Python Programlama  
**Tarih:** 26.12.2026

## 2. GitHub bağlantısı

[Hinzuryunus38/film-liste](https://github.com/Hinzuryunus38/film-liste)

## 3. Proje tanımı ve teknoloji seçim gerekçeleri

Bu proje, izlenen veya izlenmek istenen filmleri kaydetmek, listelemek,
başlığa göre aramak, güncellemek ve silmek için geliştirilmiş bir REST API'dir.
Film kayıtlarında başlık, yönetmen, isteğe bağlı yapım yılı, otomatik ID ve
oluşturulma zamanı bulunur.

- **Python 3.11+:** Uygulamanın programlama dili ve proje gereksinimidir.
- **Flask:** Projenin sınırlı REST API kapsamındaki HTTP rotalarını ve JSON
  yanıtlarını doğrudan kurmaya uygundur. FastAPI'nin otomatik şema üretimi ve
  tür tabanlı istek doğrulaması bu kapsam için zorunlu değildir.
- **SQLite (`sqlite3`):** Harici veritabanı sunucusu gerektirmeyen dosya tabanlı
  depolama sağlar. ORM kullanılmadığından SQL sorguları doğrudan görülebilir.
- **pytest:** API davranışlarını ve doğrulamaları otomatik test etmek için
  kullanılır; testler geçici veritabanlarıyla çalışır.

## 4. Mimari

Uygulama HTTP katmanı, veritabanı erişim katmanı ve SQLite şema tanımından
oluşur:

- **`app.py`:** `create_app()` uygulama fabrikasını, endpoint'leri, istek
  doğrulamasını, JSON hata yanıtlarını ve beklenmeyen hata loglamasını içerir.
- **`db.py`:** SQLite bağlantısını `flask.g` içinde uygulama bağlamı boyunca
  tutar, `sqlite3.Row` kullanır ve teardown sırasında bağlantıyı kapatır.
  Başlık araması için `normalize` SQLite fonksiyonunu kaydeder.
- **`schema.sql`:** Film tablosunu `CREATE TABLE IF NOT EXISTS` ile oluşturur;
  kayıtları silmeden tekrar çalıştırılabilir. 1888 alt sınırı veritabanında,
  güncel yıla göre değişen üst sınır API doğrulamasında uygulanır.
- **`tests/`:** `conftest.py` her test için `tmp_path` altında ayrı veritabanı
  sağlar. `test_api.py` T1–T10 senaryolarını; `test_app.py` ek endpoint,
  doğrulama ve hata yönetimi durumlarını test eder.
- **`requirements.txt` ve `pytest.ini`:** Bağımlılıkları ve pytest'in proje
  kökünden modül bulma ayarını belirtir.

## 5. Endpoint tablosu

| Yöntem | Yol | Açıklama | Başarı kodu | Hata kodları |
|---|---|---|---|---|
| `GET` | `/` | API adı, açıklaması ve endpoint listesini döndürür. | `200` | `500` |
| `GET` | `/api/filmler` | Film listesini döndürür; `q` parametresiyle başlıkta büyük/küçük harf duyarsız arama yapar. | `200` | `500` |
| `GET` | `/api/filmler/<film_id>` | ID'ye göre film getirir. | `200` | `404`, `500` |
| `POST` | `/api/filmler` | Doğrulanmış film kaydı oluşturur. | `201` | `400`, `500` |
| `PUT` | `/api/filmler/<film_id>` | Kaydı tam olarak günceller; ID ve oluşturulma zamanı değişmez. | `200` | `400`, `404`, `500` |
| `DELETE` | `/api/filmler/<film_id>` | Film kaydını siler; başarı yanıtı boş gövdelidir. | `204` | `404`, `500` |

Hata yanıtları `{"hata": "açıklama"}` biçimindedir. Geçersiz JSON veya alan
değerleri `400`, bulunmayan kayıtlar `404` döndürür. Desteklenmeyen HTTP
yöntemleri de JSON hata yanıtı verir.

## 6. Yapay zekâ kullanım kaydı

`AI_NOTLARI.md` dosyasındaki kullanıcı promptları tam metinleriyle aşağıda
verilmiştir.

### Prompt 01

```text
BPR281 Python Programlama final projesi için bir film listesi REST API'si geliştireceğim. API, izlediği veya izlemek istediği filmleri kaydetmek isteyen kullanıcıya hizmet ediyor.

Teknolojiler: Python 3.11+, Flask, sqlite3 (ORM yok), pytest.

Dosya yapısı: app.py, db.py, schema.sql, requirements.txt, pytest.ini, tests/, screenshots/, README.md, AI_NOTLARI.md, TEST_NOTLARI.md

Tablo film: id (INTEGER PRIMARY KEY AUTOINCREMENT), baslik (zorunlu, en fazla 200 karakter), yonetmen (zorunlu), yapim_yili (isteğe bağlı, 1888 ile bu yıl arası), olusturma (otomatik zaman damgası).

Endpointler: GET /, GET /api/filmler (?q= ile başlıkta arama), GET /api/filmler/<id>, POST /api/filmler, PUT /api/filmler/<id>, DELETE /api/filmler/<id>.

Henüz kod yazma. Bana endpoint tablosunu (yöntem, yol, açıklama, başarı ve hata kodları), katmanların görevlerini ve Flask'ı FastAPI yerine seçme gerekçelerini anlat.
```

### Prompt 02

```text
Plana göre schema.sql, db.py, requirements.txt (flask, pytest) ve .gitignore (*.db, __pycache__/, .pytest_cache/, .env, .venv/, *.zip) dosyalarını oluştur.

Kurallar:
- schema.sql CREATE TABLE IF NOT EXISTS kullansın, açıklayıcı yorumlar içersin.
- Veritabanı yolu app.config["DATABASE"] değerinden okunsun, testler farklı bir dosya verebilsin.
- Bağlantı istek başına flask.g içinde tutulsun ve teardown_appcontext ile kapatılsın.
- row_factory sqlite3.Row olsun.
- init_db() mevcut verileri silmesin.
- SQL'de Türkçe arama için normalize adlı bir SQLite fonksiyonu kaydet: önce "İ" ve "ı" harflerini "i" yap, sonra casefold() uygula.
```

### Prompt 03

```text
app.py dosyasını oluştur:
- create_app(config=None) fonksiyonu olsun, varsayılan veritabanı filmler.db olsun ve açılışta init_db çalışsın.
- GET / API adını, kısa açıklamayı ve endpoint listesini JSON döndürsün.
- GET /api/filmler kayıtları dizi olarak döndürsün. ?q= verilirse başlıkta büyük/küçük harf duyarsız arasın (instr ve normalize kullan). q boşsa tüm kayıtlar dönsün.
- GET /api/filmler/<int:film_id> tek kaydı döndürsün, yoksa 404 ve {"hata": "..."}.
- Tüm SQL sorguları parametreli olsun.
- JSON çıktısında Türkçe karakterler bozulmasın, anahtar sırası korunsun.
- python app.py ile 5000 portunda çalışsın, debug kapalı olsun.
```

### Prompt 04

```text
app.py'ye POST, PUT ve DELETE endpointlerini ekle.

Doğrulama tek bir fonksiyonda olsun, POST ve PUT aynı fonksiyonu kullansın:
- Gövde geçerli bir JSON nesnesi değilse 400.
- baslik ve yonetmen metin olmalı, kırpıldıktan sonra boş olmamalı. baslik en fazla 200 karakter.
- yapim_yili isteğe bağlı. Verilirse tam sayı olmalı (true/false ve metin kabul edilmesin), 1888 ile içinde bulunulan yıl arasında olmalı.

Davranış:
- POST 201 ve oluşan kaydın tamamını döndürsün.
- PUT tam güncelleme olsun (baslik ve yonetmen zorunlu), id ve olusturma değişmesin. Kayıt yoksa 404, veri hatalıysa 400.
- DELETE 204 ve boş gövde döndürsün, kayıt yoksa 404.
- Hatalar {"hata": "açıklama"} biçiminde olsun.
```

### Prompt 05

```text
app.py'ye genel hata yönetimi ekle: tüm HTTP hataları (404, 405 dahil) JSON dönsün, beklenmeyen hatalar loglansın ve ayrıntı sızdırmadan 500 JSON dönsün. Sonra app.py ve db.py'yi hata ayıklama gözüyle incele: kapanmayan bağlantı, commit eksikliği, 500'e yol açabilecek girdi var mı? Bulduklarını önce listele, sonra düzelt ve her değişikliği açıkla.
```

### Prompt 06

```text
tests/test_api.py, tests/conftest.py ve pytest.ini (pythonpath = .) dosyalarını oluştur. Her test tmp_path içinde ayrı bir veritabanı kullansın, filmler.db'ye dokunmasın.

Şu senaryoların her biri için adı t01...t10 ile numaralanmış test yaz:
T1 veri yokken GET /api/filmler: 200 ve boş dizi
T2 geçerli POST: 201, yanıtta id ve kayıt bilgisi
T3 baslik eksik POST: 400 ve JSON hata
T4 GET /api/filmler/9999: 404
T5 PUT ile yonetmen değiştir, sonra GET: 200 ve yeni değer
T6 DELETE 204, sonra GET 404
T7 ?q= ile karışık büyük/küçük harfli parça arama: yalnız eşleşenler
T8 aynı veritabanıyla uygulamayı yeniden oluştur: kayıtlar korunur
T9 bozuk JSON ile POST: 400
T10 GET /: 200, API adı ve endpoint listesi
Ayrıca geçersiz yapim_yili, 200 karakterden uzun baslik ve Türkçe karakterli arama için ek testler yaz.
```

### Prompt 07

```text
README.md yaz: proje amacı, kurulum (pip install -r requirements.txt), çalıştırma, test (pytest), endpoint tablosu, örnek curl komutları, GitHub bağlantısı.
TEST_NOTLARI.md yaz: T1–T10 için No, test girdisi, beklenen sonuç, gerçekleşen sonuç, geçti/kaldı tablosu. Gerçekleşen sonuçları yalnızca aşağıdaki pytest çıktısına ve testlerdeki kontrollere dayandır.
```

### Prompt 08

```text
RAPOR.md taslağı hazırla. Bölümler: 1 Kapak (Yunus Emre Baran, öğrenci no: [NUMARA], BPR281, tarih), 2 GitHub bağlantısı, 3 Proje tanımı ve seçim gerekçeleri, 4 Mimari, 5 Endpoint tablosu, 6 Yapay zekâ kullanım kaydı (AI_NOTLARI.md'den), 7 Kod açıklamaları (boş bırak, ben yazacağım), 8 Test sonuçları, 9 Ekran görüntüleri (screenshots/ içinden, her birinin altında açıklama), 10 Commit geçmişi, 11 Sonuç, sınırlamalar, öneriler, 12 Kaynaklar. Projede olmayan bir şey uydurma.
```

### Prompt 09

```text
GET / yanıtında <film_id> ifadesi \u003Cfilm_id\u003E olarak görünüyor. JSON çıktısında < ve > karakterleri olduğu gibi görünsün. Diğer davranışları değiştirme.
```

### Prompt 10

```text
Mevcut testleri silmeden, şartnamedeki şu senaryoların her biri için adı test_t01 ... test_t10 ile başlayan testler olsun (zaten karşılayan test varsa yeniden adlandır):
T1 veri yokken GET /api/filmler: 200 ve boş dizi
T2 geçerli POST: 201, yanıtta id ve kayıt bilgisi
T3 baslik eksik POST: 400 ve JSON hata
T4 GET /api/filmler/9999: 404
T5 PUT ile yonetmen değiştir, sonra GET: 200 ve yeni değer
T6 DELETE 204, sonra GET 404
T7 ?q= ile karışık büyük/küçük harfli parça arama: yalnız eşleşenler
T8 aynı veritabanıyla uygulamayı yeniden oluştur: kayıtlar korunur
T9 bozuk JSON ile POST: 400
T10 GET /: 200, API adı ve endpoint listesi
```

### Prompt 11

```text
README.md yaz: proje amacı, kurulum (pip install -r requirements.txt), çalıştırma, test (pytest), endpoint tablosu, örnek curl komutları, GitHub bağlantısı.
TEST_NOTLARI.md yaz: T1–T10 için No, test girdisi, beklenen sonuç, gerçekleşen sonuç, geçti/kaldı tablosu. Gerçekleşen sonuçları yalnızca aşağıdaki pytest çıktısına ve testlerdeki kontrollere dayandır.  "platform linux -- Python 3.14.2, pytest-9.2.0, pluggy-1.7.0 -- /home/codespace/.python/current/bin/python
cachedir: .pytest_cache
rootdir: /workspaces/film-liste
configfile: pytest.ini
plugins: platformdirs-4.14.0, anyio-4.15.1
collected 49 items

tests/test_api.py::test_t01_empty_film_list PASSED                                      [  2%]
tests/test_api.py::test_t02_valid_post_returns_created_film PASSED                      [  4%]
tests/test_api.py::test_t03_post_without_title_returns_json_error PASSED                [  6%]
tests/test_api.py::test_t04_get_missing_film_returns_404 PASSED                         [  8%]
tests/test_api.py::test_t05_put_changes_director_and_get_returns_new_value PASSED       [ 10%]
tests/test_api.py::test_t06_delete_returns_204_then_get_returns_404 PASSED              [ 12%]
tests/test_api.py::test_t07_search_matches_case_insensitive_title_fragment PASSED       [ 14%]
tests/test_api.py::test_t08_recreating_app_preserves_database_records PASSED            [ 16%]
tests/test_api.py::test_t09_malformed_json_post_returns_400 PASSED                      [ 18%]
tests/test_api.py::test_t10_root_returns_api_name_and_endpoint_list PASSED              [ 20%]
tests/test_api.py::test_invalid_yapim_yili_returns_400[True] PASSED                     [ 22%]
tests/test_api.py::test_invalid_yapim_yili_returns_400[2020] PASSED                     [ 24%]
tests/test_api.py::test_invalid_yapim_yili_returns_400[None] PASSED                     [ 26%]
tests/test_api.py::test_invalid_yapim_yili_returns_400[1887] PASSED                     [ 28%]
tests/test_api.py::test_invalid_yapim_yili_returns_400[2027] PASSED                     [ 30%]
tests/test_api.py::test_title_longer_than_200_characters_returns_400 PASSED             [ 32%]
tests/test_api.py::test_search_normalizes_turkish_characters PASSED                     [ 34%]
tests/test_app.py::test_post_creates_and_returns_complete_film PASSED                   [ 36%]
tests/test_app.py::test_put_updates_film_without_changing_id_or_creation_time PASSED    [ 38%]
tests/test_app.py::test_delete_returns_empty_body_and_missing_id_returns_json_404 PASSED [ 40%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-None] PASSED         [ 42%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload1] PASSED     [ 44%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload2] PASSED     [ 46%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload3] PASSED     [ 48%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload4] PASSED     [ 51%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload5] PASSED     [ 53%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload6] PASSED     [ 55%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload7] PASSED     [ 57%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload8] PASSED     [ 59%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload9] PASSED     [ 61%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[post-payload10] PASSED    [ 63%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-None] PASSED          [ 65%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload1] PASSED      [ 67%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload2] PASSED      [ 69%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload3] PASSED      [ 71%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload4] PASSED      [ 73%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload5] PASSED      [ 75%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload6] PASSED      [ 77%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload7] PASSED      [ 79%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload8] PASSED      [ 81%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload9] PASSED      [ 83%]
tests/test_app.py::test_post_and_put_reject_invalid_film_data[put-payload10] PASSED     [ 85%]
tests/test_app.py::test_post_and_put_reject_malformed_json PASSED                       [ 87%]
tests/test_app.py::test_put_and_delete_return_json_404_for_missing_film PASSED          [ 89%]
tests/test_app.py::test_http_errors_are_json[get-/bilinmeyen-yol-404] PASSED            [ 91%]
tests/test_app.py::test_http_errors_are_json[post-/-405] PASSED                         [ 93%]
tests/test_app.py::test_http_errors_are_json[get-/api/filmler/9223372036854775808-404] PASSED [ 95%]
tests/test_app.py::test_unexpected_error_is_logged_and_details_are_hidden PASSED        [ 97%]
tests/test_app.py::test_connection_is_closed_if_sqlite_function_registration_fails PASSED [100%]

===================================== 49 passed in 0.48s ======================================"
```

### Prompt 12

```text
AI_NOTLARI.md oluştur. Bu sohbette yazdığım her prompt için tarih, araç, amaç, promptun tam metni, yanıtın özeti, karar ve gerekçe alanları olsun. Prompt metinlerini kısaltma. Karar, gerekçe ve iki kod açıklaması bölümlerini sen kısa bir şekilde doldur
```

## 7. Kod açıklamaları


## 8. Test sonuçları

TEST_NOTLARI.md'deki pytest özeti:

```text
platform linux -- Python 3.14.2, pytest-9.2.0, pluggy-1.7.0
rootdir: /workspaces/film-liste
configfile: pytest.ini
collected 49 items
49 passed in 0.48s
```

| No | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Durum |
|---|---|---|---|---|
| T1 | Kayıt yokken `GET /api/filmler` | `200` ve boş dizi | `200`; JSON yanıtı `[]` oldu. | Geçti |
| T2 | Geçerli başlık ve yönetmen ile `POST /api/filmler` | `201`; yanıtta ID ve kayıt bilgileri | `201`; ID, başlık, yönetmen, `yapim_yili` ve `olusturma` alanları kontrolü geçti. | Geçti |
| T3 | `baslik` olmadan POST | `400` ve JSON hata alanı | `400`; yanıt JSON'unda `hata` alanı bulundu. | Geçti |
| T4 | `GET /api/filmler/9999` | `404` ve JSON hata alanı | `404`; yanıt JSON'unda `hata` alanı bulundu. | Geçti |
| T5 | Önce film oluşturma, sonra PUT ile yönetmeni değiştirme ve GET | GET `200`; yeni yönetmen değeri | PUT ve GET `200`; GET yanıtındaki yönetmen yeni değerle eşleşti. | Geçti |
| T6 | Film oluşturma, DELETE, ardından GET | DELETE `204` ve boş gövde; GET `404` | DELETE `204` ve boş gövde döndürdü; sonraki GET `404` oldu. | Geçti |
| T7 | İki film ekleyip `?q=dArK` araması | `200`; yalnızca eşleşen başlık | `200`; sonuç listesi yalnızca `The Dark Knight` başlığını içerdi. | Geçti |
| T8 | Aynı `tmp_path` veritabanıyla uygulamayı yeniden oluşturma | Önceki kayıt korunmalı | İkinci uygulamanın liste yanıtı `Kalıcı Film` kaydını içerdi. | Geçti |
| T9 | Bozuk JSON gövdesiyle POST | `400` ve JSON hata alanı | `400`; yanıt JSON'unda `hata` alanı bulundu. | Geçti |
| T10 | `GET /` | `200`; API adı ve endpoint listesi | `200`; `Film Listesi API`, boş olmayan endpoint listesi ve `<film_id>` yolunun ham yanıtta korunması kontrol edildi. | Geçti |

## 9. Ekran görüntüleri

![GET / API ana sayfası](screenshots/01_ana_sayfa.png)

*API adı, açıklaması ve endpoint listesinin JSON yanıtı. Bu ekran görüntüsünde
parametreli yol `\u003Cfilm_id\u003E` biçiminde görünmektedir.*

![Film oluşturma yanıtı](screenshots/02_post_201.png)

*POST isteğinin `201 Created` yanıtı ve oluşturulan film kaydının alanları.*

![Geçersiz istek yanıtı](screenshots/03_hata_400.png)

*Başlık alanı eksik POST isteğine verilen `400 Bad Request` JSON yanıtı.*

![Bulunmayan film yanıtı](screenshots/04_hata_404.png)

*Bulunmayan film ID'si için verilen `404 Not Found` JSON yanıtı.*

![Pytest sonuç ekranı](screenshots/05_pytest.png)

*Pytest çıktısında 49 testin geçtiğini gösteren terminal görüntüsü.*

## 10. Commit geçmişi

Depodaki Git geçmişinde görülen commit'ler:

| Commit | Tarih | Mesaj |
|---|---|---|---|
| `4ff1bd8` | 2026-12-26 | Yapay zeka kullanim notlari |
| `5d9cfa1` | 2026-12-26 | README ve test notlari |
| `147593f` | 2026-12-26 | Ekran goruntuleri |
| `375678b` | 2026-12-26 | Pytest testleri |
| `aa90315` | 2026-12-26 | Pytest testleri |
| `8f383e2` | 2026-12-26 | Merkezi hata yonetimi ve duzeltmeler |
| `528378f` | 2026-12-26 | CRUD islemleri ve veri dogrulama |
| `a82d6f6` | 2026-12-26 | Ana endpoint ve film okuma islemleri |
| `3ea4309` | 2026-12-26 | Veritabani semasi ve baglanti katmani |
| `13323f8` | 2026-12-26 | Initial commit |

## 11. Sonuç, sınırlamalar ve öneriler

Proje, SQLite üzerinde film kayıtları için listeleme, arama, tek kayıt
getirme, oluşturma, güncelleme ve silme işlemlerini sunar. Otomatik testler
endpoint'lerin temel başarı ve hata davranışlarını doğrular.

Mevcut kapsamda kullanıcı hesabı veya kimlik doğrulama, sayfalama ve kullanıcı
başına ayrı film listeleri bulunmaz. Bu nedenle kayıtlar tek bir veritabanı
tablosunda ortak olarak tutulur. Gelecek çalışmalar için kullanıcı
yetkilendirmesi, sayfalama ve şema değişiklikleri için migration desteği
değerlendirilebilir. Teslim öncesinde ayrıca `AI_NOTLARI.md` kaydı ve
`screenshots/` görselleri eklenmelidir.

## 12. Kaynaklar

- Proje kaynak kodu ve belgeleri: [GitHub deposu](https://github.com/Hinzuryunus38/film-liste)
- Flask resmi dokümantasyonu: <https://flask.palletsprojects.com/>
- Python `sqlite3` dokümantasyonu: <https://docs.python.org/3/library/sqlite3.html>
- pytest resmi dokümantasyonu: <https://docs.pytest.org/>

## Eksik kalanlar

- Bölüm 7, kullanıcı isteği doğrultusunda boş bırakılmıştır; kod açıklamaları
  kullanıcı tarafından eklenecektir.
- `01_ana_sayfa.png` görüntüsü mevcut API yanıtından önce alınmış görünmektedir:
  burada `<film_id>` kaçışlı gösterilirken güncel T10 testi ham yanıtta literal
  `<film_id>` bulunduğunu doğrular. Görüntünün güncel çıktıyla yeniden alınması
  önerilir.
