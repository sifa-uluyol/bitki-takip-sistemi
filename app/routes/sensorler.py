"""
Sensör Verileri Route'ları
Sensör verisi ekleme ve sorgulama
"""

from flask import Blueprint, request, jsonify
from app.repositories import sensor_repo, bitki_repo
from app.utils.dekoratorler import jwt_gerekli
from app.utils.dogrulayicilar import sayi_araligi_dogrula

bp = Blueprint('sensors', __name__)


@bp.route('', methods=['POST'])
@jwt_gerekli
def sensor_verisi_ekle():
    """Yeni sensör verisi ekler"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    bitki_id = veri.get('bitki_id')
    if not bitki_id:
        return jsonify({'hata': 'Bitki ID gereklidir'}), 400
    
    # Bitkinin kullanıcıya ait olduğunu kontrol et
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    # Değer validasyonları
    nem = veri.get('nem')
    if nem is not None and not sayi_araligi_dogrula(nem, 0, 100):
        return jsonify({'hata': 'Nem değeri 0-100 arasında olmalıdır'}), 400
    
    toprak_nemi = veri.get('toprak_nemi')
    if toprak_nemi is not None and not sayi_araligi_dogrula(toprak_nemi, 0, 100):
        return jsonify({'hata': 'Toprak nemi değeri 0-100 arasında olmalıdır'}), 400
    
    sicaklik = veri.get('sicaklik')
    if sicaklik is not None and not sayi_araligi_dogrula(sicaklik, -50, 60):
        return jsonify({'hata': 'Sıcaklık değeri -50 ile 60 arasında olmalıdır'}), 400
    
    isik = veri.get('isik')
    if isik is not None and not sayi_araligi_dogrula(isik, 0, 100000):
        return jsonify({'hata': 'Işık değeri 0-100000 arasında olmalıdır'}), 400
    
    toprak_ph = veri.get('toprak_ph')
    if toprak_ph is not None and not sayi_araligi_dogrula(toprak_ph, 0, 14):
        return jsonify({'hata': 'Toprak pH değeri 0-14 arasında olmalıdır'}), 400
    
    kayit_id = sensor_repo.sensor_verisi_ekle(
        bitki_id=bitki_id,
        nem=nem,
        toprak_nemi=toprak_nemi,
        sicaklik=sicaklik,
        isik=isik,
        toprak_ph=toprak_ph,
        notlar=veri.get('notlar'),
        zaman_damgasi=veri.get('zaman_damgasi')
    )
    
    if not kayit_id:
        return jsonify({'hata': 'Sensör verisi eklenemedi'}), 500
    
    return jsonify({
        'mesaj': 'Sensör verisi başarıyla eklendi',
        'kayit_id': kayit_id
    }), 201


@bp.route('/toplu', methods=['POST'])
@jwt_gerekli
def sensor_verileri_toplu_ekle():
    """Toplu sensör verisi ekler (dataset import için)"""
    veri = request.get_json()
    
    if not veri or 'veriler' not in veri:
        return jsonify({'hata': 'Geçersiz istek. "veriler" array\'i gereklidir'}), 400
    
    veriler = veri['veriler']
    if not isinstance(veriler, list):
        return jsonify({'hata': '"veriler" bir array olmalıdır'}), 400
    
    # Her bitkinin kullanıcıya ait olduğunu kontrol et
    bitki_idler = set()
    for veri_item in veriler:
        bitki_id = veri_item.get('bitki_id')
        if bitki_id:
            bitki_idler.add(bitki_id)
    
    for bitki_id in bitki_idler:
        bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
        if not bitki:
            return jsonify({'hata': f'Bitki bulunamadı (ID: {bitki_id})'}), 404
    
    eklenen = sensor_repo.sensor_verileri_toplu_ekle(veriler)
    
    return jsonify({
        'mesaj': f'{eklenen} adet sensör verisi eklendi',
        'eklenen_sayisi': eklenen
    }), 201


@bp.route('/bitki/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def bitki_sensor_verileri(bitki_id):
    """Bitkinin sensör verilerini getirir"""
    # Bitkinin kullanıcıya ait olduğunu kontrol et
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    baslangic_tarihi = request.args.get('baslangic_tarihi')
    bitis_tarihi = request.args.get('bitis_tarihi')
    limit = request.args.get('limit')
    limit = int(limit) if limit else None
    
    veriler = sensor_repo.bitki_sensor_verileri(
        bitki_id=bitki_id,
        baslangic_tarihi=baslangic_tarihi,
        bitis_tarihi=bitis_tarihi,
        limit=limit
    )
    
    return jsonify({
        'bitki_id': bitki_id,
        'veriler': veriler,
        'toplam': len(veriler)
    }), 200

