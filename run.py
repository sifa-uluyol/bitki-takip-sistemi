"""
Bitki Takip Sistemi - Çalıştırma Scripti
"""

from app import uygulama_olustur
import os

if __name__ == '__main__':
    uygulama = uygulama_olustur()
    
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"🌱 Bitki Takip Sistemi başlatılıyor...")
    print(f"📍 Port: {port}")
    print(f"🔧 Debug: {debug}")
    print(f"🌐 API: http://localhost:{port}/api")
    
    uygulama.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )


