# Test Notları

T1–T10 sonuçları, `pytest -q` çıktısı ve [tests/test_api.py](tests/test_api.py)
içindeki test kontrollerine göre kaydedilmiştir.

Son çalıştırma çıktısı:

```text
platform linux -- Python 3.14.2, pytest-9.2.0, pluggy-1.7.0
rootdir: /workspaces/film-liste
configfile: pytest.ini
collected 49 items
...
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
