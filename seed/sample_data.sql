-- Örnek Veri Ekleme Scripti
-- Bu dosya test ve geliştirme için örnek veriler içerir

-- Örnek kullanıcılar (şifre: "test123" için hash)
-- Gerçek uygulamada bu hash'ler bcrypt ile oluşturulmalıdır
INSERT OR IGNORE INTO kullanicilar (id, kullanici_adi, email, sifre_hash) VALUES
(1, 'test_kullanici', 'test@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqJqZ5q5Xe'), -- test123
(2, 'demo_kullanici', 'demo@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqJqZ5q5Xe'); -- test123

-- Örnek bitkiler
INSERT OR IGNORE INTO bitkiler (id, kullanici_id, isim, tur, bilimsel_isim, ekim_tarihi, notlar) VALUES
(1, 1, 'Domates Fidesi', 'Domates', 'Solanum lycopersicum', '2024-01-15', 'Balkonda yetiştirilen domates fidesi. Günde 2 kez sulama yapılıyor.'),
(2, 1, 'Biber', 'Acı Biber', 'Capsicum annuum', '2024-02-01', 'Saksıda yetiştirilen acı biber. Güneş alan bir yerde konumlandırıldı.'),
(3, 1, 'Fesleğen', 'Fesleğen', 'Ocimum basilicum', '2024-01-20', 'Mutfak penceresinde yetiştirilen fesleğen. Yaprakları taze tüketiliyor.'),
(4, 2, 'Maydanoz', 'Maydanoz', 'Petroselinum crispum', '2024-02-10', 'Bahçede yetiştirilen maydanoz.'),
(5, 2, 'Nane', 'Nane', 'Mentha spicata', '2024-01-25', 'Saksıda yetiştirilen nane. Çok hızlı büyüyor.');

-- Örnek sensör verileri (son 30 gün için rastgele veriler)
-- Bu veriler test amaçlıdır, gerçek uygulamada sensörlerden gelecektir
INSERT OR IGNORE INTO sensor_verileri (bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar) VALUES
-- Bitki 1 (Domates) için veriler
(1, datetime('now', '-1 day', '-2 hours'), 65.5, 72.3, 24.8, 850, 6.5, 'Sabah ölçümü'),
(1, datetime('now', '-1 day', '+4 hours'), 68.2, 75.1, 26.2, 1200, 6.5, 'Öğle ölçümü'),
(1, datetime('now', '-1 day', '+10 hours'), 62.1, 70.8, 23.5, 450, 6.6, 'Akşam ölçümü'),
(1, datetime('now', '-2 days'), 64.3, 71.5, 25.1, 900, 6.5, NULL),
(1, datetime('now', '-3 days'), 66.8, 73.2, 24.9, 1100, 6.4, NULL),
(1, datetime('now', '-7 days'), 63.5, 70.1, 23.8, 800, 6.5, 'Haftalık kontrol'),
-- Bitki 2 (Biber) için veriler
(2, datetime('now', '-1 day', '-1 hour'), 58.2, 68.5, 26.5, 950, 6.8, 'Sabah ölçümü'),
(2, datetime('now', '-1 day', '+5 hours'), 61.5, 71.2, 27.8, 1300, 6.7, 'Öğle ölçümü'),
(2, datetime('now', '-2 days'), 59.8, 69.3, 25.9, 1000, 6.8, NULL),
(2, datetime('now', '-5 days'), 60.1, 70.0, 26.2, 1050, 6.7, NULL),
-- Bitki 3 (Fesleğen) için veriler
(3, datetime('now', '-1 day'), 55.3, 65.2, 22.5, 600, 7.0, 'İç mekan bitkisi'),
(3, datetime('now', '-3 days'), 56.1, 66.0, 22.8, 580, 7.0, NULL),
(3, datetime('now', '-7 days'), 54.8, 64.5, 22.2, 620, 7.1, 'Haftalık kontrol'),
-- Bitki 4 (Maydanoz) için veriler
(4, datetime('now', '-1 day'), 70.5, 78.3, 20.5, 1100, 6.2, 'Bahçe bitkisi'),
(4, datetime('now', '-4 days'), 69.8, 77.1, 20.2, 1080, 6.3, NULL),
-- Bitki 5 (Nane) için veriler
(5, datetime('now', '-1 day'), 68.2, 75.5, 21.8, 900, 6.5, 'Sulama yapıldı'),
(5, datetime('now', '-6 days'), 67.5, 74.8, 21.5, 880, 6.6, NULL);


