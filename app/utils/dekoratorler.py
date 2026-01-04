"""
Decorator Fonksiyonları
Route decorator'ları (JWT doğrulama vb.)
"""

from functools import wraps
from flask import request, jsonify
from app.utils.guvenlik import jwt_token_dogrula


def jwt_gerekli(f):
    """
    JWT token doğrulaması gerektiren decorator
    Mock token desteği ile (geliştirme için)
    
    Kullanım:
        @bp.route('/protected')
        @jwt_gerekli
        def protected_route():
            kullanici_id = request.kullanici_id
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = None
        
        # Token'ı header'dan al
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(' ')[1]  # "Bearer <token>" formatı
            except IndexError:
                token = None
        
        # Mock token desteği (geliştirme için - kayıt olmadan çalışma)
        if token == 'mock_token_demo_kullanici':
            request.kullanici_id = 1
            request.kullanici_adi = 'Demo Kullanıcı'
            return f(*args, **kwargs)
        
        if not token:
            return jsonify({'hata': 'Token bulunamadı'}), 401
        
        # Token'ı doğrula
        payload = jwt_token_dogrula(token)
        if not payload:
            return jsonify({'hata': 'Geçersiz veya süresi dolmuş token'}), 401
        
        # Kullanıcı bilgilerini request'e ekle
        request.kullanici_id = payload['kullanici_id']
        request.kullanici_adi = payload['kullanici_adi']
        
        return f(*args, **kwargs)
    
    return decorated_function

