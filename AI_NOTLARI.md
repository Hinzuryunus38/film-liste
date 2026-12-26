# Yapay Zekâ Kullanım Notları

Bu kayıt, sohbet içinde kullanıcı tarafından gönderilen promptları tam metinleriyle
listeler. Her kayıtta tarih, kullanılan araçlar, amaç, yanıt özeti, karar ve
gerekçe bulunur.

## Prompt 01 — Proje tasarımı ve teknoloji seçimi

- **Tarih:** 2026-12-26 12:57:34.630 UTC
- **Araç:** Araç kullanılmadı; açıklama yanıtı verildi.
- **Amaç:** API tasarımını, katmanları ve Flask seçimini kod yazmadan açıklatmak.
- **Yanıtın özeti:** Endpoint tablosu, katmanların sorumlulukları ve Flask'ın bu
  kapsam için seçilme gerekçeleri açıklandı.
- **Karar:** İlk aşamada kod yazılmadı.
- **Gerekçe:** İstek açıkça önce tasarım açıklaması istedi.
- **Tam prompt:**

```text
BPR281 Python Programlama final projesi için bir film listesi REST API'si geliştireceğim. API, izlediği veya izlemek istediği filmleri kaydetmek isteyen kullanıcıya hizmet ediyor.

Teknolojiler: Python 3.11+, Flask, sqlite3 (ORM yok), pytest.

Dosya yapısı: app.py, db.py, schema.sql, requirements.txt, pytest.ini, tests/, screenshots/, README.md, AI_NOTLARI.md, TEST_NOTLARI.md

Tablo film: id (INTEGER PRIMARY KEY AUTOINCREMENT), baslik (zorunlu, en fazla 200 karakter), yonetmen (zorunlu), yapim_yili (isteğe bağlı, 1888 ile bu yıl arası), olusturma (otomatik zaman damgası).

Endpointler: GET /, GET /api/filmler (?q= ile başlıkta arama), GET /api/filmler/<id>, POST /api/filmler, PUT /api/filmler/<id>, DELETE /api/filmler/<id>.

Henüz kod yazma. Bana endpoint tablosunu (yöntem, yol, açıklama, başarı ve hata kodları), katmanların görevlerini ve Flask'ı FastAPI yerine seçme gerekçelerini anlat.
```

## Prompt 02 — Veritabanı ve temel proje dosyaları

- **Tarih:** 2026-12-26 12:57:57.081 UTC
- **Araç:** `view`, `apply_patch`, `bash` (bağımlılık kurulumu ve doğrulama).
- **Amaç:** SQLite şeması, bağlantı katmanı, bağımlılıklar ve Git yok sayma kurallarını kurmak.
- **Yanıtın özeti:** `schema.sql`, `db.py`, `requirements.txt` ve `.gitignore`
  oluşturuldu; bağlantı yaşam döngüsü ve normalizasyon doğrulandı.
- **Karar:** Güncel yıla bağlı üst sınır şemadaki dinamik `CHECK` yerine API
  katmanında bırakıldı.
- **Gerekçe:** SQLite dinamik `strftime('now')` kullanımını `CHECK` içinde
  reddetti; alt sınır şemada tutuldu.
- **Tam prompt:**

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

## Prompt 03 — Uygulama fabrikası ve GET endpointleri

- **Tarih:** 2026-12-26 13:00:10.235 UTC
- **Araç:** `view`, `apply_patch`, `bash` (test istemcisi ve derleme doğrulaması).
- **Amaç:** Uygulama fabrikasını ve okuma endpointlerini eklemek.
- **Yanıtın özeti:** `create_app()` ve GET endpointleri eklendi; JSON kodlaması,
  arama, yapılandırılabilir veritabanı yolu ve uygulama başlangıcı kontrol edildi.
- **Karar:** Veritabanı başlangıçta `init_db()` ile hazırlanıyor; test ayarları
  `config` üzerinden verilebiliyor.
- **Gerekçe:** Bu, uygulama başlatma davranışını ve test veritabanı yalıtımını
  aynı fabrika işlevinde tutuyor.
- **Tam prompt:**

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

## Prompt 04 — POST, PUT ve DELETE

- **Tarih:** 2026-12-26 13:03:38.677 UTC
- **Araç:** `view`, `apply_patch`, `bash` (`pytest`, derleme ve test doğrulaması).
- **Amaç:** Ortak doğrulama ile film oluşturma, tam güncelleme ve silme işlemlerini eklemek.
- **Yanıtın özeti:** POST/PUT için ortak veri doğrulaması, POST/PUT/DELETE
  endpointleri ve bunları sınayan testler eklendi.
- **Karar:** İsteğe bağlı alan atlanabilir; `yapim_yili` gönderilmişse JSON
  tamsayısı olmalı, `null`, metin ve boolean kabul edilmedi.
- **Gerekçe:** “Verilirse tam sayı” kuralını Python'da `bool` değerinin `int`
  alt sınıfı olmasını da dikkate alarak uygulamak.
- **Tam prompt:**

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

