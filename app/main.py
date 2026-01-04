"""
Bitki Takip Sistemi - Ana Giriş Noktası
Uygulamayı çalıştırmak için bu dosyayı kullanın
"""

from app import uygulama_olustur
import os

if __name__ == '__main__':
    uygulama = uygulama_olustur()
    
    # Geliştirme ortamı için ayarlar
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    uygulama.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )


