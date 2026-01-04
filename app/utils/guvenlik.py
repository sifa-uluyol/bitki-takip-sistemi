"""
Güvenlik Utility Fonksiyonları
JWT token oluşturma ve doğrulama
"""

import jwt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from flask import current_app


def jwt_token_olustur(kullanici_id: int, kullanici_adi: str) -> str:
    """
    JWT token oluşturur
    
    Args:
        kullanici_id: Kullanıcı ID'si
        kullanici_adi: Kullanıcı adı
    
    Returns:
        JWT token string
    """
    simdi = datetime.utcnow()
    expires_delta = timedelta(seconds=current_app.config['JWT_ACCESS_TOKEN_EXPIRES'])
    
    payload = {
        'kullanici_id': kullanici_id,
        'kullanici_adi': kullanici_adi,
        'iat': simdi,
        'exp': simdi + expires_delta
    }
    
    token = jwt.encode(
        payload,
        current_app.config['JWT_SECRET_KEY'],
        algorithm='HS256'
    )
    
    return token


def jwt_token_dogrula(token: str) -> Optional[Dict[str, Any]]:
    """
    JWT token'ı doğrular ve payload'ı döner
    
    Args:
        token: JWT token string
    
    Returns:
        Token payload dict veya None (geçersiz token)
    """
    try:
        payload = jwt.decode(
            token,
            current_app.config['JWT_SECRET_KEY'],
            algorithms=['HS256']
        )
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