## Prompt 05 — Genel hata yönetimi ve kod incelemesi

- **Tarih:** 2026-12-26 13:07:13.488 UTC
- **Araç:** `view`, `apply_patch`, `bash` (`pytest`, derleme ve hata senaryoları).
- **Amaç:** HTTP ve beklenmeyen hata yanıtlarını JSON yapmak; bağlantı, commit ve
  girdi kaynaklı hata risklerini incelemek.
- **Yanıtın özeti:** HTTP ve beklenmeyen hata işleyicileri eklendi; büyük ID
  sınırlandı; kurulum sırasında hata olursa SQLite bağlantısı kapatıldı.
- **Karar:** Olmayan kayıt işlemlerinde ayrı commit gerekmedi; başarılı
  mutasyonlardaki commit korunarak hata akışında teardown'a bırakıldı.
- **Gerekçe:** Başarılı yazma yollarında commit zaten vardı; bağlam teardown'ı
  bağlantıyı kapatıp bekleyen işlemleri sonlandırıyor.
- **Tam prompt:**

```text
app.py'ye genel hata yönetimi ekle: tüm HTTP hataları (404, 405 dahil) JSON dönsün, beklenmeyen hatalar loglansın ve ayrıntı sızdırmadan 500 JSON dönsün. Sonra app.py ve db.py'yi hata ayıklama gözüyle incele: kapanmayan bağlantı, commit eksikliği, 500'e yol açabilecek girdi var mı? Bulduklarını önce listele, sonra düzelt ve her değişikliği açıkla.
```

## Prompt 06 — T1–T10 API testleri ve ek kontroller

- **Tarih:** 2026-12-26 13:09:14.149 UTC
- **Araç:** `apply_patch`, `bash` (`pytest`, dosya ve veritabanı kontrolleri), `view`.
- **Amaç:** Test fixture'ı, istenen on senaryo ve ek doğrulama testlerini oluşturmak.
- **Yanıtın özeti:** `pytest.ini`, `tests/conftest.py` ve `tests/test_api.py`
  oluşturuldu; testler geçici SQLite dosyaları kullanacak şekilde ayarlandı.
- **Karar:** T8 aynı `tmp_path` veritabanını iki uygulama örneğine verdi;
  diğer testler ortak geçici DB fixture'ını kullandı.
- **Gerekçe:** Kalıcılık testi aynı dosyayı özellikle yeniden açmalı; testler
  varsayılan `filmler.db` dosyasına dokunmamalı.
- **Tam prompt:**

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

## Prompt 07 — README ve ilk test notları

- **Tarih:** 2026-12-26 13:11:00.047 UTC
- **Araç:** `view`, `apply_patch`, `bash` (pytest çıktısı ve Git kontrolü).
- **Amaç:** Kurulum/kullanım kılavuzu ve T1–T10 sonuç tablosu hazırlamak.
- **Yanıtın özeti:** README proje amacı, çalıştırma, endpointler ve curl
  örnekleriyle yazıldı; test notlarına T1–T10 sonuçları eklendi.
- **Karar:** Test sonuçları test kontrolleriyle sınırlı tutuldu.
- **Gerekçe:** Gerçekleşen sonuçlar ölçülebilir test kontrollerinden
  türetilebilmelidir.
- **Tam prompt:**

```text
README.md yaz: proje amacı, kurulum (pip install -r requirements.txt), çalıştırma, test (pytest), endpoint tablosu, örnek curl komutları, GitHub bağlantısı.
TEST_NOTLARI.md yaz: T1–T10 için No, test girdisi, beklenen sonuç, gerçekleşen sonuç, geçti/kaldı tablosu. Gerçekleşen sonuçları yalnızca aşağıdaki pytest çıktısına ve testlerdeki kontrollere dayandır.
```

## Prompt 08 — Proje raporu taslağı

- **Tarih:** 2026-12-26 13:14:40.081 UTC
- **Araç:** `glob`, `view`, `bash` (Git geçmişi ve kaynak durumu), `apply_patch`.
- **Amaç:** İstenen 12 bölümlü proje raporu taslağını hazırlamak.
- **Yanıtın özeti:** `RAPOR.md` oluşturuldu; AI notları ve screenshots
  bulunmadığı açıkça kaydedildi, kod açıklamaları bölümü boş bırakıldı.
- **Karar:** Eksik dosya ve görseller için içerik uydurulmadı.
- **Gerekçe:** Rapordaki bilgiler mevcut proje ve Git kayıtlarına dayanmalı.
- **Tam prompt:**

```text
RAPOR.md taslağı hazırla. Bölümler: 1 Kapak (Yunus Emre Baran, öğrenci no: [NUMARA], BPR281, tarih), 2 GitHub bağlantısı, 3 Proje tanımı ve seçim gerekçeleri, 4 Mimari, 5 Endpoint tablosu, 6 Yapay zekâ kullanım kaydı (AI_NOTLARI.md'den), 7 Kod açıklamaları (boş bırak, ben yazacağım), 8 Test sonuçları, 9 Ekran görüntüleri (screenshots/ içinden, her birinin altında açıklama), 10 Commit geçmişi, 11 Sonuç, sınırlamalar, öneriler, 12 Kaynaklar. Projede olmayan bir şey uydurma.
```

