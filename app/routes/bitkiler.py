"""
Bitki Yönetimi Route'ları
Bitki CRUD işlemleri
"""

from flask import Blueprint, request, jsonify
from app.repositories import bitki_repo, sensor_repo
from app.utils.dekoratorler import jwt_gerekli
from app.utils.dogrulayicilar import tarih_dogrula

bp = Blueprint('plants', __name__)


@bp.route('', methods=['GET'])
@jwt_gerekli
def bitkileri_listele():
    """Kullanıcının bitkilerini listeler"""
    sayfa = int(request.args.get('sayfa', 1))
    sayfa_boyutu = int(request.args.get('sayfa_boyutu', 20))
    
    if sayfa < 1:
        sayfa = 1
    if sayfa_boyutu < 1 or sayfa_boyutu > 100:
        sayfa_boyutu = 20
    
    sonuc = bitki_repo.bitkileri_listele(request.kullanici_id, sayfa, sayfa_boyutu)
    
    # Her bitki için son sensör verisini ekle
    for bitki in sonuc['bitkiler']:
        son_sensor = sensor_repo.bitki_son_sensor_verisi(bitki['id'])
        bitki['son_sensor_verisi'] = son_sensor
    
    return jsonify(sonuc), 200


@bp.route('/<int:bitki_id>', methods=['GET'])
@jwt_gerekli
def bitki_detay(bitki_id):
    """Bitki detay bilgileri"""
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    # Son sensör verisini ekle
    son_sensor = sensor_repo.bitki_son_sensor_verisi(bitki_id)
    bitki['son_sensor_verisi'] = son_sensor
    
    return jsonify({'bitki': bitki}), 200


@bp.route('', methods=['POST'])
@jwt_gerekli
def bitki_ekle():
    """Yeni bitki ekler"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    isim = veri.get('isim', '').strip()
    tur = veri.get('tur', '').strip()
    
    if not isim:
        return jsonify({'hata': 'Bitki adı gereklidir'}), 400
    
    if not tur:
        return jsonify({'hata': 'Bitki türü gereklidir'}), 400
    
    ekim_tarihi = veri.get('ekim_tarihi')
    if ekim_tarihi and not tarih_dogrula(ekim_tarihi):
        return jsonify({'hata': 'Geçersiz tarih formatı (YYYY-MM-DD olmalı)'}), 400
    
    bitki_id = bitki_repo.bitki_ekle(
        kullanici_id=request.kullanici_id,
        isim=isim,
        tur=tur,
        bilimsel_isim=veri.get('bilimsel_isim'),
        ekim_tarihi=ekim_tarihi,
        notlar=veri.get('notlar')
    )
    
    if not bitki_id:
        return jsonify({'hata': 'Bitki eklenemedi'}), 500
    
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    
    return jsonify({
        'mesaj': 'Bitki başarıyla eklendi',
        'bitki': bitki
    }), 201


@bp.route('/<int:bitki_id>', methods=['PUT'])
@jwt_gerekli
def bitki_guncelle(bitki_id):
    """Bitki bilgilerini günceller"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    # Bitkinin kullanıcıya ait olduğunu kontrol et
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    ekim_tarihi = veri.get('ekim_tarihi')
    if ekim_tarihi and not tarih_dogrula(ekim_tarihi):
        return jsonify({'hata': 'Geçersiz tarih formatı (YYYY-MM-DD olmalı)'}), 400
    
    basarili = bitki_repo.bitki_guncelle(
        bitki_id=bitki_id,
        kullanici_id=request.kullanici_id,
        isim=veri.get('isim'),
        tur=veri.get('tur'),
        bilimsel_isim=veri.get('bilimsel_isim'),
        ekim_tarihi=ekim_tarihi,
        notlar=veri.get('notlar')
    )
    
    if not basarili:
        return jsonify({'hata': 'Bitki güncellenemedi'}), 500
    
    guncellenmis_bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    
    return jsonify({
        'mesaj': 'Bitki başarıyla güncellendi',
        'bitki': guncellenmis_bitki
    }), 200


@bp.route('/<int:bitki_id>', methods=['DELETE'])
@jwt_gerekli
def bitki_sil(bitki_id):
    """Bitkiyi siler"""
    # Bitkinin kullanıcıya ait olduğunu kontrol et
    bitki = bitki_repo.bitki_bul_id_ile(bitki_id, request.kullanici_id)
    if not bitki:
        return jsonify({'hata': 'Bitki bulunamadı'}), 404
    
    basarili = bitki_repo.bitki_sil(bitki_id, request.kullanici_id)
    
    if not basarili:
        return jsonify({'hata': 'Bitki silinemedi'}), 500
    
    return jsonify({'mesaj': 'Bitki başarıyla silindi'}), 200

