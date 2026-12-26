-- Film kayıtları. id otomatik artar; olusturma kaydın oluşturulma zamanını tutar.
-- Yapım yılının güncel yıla göre değişen üst sınırı API katmanında doğrulanır.
CREATE TABLE IF NOT EXISTS film (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL
        CHECK (length(trim(baslik)) > 0 AND length(baslik) <= 200),
    yonetmen TEXT NOT NULL
        CHECK (length(trim(yonetmen)) > 0),
    yapim_yili INTEGER
        CHECK (yapim_yili IS NULL OR yapim_yili >= 1888),
    olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
