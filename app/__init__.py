"""
Bitki Takip Sistemi - Flask Uygulaması
Ana uygulama başlatma modülü
"""

from flask import Flask
from flask_cors import CORS
import os
from app.repositories.veritabani import veritabani_baglantisi_kur, veritabani_kapat


def uygulama_olustur():
    """Flask uygulamasını oluşturur ve yapılandırır"""
    uygulama = Flask(__name__)
    
    # CORS ayarları (React frontend için)
    CORS(uygulama, resources={
        r"/api/*": {
            "origins": os.getenv("CORS_ORIGINS", "http://localhost:5173"),
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Yapılandırma
    uygulama.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'gizli-anahtar-geliştirme-ortamı-için')
    uygulama.config['DATABASE'] = os.getenv('DATABASE_PATH', 'bitki_takip.db')
    uygulama.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-gizli-anahtar')
    uygulama.config['JWT_ACCESS_TOKEN_EXPIRES'] = int(os.getenv('JWT_EXPIRES_SECONDS', '86400'))  # 24 saat
    
    # Veritabanı başlatma
    veritabani_baglantisi_kur(uygulama.config['DATABASE'])
    
    # Route'ları kaydet
    from app.routes import kimlik_dogrulama, bitkiler, sensorler, takvim, sohbet_botu
    uygulama.register_blueprint(kimlik_dogrulama.bp, url_prefix='/api/auth')
    uygulama.register_blueprint(bitkiler.bp, url_prefix='/api/plants')
    uygulama.register_blueprint(sensorler.bp, url_prefix='/api/sensors')
    uygulama.register_blueprint(takvim.bp, url_prefix='/api/calendar')
    uygulama.register_blueprint(sohbet_botu.bp, url_prefix='/api/chatbot')
    
    # Sağlık kontrolü endpoint'i
    @uygulama.route('/api/health')
    def saglik_kontrolu():
        return {'durum': 'çalışıyor', 'mesaj': 'API aktif'}, 200
    
    return uygulama


def uygulama_kapat(uygulama):
    """Uygulama kapatılırken veritabanı bağlantısını kapatır"""
    veritabani_kapat()

