"""
Input Validation Fonksiyonları
Form ve input doğrulama
"""

import re
from typing import Optional, Tuple


def email_dogrula(email: str) -> bool:
    """
    E-posta adresini doğrular
    
    Args:
        email: E-posta adresi
    
    Returns:
        Geçerli ise True
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def sifre_dogrula(sifre: str) -> Tuple[bool, Optional[str]]:
    """
    Şifre güvenlik kurallarını kontrol eder
    
    Args:
        sifre: Şifre
    
    Returns:
        (geçerli_mi, hata_mesajı)
    """
    if len(sifre) < 6:
        return False, 'Şifre en az 6 karakter olmalıdır'
    
    if len(sifre) > 100:
        return False, 'Şifre çok uzun (maksimum 100 karakter)'
    
    return True, None


def tarih_dogrula(tarih: str) -> bool:
    """
    Tarih formatını doğrular (YYYY-MM-DD)
    
    Args:
        tarih: Tarih string'i
    
    Returns:
        Geçerli ise True
    """
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, tarih):
        return False
    
    try:
        from datetime import datetime
        datetime.strptime(tarih, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def sayi_araligi_dogrula(deger: float, min_deger: Optional[float] = None,
                         max_deger: Optional[float] = None) -> bool:
    """
    Sayısal değerin belirli bir aralıkta olup olmadığını kontrol eder
    
    Args:
        deger: Kontrol edilecek değer
        min_deger: Minimum değer (opsiyonel)
        max_deger: Maksimum değer (opsiyonel)
    
    Returns:
        Aralıkta ise True
    """
    if min_deger is not None and deger < min_deger:
        return False
    
    if max_deger is not None and deger > max_deger:
        return False
    
    return True


