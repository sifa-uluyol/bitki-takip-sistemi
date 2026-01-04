"""
Takvim ve Analitik Route'ları
Bitki performans metrikleri ve özet istatistikler
"""

from flask import Blueprint, request, jsonify
from app.repositories import bitki_repo, sensor_repo
from app.repositories.veritabani import veritabani_cursor
from app.utils.dekoratorler import jwt_gerekli
from datetime import datetime, timedelta

bp = Blueprint('calendar', __name__)


def verimlilik_puani_hesapla(ortalama_nem: float, ortalama_toprak_nemi: float,
                              ortalama_sicaklik: float, ortalama_isik: float) -> float:
    """
    Bitki verimlilik puanını hesaplar (0-100 arası)
    
    Args:
        ortalama_nem: Ortalama nem (%)
        ortalama_toprak_nemi: Ortalama toprak nemi (%)
        ortalama_sicaklik: Ortalama sıcaklık (°C)
        ortalama_isik: Ortalama ışık (lux)
    
    Returns:
        Verimlilik puanı (0-100)
    """
    puan = 0.0
    
    # Nem puanı (ideal: 50-70%)
    if 50 <= ortalama_nem <= 70:
        puan += 25
    elif 40 <= ortalama_nem < 50 or 70 < ortalama_nem <= 80:
        puan += 15
    elif 30 <= ortalama_nem < 40 or 80 < ortalama_nem <= 90:
        puan += 5
    
    # Toprak nemi puanı (ideal: 60-80%)
    if 60 <= ortalama_toprak_nemi <= 80:
        puan += 25
    elif 50 <= ortalama_toprak_nemi < 60 or 80 < ortalama_toprak_nemi <= 85:
        puan += 15
    elif 40 <= ortalama_toprak_nemi < 50 or 85 < ortalama_toprak_nemi <= 90:
        puan += 5
    
    # Sıcaklık puanı (ideal: 20-25°C)
    if 20 <= ortalama_sicaklik <= 25:
        puan += 25
    elif 18 <= ortalama_sicaklik < 20 or 25 < ortalama_sicaklik <= 28:
        puan += 15
    elif 15 <= ortalama_sicaklik < 18 or 28 < ortalama_sicaklik <= 30:
        puan += 5
    
    # Işık puanı (ideal: 800-1200 lux)
    if 800 <= ortalama_isik <= 1200:
        puan += 25
    elif 600 <= ortalama_isik < 800 or 1200 < ortalama_isik <= 1500:
        puan += 15
    elif 400 <= ortalama_isik < 600 or 1500 < ortalama_isik <= 2000:
        puan += 5
    
    return round(puan, 2)


