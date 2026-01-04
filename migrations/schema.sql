-- Bitki Takip Sistemi - Veritabanı Şeması
-- SQLite veritabanı için tablo tanımlamaları

-- Kullanıcılar tablosu
CREATE TABLE IF NOT EXISTS kullanicilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_adi TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    sifre_hash TEXT NOT NULL,
    olusturulma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    guncelleme_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Bitkiler tablosu
CREATE TABLE IF NOT EXISTS bitkiler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_id INTEGER NOT NULL,
    isim TEXT NOT NULL,
    tur TEXT NOT NULL,
    bilimsel_isim TEXT,
    ekim_tarihi DATE NOT NULL,
    notlar TEXT,
    olusturulma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    guncelleme_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id) ON DELETE CASCADE
);

-- Sensör verileri tablosu
CREATE TABLE IF NOT EXISTS sensor_verileri (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bitki_id INTEGER NOT NULL,
    zaman_damgasi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    nem REAL,
    toprak_nemi REAL,
    sicaklik REAL,
    isik REAL,
    toprak_ph REAL,
    notlar TEXT,
    FOREIGN KEY (bitki_id) REFERENCES bitkiler(id) ON DELETE CASCADE
);

-- İndeksler (performans için)
CREATE INDEX IF NOT EXISTS idx_bitkiler_kullanici_id ON bitkiler(kullanici_id);
CREATE INDEX IF NOT EXISTS idx_sensor_verileri_bitki_id ON sensor_verileri(bitki_id);
CREATE INDEX IF NOT EXISTS idx_sensor_verileri_zaman_damgasi ON sensor_verileri(zaman_damgasi);
CREATE INDEX IF NOT EXISTS idx_kullanicilar_email ON kullanicilar(email);
CREATE INDEX IF NOT EXISTS idx_kullanicilar_kullanici_adi ON kullanicilar(kullanici_adi);

-- Güncelleme tarihi trigger'ı
CREATE TRIGGER IF NOT EXISTS bitkiler_guncelleme_tarihi 
AFTER UPDATE ON bitkiler
BEGIN
    UPDATE bitkiler SET guncelleme_tarihi = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

CREATE TRIGGER IF NOT EXISTS kullanicilar_guncelleme_tarihi 
AFTER UPDATE ON kullanicilar
BEGIN
    UPDATE kullanicilar SET guncelleme_tarihi = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;


