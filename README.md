# Film Listesi REST API

## Proje amacı

Bu proje, kullanıcıların izledikleri veya izlemek istedikleri filmleri kaydedip
listeleyebilmeleri için geliştirilmiş bir REST API'dir. Python 3.11+, Flask ve
yerleşik `sqlite3` modülü kullanılır; ORM kullanılmaz.

## Kurulum

Python 3.11 veya üzeri bir sürüm gereklidir. Proje bağımlılıklarını kurun:

```bash
pip install -r requirements.txt
```

## Çalıştırma

Proje dizininde:

```bash
python app.py
```

API varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır. Veritabanı
dosyası varsayılan olarak çalışma dizininde `filmler.db` adıyla oluşturulur.

## Test

Proje dizininde tüm testleri çalıştırın:

```bash
pytest
```

Her test kendi geçici veritabanını kullanır; testler `filmler.db` dosyasına
bağlanmaz.

## Endpointler

| Yöntem | Yol | Açıklama | Başarı kodları | Hata kodları |
|---|---|---|---|---|
| `GET` | `/` | API adını, açıklamasını ve endpoint listesini döndürür. | `200` | `500` |
| `GET` | `/api/filmler` | Film listesini döndürür. İsteğe bağlı `q` parametresiyle başlıkta büyük/küçük harf duyarsız arama yapar. | `200` | `500` |
| `GET` | `/api/filmler/<film_id>` | ID'ye göre tek film getirir. | `200` | `404`, `500` |
| `POST` | `/api/filmler` | Yeni film oluşturur. `baslik` ve `yonetmen` zorunludur; `yapim_yili` isteğe bağlıdır. | `201` | `400`, `500` |
| `PUT` | `/api/filmler/<film_id>` | Filmi tam olarak günceller; `baslik` ve `yonetmen` zorunludur. | `200` | `400`, `404`, `500` |
| `DELETE` | `/api/filmler/<film_id>` | Filmi siler. Başarılı yanıtta gövde dönmez. | `204` | `404`, `500` |

Hata yanıtları `{"hata": "açıklama"}` biçimindedir. Geçersiz JSON ve alanlar
`400`, bulunmayan film `404` döndürür. Beklenmeyen sunucu hataları ayrıntı
sızdırmadan `500` yanıtı verir. Ana sayfa yanıtındaki endpoint yollarında
`<` ve `>` karakterleri JSON içinde olduğu gibi korunur.

Film alanları:

- `baslik`: Kırpıldıktan sonra boş olmamalı ve en fazla 200 karakter olmalıdır.
- `yonetmen`: Kırpıldıktan sonra boş olmamalıdır.
- `yapim_yili`: Atlanabilir; verilirse 1888 ile içinde bulunulan yıl arasında
  bir tam sayı olmalıdır.
- `id` ve `olusturma`: Veritabanı tarafından oluşturulur.

## Örnek curl komutları

API bilgilerini ve tüm filmleri alın:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/api/filmler
```

Başlıkta arama yapın ve ID ile film alın:

```bash
curl 'http://127.0.0.1:5000/api/filmler?q=dark'
curl http://127.0.0.1:5000/api/filmler/1
```

Film oluşturun:

```bash
curl -X POST http://127.0.0.1:5000/api/filmler \
  -H 'Content-Type: application/json' \
  -d '{"baslik":"Örnek Film","yonetmen":"Örnek Yönetmen","yapim_yili":2020}'
```

Filmi tamamen güncelleyin ve silin:

```bash
curl -X PUT http://127.0.0.1:5000/api/filmler/1 \
  -H 'Content-Type: application/json' \
  -d '{"baslik":"Güncellenmiş Film","yonetmen":"Yeni Yönetmen"}'

curl -X DELETE http://127.0.0.1:5000/api/filmler/1
```

## GitHub

Kaynak kod: [Hinzuryunus38/film-liste](https://github.com/Hinzuryunus38/film-liste)
