# 🌱 Bitki Takip Sistemi

Bitkilerinizi takip edin, sensör verilerini analiz edin ve sağlıklı bir bahçe yetiştirin.

## 📋 Özellikler

- ✅ Kullanıcı yönetimi (kayıt, giriş, şifre değiştirme)
- 🌿 Bitki yönetimi (ekleme, güncelleme, silme, listeleme)
- 📊 Sensör verisi takibi (nem, sıcaklık, ışık, toprak pH)
- 📅 Takvim ve analitik (günlük, haftalık, aylık, yıllık özetler)
- 🤖 Akıllı chatbot (bitki bilgisi ve yetiştirme ipuçları)
- 🎨 Modern ve kullanıcı dostu React arayüzü

## 🛠️ Teknolojiler

### Backend
- Python 3.11+
- Flask (RESTful API)
- SQLite (veritabanı)
- JWT (kimlik doğrulama)
- bcrypt (şifre hash'leme)

### Frontend
- React 18
- React Router
- Axios (HTTP istekleri)
- Vite (build tool)

## 📦 Kurulum

### Gereksinimler

- Python 3.11 veya üzeri
- Node.js 18 veya üzeri
- npm veya yarn

### Backend Kurulumu

1. Python sanal ortamı oluşturun:
```bash
python -m venv venv
```

2. Sanal ortamı aktifleştirin:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt
```

4. Veritabanını oluşturun:
```bash
python -c "from app.repositories.veritabani import veritabani_olustur; veritabani_olustur('bitki_takip.db')"
```

5. Örnek verileri yükleyin (opsiyonel):
```bash
python -c "import sqlite3; conn = sqlite3.connect('bitki_takip.db'); conn.executescript(open('seed/sample_data.sql', encoding='utf-8').read()); conn.commit(); conn.close()"
```

### Frontend Kurulumu

1. Frontend dizinine gidin:
```bash
cd frontend
```

2. Bağımlılıkları yükleyin:
```bash
npm install
```

## 🚀 Çalıştırma

### Backend

```bash
# Ana dizinde
python app/main.py
```

Backend varsayılan olarak `http://localhost:5000` adresinde çalışacaktır.

### Frontend

```bash
# frontend dizininde
npm run dev
```

Frontend varsayılan olarak `http://localhost:5173` adresinde çalışacaktır.

## 🔧 Yapılandırma

Ortam değişkenleri için `.env` dosyası oluşturabilirsiniz:

```env
# Backend
SECRET_KEY=gizli-anahtar-buraya
JWT_SECRET_KEY=jwt-gizli-anahtar-buraya
JWT_EXPIRES_SECONDS=86400
DATABASE_PATH=bitki_takip.db
PORT=5000
FLASK_DEBUG=True

# Frontend (frontend/.env)
VITE_API_URL=http://localhost:5000/api
```

## 📁 Proje Yapısı

```
bitki-takip-sistemi/
├── app/                    # Backend uygulaması
│   ├── __init__.py        # Flask app factory
│   ├── main.py            # Ana giriş noktası
│   ├── routes/            # API route'ları
│   │   ├── auth.py        # Kimlik doğrulama
│   │   ├── plants.py      # Bitki yönetimi
│   │   ├── sensors.py     # Sensör verileri
│   │   ├── calendar.py    # Takvim ve analitik
│   │   └── chatbot.py     # Chatbot
│   ├── repositories/      # Veritabanı erişim katmanı
│   │   ├── db.py          # DB bağlantı yönetimi
│   │   ├── user_repo.py   # Kullanıcı işlemleri
│   │   ├── plant_repo.py  # Bitki işlemleri
│   │   └── sensor_repo.py # Sensör işlemleri
│   └── utils/             # Yardımcı fonksiyonlar
│       ├── security.py    # JWT ve güvenlik
│       ├── decorators.py  # Route decorator'ları
│       └── validators.py  # Input doğrulama
├── frontend/              # React frontend
│   ├── src/
│   │   ├── bilesenler/    # React component'leri
│   │   ├── sayfalar/      # Sayfa component'leri
│   │   └── servisler/     # API servisleri
├── migrations/             # Veritabanı şemaları
│   └── schema.sql         # Ana şema
├── seed/                  # Örnek veriler
│   └── sample_data.sql    # Seed data
├── knowledge/             # Chatbot bilgi tabanı
│   └── plant_knowledge.json
├── examples/              # Örnek kodlar
│   └── cursor_ornekleri.py
└── requirements.txt       # Python bağımlılıkları
```

## 📚 API Dokümantasyonu

### Kimlik Doğrulama

#### Kayıt
```http
POST /api/auth/kayit
Content-Type: application/json

{
  "kullanici_adi": "kullanici",
  "email": "kullanici@example.com",
  "sifre": "sifre123"
}
```

#### Giriş
```http
POST /api/auth/giris
Content-Type: application/json

{
  "kullanici_adi": "kullanici",
  "sifre": "sifre123"
}
```

### Bitki Yönetimi

#### Bitkileri Listele
```http
GET /api/plants?sayfa=1&sayfa_boyutu=20
Authorization: Bearer <token>
```

#### Bitki Ekle
```http
POST /api/plants
Authorization: Bearer <token>
Content-Type: application/json

{
  "isim": "Domates Fidesi",
  "tur": "Domates",
  "bilimsel_isim": "Solanum lycopersicum",
  "ekim_tarihi": "2024-01-15",
  "notlar": "Balkonda yetiştiriliyor"
}
```

### Sensör Verileri

#### Sensör Verisi Ekle
```http
POST /api/sensors
Authorization: Bearer <token>
Content-Type: application/json

{
  "bitki_id": 1,
  "nem": 65.5,
  "toprak_nemi": 72.3,
  "sicaklik": 24.8,
  "isik": 850,
  "toprak_ph": 6.5,
  "notlar": "Sabah ölçümü"
}
```

### Takvim ve Analitik

#### Günlük Özet
```http
GET /api/calendar/gunluk/1?tarih=2024-01-15
Authorization: Bearer <token>
```

#### Haftalık Özet
```http
GET /api/calendar/haftalik/1?baslangic_tarihi=2024-01-15
Authorization: Bearer <token>
```

### Chatbot

#### Bitki Bilgisi
```http
GET /api/chatbot/bilgi?tur=domates
```

## 🧪 Test

Test dosyaları `tests/` dizininde bulunmaktadır. Testleri çalıştırmak için:

```bash
python -m pytest tests/
```

## 📝 Notlar

- Tüm SQL sorguları parametreli kullanılmıştır (SQL injection önleme)
- Şifreler bcrypt ile hash'lenir
- JWT token'lar 24 saat geçerlidir
- Veritabanı SQLite kullanır (tek dosya)
- CORS yapılandırması React frontend için ayarlanmıştır

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje eğitim amaçlıdır.

## 👨‍💻 Geliştirici

Bitki Takip Sistemi - Full Stack Python/React Uygulaması

