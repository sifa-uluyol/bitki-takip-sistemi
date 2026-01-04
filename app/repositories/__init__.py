"""
Repository modülleri
Veritabanı erişim katmanı
"""

# Repository modüllerini import et
from app.repositories import kullanici_repo
from app.repositories import bitki_repo
from app.repositories import sensor_repo

# Backward compatibility için alias'lar
user_repo = kullanici_repo
plant_repo = bitki_repo

__all__ = ['kullanici_repo', 'bitki_repo', 'sensor_repo', 'user_repo', 'plant_repo']
