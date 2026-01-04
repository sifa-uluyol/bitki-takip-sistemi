"""
Kullanıcı Repository
Kullanıcı veritabanı işlemleri
"""

from typing import Optional, Dict, Any
from app.repositories.veritabani import veritabani_cursor
import bcrypt
import sqlite3


def kullanici_ekle(kullanici_adi: str, email: str, sifre: str) -> Optional[int]:
    """
    Yeni kullanıcı ekler
    
    Args:
        kullanici_adi: Kullanıcı adı
        email: E-posta adresi
        sifre: Düz metin şifre (hash'lenecek)
    
    Returns:
        Oluşturulan kullanıcının ID'si veya None (hata durumunda)
    """
    try:
        # Şifreyi hash'le
        sifre_hash = bcrypt.hashpw(sifre.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        with veritabani_cursor() as cursor:
            cursor.execute(
                """INSERT INTO kullanicilar (kullanici_adi, email, sifre_hash)
                   VALUES (?, ?, ?)""",
                (kullanici_adi, email, sifre_hash)
            )
            return cursor.lastrowid
    except sqlite3.IntegrityError:
        # Unique constraint hatası (kullanıcı adı veya email zaten var)
        return None
    except Exception:
        return None


def kullanici_bul_kullanici_adi_ile(kullanici_adi: str) -> Optional[Dict[str, Any]]:
    """
    Kullanıcı adı ile kullanıcı bulur
    
    Args:
        kullanici_adi: Kullanıcı adı
    
    Returns:
        Kullanıcı bilgileri dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            "SELECT id, kullanici_adi, email, sifre_hash FROM kullanicilar WHERE kullanici_adi = ?",
            (kullanici_adi,)
        )
        satir = cursor.fetchone()
        if satir:
            return dict(satir)
        return None


def kullanici_bul_id_ile(kullanici_id: int) -> Optional[Dict[str, Any]]:
    """
    ID ile kullanıcı bulur
    
    Args:
        kullanici_id: Kullanıcı ID'si
    
    Returns:
        Kullanıcı bilgileri dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            "SELECT id, kullanici_adi, email FROM kullanicilar WHERE id = ?",
            (kullanici_id,)
        )
        satir = cursor.fetchone()
        if satir:
            return dict(satir)
        return None


def kullanici_bul_email_ile(email: str) -> Optional[Dict[str, Any]]:
    """
    E-posta ile kullanıcı bulur
    
    Args:
        email: E-posta adresi
    
    Returns:
        Kullanıcı bilgileri dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            "SELECT id, kullanici_adi, email, sifre_hash FROM kullanicilar WHERE email = ?",
            (email,)
        )
        satir = cursor.fetchone()
        if satir:
            return dict(satir)
        return None


def sifre_dogrula(kullanici: Dict[str, Any], sifre: str) -> bool:
    """
    Kullanıcı şifresini doğrular
    
    Args:
        kullanici: Kullanıcı dict (sifre_hash içermeli)
        sifre: Doğrulanacak düz metin şifre
    
    Returns:
        Şifre doğru ise True
    """
    sifre_hash = kullanici.get('sifre_hash', '')
    if not sifre_hash:
        return False
    
    try:
        return bcrypt.checkpw(sifre.encode('utf-8'), sifre_hash.encode('utf-8'))
    except Exception:
        return False


def sifre_guncelle(kullanici_id: int, yeni_sifre: str) -> bool:
    """
    Kullanıcı şifresini günceller
    
    Args:
        kullanici_id: Kullanıcı ID'si
        yeni_sifre: Yeni düz metin şifre
    
    Returns:
        Başarılı ise True
    """
    try:
        sifre_hash = bcrypt.hashpw(yeni_sifre.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        with veritabani_cursor() as cursor:
            cursor.execute(
                "UPDATE kullanicilar SET sifre_hash = ? WHERE id = ?",
                (sifre_hash, kullanici_id)
            )
            return cursor.rowcount > 0
    except Exception:
        return False


