"""
Bitki Repository
Bitki veritabanı işlemleri
"""

from typing import Optional, Dict, Any, List
from app.repositories.veritabani import veritabani_cursor
from datetime import datetime


def bitki_ekle(kullanici_id: int, isim: str, tur: str, bilimsel_isim: Optional[str] = None,
                ekim_tarihi: str = None, notlar: Optional[str] = None) -> Optional[int]:
    """
    Yeni bitki ekler
    
    Args:
        kullanici_id: Kullanıcı ID'si
        isim: Bitki adı
        tur: Bitki türü
        bilimsel_isim: Bilimsel isim (opsiyonel)
        ekim_tarihi: Ekim tarihi (YYYY-MM-DD formatında)
        notlar: Notlar (opsiyonel)
    
    Returns:
        Oluşturulan bitkinin ID'si veya None
    """
    try:
        if ekim_tarihi is None:
            ekim_tarihi = datetime.now().strftime('%Y-%m-%d')
        
        with veritabani_cursor() as cursor:
            cursor.execute(
                """INSERT INTO bitkiler (kullanici_id, isim, tur, bilimsel_isim, ekim_tarihi, notlar)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (kullanici_id, isim, tur, bilimsel_isim, ekim_tarihi, notlar)
            )
            return cursor.lastrowid
    except Exception:
        return None


def bitki_guncelle(bitki_id: int, kullanici_id: int, isim: Optional[str] = None,
                   tur: Optional[str] = None, bilimsel_isim: Optional[str] = None,
                   ekim_tarihi: Optional[str] = None, notlar: Optional[str] = None) -> bool:
    """
    Bitki bilgilerini günceller
    
    Args:
        bitki_id: Bitki ID'si
        kullanici_id: Kullanıcı ID'si (yetki kontrolü için)
        isim: Yeni isim (opsiyonel)
        tur: Yeni tür (opsiyonel)
        bilimsel_isim: Yeni bilimsel isim (opsiyonel)
        ekim_tarihi: Yeni ekim tarihi (opsiyonel)
        notlar: Yeni notlar (opsiyonel)
    
    Returns:
        Başarılı ise True
    """
    try:
        # Güncellenecek alanları belirle
        guncellemeler = []
        degerler = []
        
        if isim is not None:
            guncellemeler.append("isim = ?")
            degerler.append(isim)
        if tur is not None:
            guncellemeler.append("tur = ?")
            degerler.append(tur)
        if bilimsel_isim is not None:
            guncellemeler.append("bilimsel_isim = ?")
            degerler.append(bilimsel_isim)
        if ekim_tarihi is not None:
            guncellemeler.append("ekim_tarihi = ?")
            degerler.append(ekim_tarihi)
        if notlar is not None:
            guncellemeler.append("notlar = ?")
            degerler.append(notlar)
        
        if not guncellemeler:
            return False
        
        degerler.extend([bitki_id, kullanici_id])
        
        with veritabani_cursor() as cursor:
            cursor.execute(
                f"UPDATE bitkiler SET {', '.join(guncellemeler)} WHERE id = ? AND kullanici_id = ?",
                degerler
            )
            return cursor.rowcount > 0
    except Exception:
        return False


def bitki_sil(bitki_id: int, kullanici_id: int) -> bool:
    """
    Bitkiyi siler
    
    Args:
        bitki_id: Bitki ID'si
        kullanici_id: Kullanıcı ID'si (yetki kontrolü için)
    
    Returns:
        Başarılı ise True
    """
    try:
        with veritabani_cursor() as cursor:
            cursor.execute(
                "DELETE FROM bitkiler WHERE id = ? AND kullanici_id = ?",
                (bitki_id, kullanici_id)
            )
            return cursor.rowcount > 0
    except Exception:
        return False


def bitki_bul_id_ile(bitki_id: int, kullanici_id: int) -> Optional[Dict[str, Any]]:
    """
    ID ile bitki bulur
    
    Args:
        bitki_id: Bitki ID'si
        kullanici_id: Kullanıcı ID'si (yetki kontrolü için)
    
    Returns:
        Bitki bilgileri dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            """SELECT id, kullanici_id, isim, tur, bilimsel_isim, ekim_tarihi, notlar,
                      olusturulma_tarihi, guncelleme_tarihi
               FROM bitkiler WHERE id = ? AND kullanici_id = ?""",
            (bitki_id, kullanici_id)
        )
        satir = cursor.fetchone()
        if satir:
            return dict(satir)
        return None


def bitkileri_listele(kullanici_id: int, sayfa: int = 1, sayfa_boyutu: int = 20) -> Dict[str, Any]:
    """
    Kullanıcının bitkilerini listeler (sayfalama ile)
    
    Args:
        kullanici_id: Kullanıcı ID'si
        sayfa: Sayfa numarası (1'den başlar)
        sayfa_boyutu: Sayfa başına kayıt sayısı
    
    Returns:
        {'bitkiler': [...], 'toplam': int, 'sayfa': int, 'sayfa_boyutu': int}
    """
    offset = (sayfa - 1) * sayfa_boyutu
    
    with veritabani_cursor() as cursor:
        # Toplam kayıt sayısı
        cursor.execute(
            "SELECT COUNT(*) as toplam FROM bitkiler WHERE kullanici_id = ?",
            (kullanici_id,)
        )
        toplam = cursor.fetchone()['toplam']
        
        # Bitkileri getir
        cursor.execute(
            """SELECT id, kullanici_id, isim, tur, bilimsel_isim, ekim_tarihi, notlar,
                      olusturulma_tarihi, guncelleme_tarihi
               FROM bitkiler WHERE kullanici_id = ?
               ORDER BY olusturulma_tarihi DESC
               LIMIT ? OFFSET ?""",
            (kullanici_id, sayfa_boyutu, offset)
        )
        bitkiler = [dict(satir) for satir in cursor.fetchall()]
        
        return {
            'bitkiler': bitkiler,
            'toplam': toplam,
            'sayfa': sayfa,
            'sayfa_boyutu': sayfa_boyutu
        }