@bp.route('/gunluk/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def gunluk_ozet(bitki_id):
    """Bitkinin günlük özet istatistikleri"""
    # Bitkinin kullanıcıya ait olduğunu kontrol et
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    tarih = request.args.get('tarih')
    if not tarih:
        tarih = datetime.now().strftime('%Y-%m-%d')
    
    ozet = sensor_repo.gunluk_ortalama_bitki(bitki_id, tarih)
    
    if not ozet:
        return jsonify({
            'bitki_id': bitki_id,
            'tarih': tarih,
            'mesaj': 'Bu tarih için veri bulunamadı'
        }), 404
    
    # Verimlilik puanını hesapla
    verimlilik_puani = verimlilik_puani_hesapla(
        ozet['ortalama_nem'] or 0,
        ozet['ortalama_toprak_nemi'] or 0,
        ozet['ortalama_sicaklik'] or 0,
        ozet['ortalama_isik'] or 0
    )
    
    ozet['verimlilik_puani'] = verimlilik_puani
    
    return jsonify({
        'bitki_id': bitki_id,
        'tarih': tarih,
        'ozet': ozet
    }), 200


@bp.route('/haftalik/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def haftalik_ozet(bitki_id):
    """Bitkinin haftalık özet istatistikleri"""
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    baslangic_tarihi = request.args.get('baslangic_tarihi')
    if not baslangic_tarihi:
        # Bu haftanın başlangıcı
        bugun = datetime.now()
        baslangic_tarihi = (bugun - timedelta(days=bugun.weekday())).strftime('%Y-%m-%d')
    
    bitis_tarihi = request.args.get('bitis_tarihi')
    if not bitis_tarihi:
        bitis_tarihi = (datetime.strptime(baslangic_tarihi, '%Y-%m-%d') + timedelta(days=6)).strftime('%Y-%m-%d')
    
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
                   MIN(toprak_nemi) as min_toprak_nemi,
                   MAX(toprak_nemi) as max_toprak_nemi,
                   COUNT(*) as kayit_sayisi
               FROM sensor_verileri
               WHERE bitki_id = ? AND DATE(zaman_damgasi) BETWEEN ? AND ?""",
            (bitki_id, baslangic_tarihi, bitis_tarihi)
        )
        ozet = cursor.fetchone()
        
        if not ozet or ozet['kayit_sayisi'] == 0:
            return jsonify({
                'bitki_id': bitki_id,
                'baslangic_tarihi': baslangic_tarihi,
                'bitis_tarihi': bitis_tarihi,
                'mesaj': 'Bu tarih aralığı için veri bulunamadı'
            }), 404
        
        ozet_dict = dict(ozet)
        verimlilik_puani = verimlilik_puani_hesapla(
            ozet_dict['ortalama_nem'] or 0,
            ozet_dict['ortalama_toprak_nemi'] or 0,
            ozet_dict['ortalama_sicaklik'] or 0,
            ozet_dict['ortalama_isik'] or 0
        )
        ozet_dict['verimlilik_puani'] = verimlilik_puani
        
        return jsonify({
            'bitki_id': bitki_id,
            'baslangic_tarihi': baslangic_tarihi,
            'bitis_tarihi': bitis_tarihi,
            'ozet': ozet_dict
        }), 200


@bp.route('/aylik/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def aylik_ozet(bitki_id):
    """Bitkinin aylık özet istatistikleri"""
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    yil = request.args.get('yil', datetime.now().year)
    ay = request.args.get('ay', datetime.now().month)
    
    baslangic_tarihi = f"{yil}-{ay:02d}-01"
    # Ayın son gününü hesapla
    if ay == 12:
        bitis_tarihi = f"{yil}-12-31"
    else:
        son_gun = (datetime(int(yil), int(ay) + 1, 1) - timedelta(days=1)).day
        bitis_tarihi = f"{yil}-{ay:02d}-{son_gun:02d}"
    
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
               WHERE bitki_id = ? AND DATE(zaman_damgasi) BETWEEN ? AND ?""",
            (bitki_id, baslangic_tarihi, bitis_tarihi)
        )
        ozet = cursor.fetchone()
        
        if not ozet or ozet['kayit_sayisi'] == 0:
            return jsonify({
                'bitki_id': bitki_id,
                'yil': yil,
                'ay': ay,
                'mesaj': 'Bu ay için veri bulunamadı'
            }), 404
        
        ozet_dict = dict(ozet)
        verimlilik_puani = verimlilik_puani_hesapla(
            ozet_dict['ortalama_nem'] or 0,
            ozet_dict['ortalama_toprak_nemi'] or 0,
            ozet_dict['ortalama_sicaklik'] or 0,
            ozet_dict['ortalama_isik'] or 0
        )
        ozet_dict['verimlilik_puani'] = verimlilik_puani
        
        return jsonify({
            'bitki_id': bitki_id,
            'yil': yil,
            'ay': ay,
            'ozet': ozet_dict
        }), 200


@bp.route('/yillik/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def yillik_ozet(bitki_id):
    """Bitkinin yıllık özet istatistikleri"""
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    yil = request.args.get('yil', datetime.now().year)
    
    baslangic_tarihi = f"{yil}-01-01"
    bitis_tarihi = f"{yil}-12-31"
    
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
               WHERE bitki_id = ? AND DATE(zaman_damgasi) BETWEEN ? AND ?""",
            (bitki_id, baslangic_tarihi, bitis_tarihi)
        )
        ozet = cursor.fetchone()
        
        if not ozet or ozet['kayit_sayisi'] == 0:
            return jsonify({
                'bitki_id': bitki_id,
                'yil': yil,
                'mesaj': 'Bu yıl için veri bulunamadı'
            }), 404
        
        ozet_dict = dict(ozet)
        verimlilik_puani = verimlilik_puani_hesapla(
            ozet_dict['ortalama_nem'] or 0,
            ozet_dict['ortalama_toprak_nemi'] or 0,
            ozet_dict['ortalama_sicaklik'] or 0,
            ozet_dict['ortalama_isik'] or 0
        )
        ozet_dict['verimlilik_puani'] = verimlilik_puani
        
        return jsonify({
            'bitki_id': bitki_id,
            'yil': yil,
            'ozet': ozet_dict
        }), 200

