"""
Sensör Verileri Repository
Sensör verileri veritabanı işlemleri
"""

from typing import Optional, Dict, Any, List
from app.repositories.veritabani import veritabani_cursor
from datetime import datetime


def sensor_verisi_ekle(bitki_id: int, nem: Optional[float] = None,
                       toprak_nemi: Optional[float] = None,
                       sicaklik: Optional[float] = None,
                       isik: Optional[float] = None,
                       toprak_ph: Optional[float] = None,
                       notlar: Optional[str] = None,
                       zaman_damgasi: Optional[str] = None) -> Optional[int]:
    """
    Yeni sensör verisi ekler
    
    Args:
        bitki_id: Bitki ID'si
        nem: Nem değeri (%)
        toprak_nemi: Toprak nemi değeri (%)
        sicaklik: Sıcaklık değeri (°C)
        isik: Işık değeri (lux)
        toprak_ph: Toprak pH değeri
        notlar: Notlar (opsiyonel)
        zaman_damgasi: Zaman damgası (YYYY-MM-DD HH:MM:SS, opsiyonel)
    
    Returns:
        Oluşturulan kaydın ID'si veya None
    """
    try:
        if zaman_damgasi is None:
            zaman_damgasi = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        with veritabani_cursor() as cursor:
            cursor.execute(
                """INSERT INTO sensor_verileri 
                   (bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar)
            )
            return cursor.lastrowid
    except Exception:
        return None


def sensor_verileri_toplu_ekle(veriler: List[Dict[str, Any]]) -> int:
    """
    Toplu sensör verisi ekler (dataset import için)
    
    Args:
        veriler: Sensör verileri listesi, her dict şu alanları içermeli:
                 bitki_id, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar, zaman_damgasi
    
    Returns:
        Eklenen kayıt sayısı
    """
    eklenen = 0
    try:
        with veritabani_cursor() as cursor:
            for veri in veriler:
                try:
                    zaman_damgasi = veri.get('zaman_damgasi')
                    if zaman_damgasi is None:
                        zaman_damgasi = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    
                    cursor.execute(
                        """INSERT INTO sensor_verileri 
                           (bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (
                            veri.get('bitki_id'),
                            zaman_damgasi,
                            veri.get('nem'),
                            veri.get('toprak_nemi'),
                            veri.get('sicaklik'),
                            veri.get('isik'),
                            veri.get('toprak_ph'),
                            veri.get('notlar')
                        )
                    )
                    eklenen += 1
                except Exception:
                    continue
    except Exception:
        pass
    
    return eklenen


def bitki_son_sensor_verisi(bitki_id: int) -> Optional[Dict[str, Any]]:
    """
    Bitkinin en son sensör verisini getirir
    
    Args:
        bitki_id: Bitki ID'si
    
    Returns:
        Son sensör verisi dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            """SELECT id, bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar
               FROM sensor_verileri WHERE bitki_id = ?
               ORDER BY zaman_damgasi DESC LIMIT 1""",
            (bitki_id,)
        )
        satir = cursor.fetchone()
        if satir:
            return dict(satir)
        return None


def bitki_sensor_verileri(bitki_id: int, baslangic_tarihi: Optional[str] = None,
                          bitis_tarihi: Optional[str] = None,
                          limit: Optional[int] = None) -> List[Dict[str, Any]]:
    """
    Bitkinin sensör verilerini getirir
    
    Args:
        bitki_id: Bitki ID'si
        baslangic_tarihi: Başlangıç tarihi (YYYY-MM-DD, opsiyonel)
        bitis_tarihi: Bitiş tarihi (YYYY-MM-DD, opsiyonel)
        limit: Maksimum kayıt sayısı (opsiyonel)
    
    Returns:
        Sensör verileri listesi
    """
    sorgu = """SELECT id, bitki_id, zaman_damgasi, nem, toprak_nemi, sicaklik, isik, toprak_ph, notlar
               FROM sensor_verileri WHERE bitki_id = ?"""
    parametreler = [bitki_id]
    
    if baslangic_tarihi:
        sorgu += " AND DATE(zaman_damgasi) >= ?"
        parametreler.append(baslangic_tarihi)
    
    if bitis_tarihi:
        sorgu += " AND DATE(zaman_damgasi) <= ?"
        parametreler.append(bitis_tarihi)
    
    sorgu += " ORDER BY zaman_damgasi DESC"
    
    if limit:
        sorgu += " LIMIT ?"
        parametreler.append(limit)
    
    with veritabani_cursor() as cursor:
        cursor.execute(sorgu, tuple(parametreler))
        return [dict(satir) for satir in cursor.fetchall()]


def gunluk_ortalama_bitki(bitki_id: int, tarih: str) -> Optional[Dict[str, Any]]:
    """
    Bitkinin belirli bir gün için ortalama sensör değerlerini hesaplar
    
    Args:
        bitki_id: Bitki ID'si
        tarih: Tarih (YYYY-MM-DD)
    
    Returns:
        Ortalama değerler dict veya None
    """
    with veritabani_cursor() as cursor:
        cursor.execute(
            """SELECT 
                   AVG(nem) as ortalama_nem,
                   AVG(toprak_nemi) as ortalama_toprak_nemi,
                   AVG(sicaklik) as ortalama_sicaklik,
                   AVG(isik) as ortalama_isik,
                   AVG(toprak_ph) as ortalama_toprak_ph,
                   MIN(nem) as min_nem,
                   MAX(nem) as max_nem,
                   MIN(sicaklik) as min_sicaklik,
                   MAX(sicaklik) as max_sicaklik,
                   COUNT(*) as kayit_sayisi
               FROM sensor_verileri
               WHERE bitki_id = ? AND DATE(zaman_damgasi) = ?""",
            (bitki_id, tarih)
        )
        satir = cursor.fetchone()
        if satir and satir['kayit_sayisi'] > 0:
            return dict(satir)
        return None