## Prompt 09 — GET / JSON içindeki açı parantezleri

- **Tarih:** 2026-12-26 13:24:35.037 UTC
- **Araç:** `view`, `bash` (ham JSON kontrolü), `apply_patch`, `pytest`.
- **Amaç:** Ana sayfa JSON'unda endpoint yolundaki `<` ve `>` karakterlerini
  olduğu gibi göstermek.
- **Yanıtın özeti:** GET `/` yanıtı standart JSON serileştirmesiyle oluşturuldu;
  ham yanıtı denetleyen test eklendi ve suite geçti.
- **Karar:** Özel serileştirme yalnız ana sayfa yanıtında kullanıldı.
- **Gerekçe:** Diğer endpointlerin serileştirme davranışını değiştirmemek.
- **Tam prompt:**

```text
GET / yanıtında <film_id> ifadesi \u003Cfilm_id\u003E olarak görünüyor. JSON çıktısında < ve > karakterleri olduğu gibi görünsün. Diğer davranışları değiştirme.
```

## Prompt 10 — Test adlarının T1–T10 olması

- **Tarih:** 2026-12-26 13:30:03.761 UTC
- **Araç:** `rg`, `bash` (`pytest`).
- **Amaç:** T1–T10 senaryolarının `test_t01`–`test_t10` adlarıyla bulunduğunu
  doğrulamak ve gerekirse testleri yeniden adlandırmak.
- **Yanıtın özeti:** İstenen adlandırmaların zaten `tests/test_api.py` içinde
  bulunduğu doğrulandı; tüm suite geçti.
- **Karar:** Testler yeniden adlandırılmadı veya silinmedi.
- **Gerekçe:** İstenen isimlendirme mevcut testlerde zaten karşılanıyordu.
- **Tam prompt:**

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

## Prompt 11 — README ve test notlarının pytest çıktısına göre güncellenmesi

- **Tarih:** 2026-12-26 13:47:09.274 UTC
- **Araç:** `view`, `apply_patch`, `bash` (Git durumu ve diff kontrolü).
- **Amaç:** README içeriğini doğrulamak ve test notlarını kullanıcı tarafından
  sağlanan tam pytest çıktısına göre güncellemek.
- **Yanıtın özeti:** README'de ana sayfanın literal açı parantez davranışı
  belgelendi; TEST_NOTLARI'na test ortamı, sonuç özeti ve T10 ham yanıt kontrolü
  eklendi.
- **Karar:** T1–T10 gerçekleşen sonuçları pytest durumları ve testlerdeki
  assert kontrollerinden çıkarıldı; ötesinde sonuç iddia edilmedi.
- **Gerekçe:** Kullanıcı gerçekleşen sonuçların yalnızca verilen pytest
  çıktısına ve test kontrollerine dayanmasını istedi.
- **Tam prompt:**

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

## Prompt 12 — AI_NOTLARI.md kaydı

- **Tarih:** 2026-12-26 13:48:34.206 UTC
- **Araç:** `apply_patch`.
- **Amaç:** Sohbet promptlarını tam metin ve kısa karar/yanıt kayıtlarıyla
  belgelendirmek; iki kod açıklaması bölümü eklemek.
- **Yanıtın özeti:** Bu dosya oluşturuldu; görünen kullanıcı promptları
  tarihleri, araçları, amaçları, yanıt özetleri, kararları ve gerekçeleriyle
  kaydedildi.
- **Karar:** Mevcut promptlar kısaltılmadan kaydedildi; kod açıklamaları
  `app.py` ve `db.py` üzerinden kısa tutuldu.
- **Gerekçe:** Kullanıcı her promptun tam metnini ve iki kod açıklamasını
  istedi.
- **Tam prompt:**

```text
AI_NOTLARI.md oluştur. Bu sohbette yazdığım her prompt için tarih, araç, amaç, promptun tam metni, yanıtın özeti, karar ve gerekçe alanları olsun. Prompt metinlerini kısaltma. Karar, gerekçe ve iki kod açıklaması bölümlerini sen kısa bir şekilde doldur
```

## Kod açıklamaları

### `app.py`

Flask uygulama fabrikası ve HTTP katmanıdır. JSON isteklerini doğrular; film
listeleme, arama, oluşturma, güncelleme ve silme endpointlerini sunar. HTTP
hatalarını JSON döndürür ve beklenmeyen hataları loglar.

### `db.py`

SQLite erişim katmanıdır. Yapılandırmadaki veritabanı yoluyla bağlantı açar,
bağlantıyı Flask uygulama bağlamında tutar ve teardown sırasında kapatır.
Satırları `sqlite3.Row` olarak döndürür ve başlık araması için `normalize`
fonksiyonunu SQLite bağlantısına kaydeder.
