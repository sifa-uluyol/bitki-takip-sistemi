"""
Veritabanı Bağlantı Yönetimi
SQLite veritabanı bağlantısı ve cursor yönetimi
"""

import sqlite3
from contextlib import contextmanager
from typing import Optional
import threading

# Thread-local storage için
_thread_local = threading.local()


def veritabani_baglantisi_kur(veritabani_yolu: str):
    """Veritabanı bağlantısını başlatır"""
    _thread_local.veritabani_yolu = veritabani_yolu


def veritabani_kapat():
    """Veritabanı bağlantısını kapatır"""
    if hasattr(_thread_local, 'baglanti'):
        baglanti = _thread_local.baglanti
        if baglanti:
            baglanti.close()
        delattr(_thread_local, 'baglanti')


def _baglanti_al() -> sqlite3.Connection:
    """Thread-safe veritabanı bağlantısı alır"""
    if not hasattr(_thread_local, 'baglanti') or _thread_local.baglanti is None:
        veritabani_yolu = getattr(_thread_local, 'veritabani_yolu', 'bitki_takip.db')
        _thread_local.baglanti = sqlite3.connect(
            veritabani_yolu,
            check_same_thread=False
        )
        _thread_local.baglanti.row_factory = sqlite3.Row  # Dict-like erişim için
    return _thread_local.baglanti


@contextmanager
def veritabani_cursor():
    """
    Veritabanı cursor'ı için context manager
    Otomatik commit ve rollback yönetimi
    
    Kullanım:
        with veritabani_cursor() as cursor:
            cursor.execute("SELECT * FROM bitkiler WHERE id = ?", (bitki_id,))
            sonuc = cursor.fetchone()
    """
    baglanti = _baglanti_al()
    cursor = baglanti.cursor()
    try:
        yield cursor
        baglanti.commit()
    except Exception as e:
        baglanti.rollback()
        raise e
    finally:
        cursor.close()


def veritabani_olustur(veritabani_yolu: str, schema_dosyasi: str = 'migrations/schema.sql'):
    """
    Veritabanını oluşturur ve şemayı uygular
    
    Args:
        veritabani_yolu: Veritabanı dosya yolu
        schema_dosyasi: SQL şema dosyası yolu
    """
    import os
    if os.path.exists(schema_dosyasi):
        with open(schema_dosyasi, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
        
        baglanti = sqlite3.connect(veritabani_yolu)
        try:
            baglanti.executescript(schema_sql)
            baglanti.commit()
        finally:
            baglanti.close()
    else:
        raise FileNotFoundError(f"Şema dosyası bulunamadı: {schema_dosyasi}")


