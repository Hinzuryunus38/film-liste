# Film Listesi REST API — Proje Raporu

## 1. Kapak

**Hazırlayan:** Yunus Emre Baran  
**Öğrenci numarası:** [NUMARA]  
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

Depoda `AI_NOTLARI.md` dosyası bulunmadığından bu bölüme aktarılabilecek bir
kullanım kaydı mevcut değildir. İçerik uydurulmamıştır; teslimden önce gerçek
kayıt `AI_NOTLARI.md` oluşturularak bu bölüme eklenmelidir.

## 7. Kod açıklamaları


## 8. Test sonuçları

Son doğrulamada `pytest -q` komutu aşağıdaki sonucu verdi:

```text
.................................................
49 passed in 0.45s
```

T1–T10 senaryolarının her biri geçti. Test girdileri, beklenen ve gerçekleşen
sonuçlar [TEST_NOTLARI.md](TEST_NOTLARI.md) dosyasında ayrı ayrı kayıtlıdır.
Ek testler geçersiz yapım yılı, 200 karakter sınırı, Türkçe karakterli arama,
HTTP hata yanıtları ve beklenmeyen hata loglamasını kapsar.

## 9. Ekran görüntüleri

Depoda `screenshots/` klasörü bulunmadığından bu taslağa eklenebilecek ekran
görüntüsü yoktur. Gerçek ekran görüntüleri eklendiğinde her görselin altına
görselin neyi gösterdiğini açıklayan bir başlık yazılmalıdır.

## 10. Commit geçmişi

Depodaki Git geçmişinde görülen commit'ler:

| Commit | Tarih | Yazar | Mesaj |
|---|---|---|---|
| `aa90315` | 2026-12-26 | Yunus Emre Baran | Pytest testleri |
| `8f383e2` | 2026-12-26 | Yunus Emre Baran | Merkezi hata yonetimi ve duzeltmeler |
| `528378f` | 2026-12-26 | Yunus Emre Baran | CRUD islemleri ve veri dogrulama |
| `a82d6f6` | 2026-12-26 | Yunus Emre Baran | Ana endpoint ve film okuma islemleri |
| `3ea4309` | 2026-12-26 | Yunus Emre Baran | Veritabani semasi ve baglanti katmani |
| `13323f8` | 2026-12-26 | Yunus Emre Baran | Initial commit |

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
