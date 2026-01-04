"""
Kimlik Doğrulama Route'ları
Kullanıcı kayıt, giriş, şifre değiştirme
"""

from flask import Blueprint, request, jsonify
from app.repositories import kullanici_repo
from app.utils.guvenlik import jwt_token_olustur
from app.utils.dogrulayicilar import email_dogrula, sifre_dogrula
from app.utils.dekoratorler import jwt_gerekli

bp = Blueprint('auth', __name__)


@bp.route('/kayit', methods=['POST'])
def kayit():
    """Yeni kullanıcı kaydı"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    kullanici_adi = veri.get('kullanici_adi', '').strip()
    email = veri.get('email', '').strip()
    sifre = veri.get('sifre', '')
    
    # Validasyon
    if not kullanici_adi:
        return jsonify({'hata': 'Kullanıcı adı gereklidir'}), 400
    
    if not email:
        return jsonify({'hata': 'E-posta gereklidir'}), 400
    
    if not email_dogrula(email):
        return jsonify({'hata': 'Geçersiz e-posta formatı'}), 400
    
    if not sifre:
        return jsonify({'hata': 'Şifre gereklidir'}), 400
    
    gecerli, hata_mesaji = sifre_dogrula(sifre)
    if not gecerli:
        return jsonify({'hata': hata_mesaji}), 400
    
    # Kullanıcı adı veya email zaten var mı kontrol et
    if kullanici_repo.kullanici_bul_kullanici_adi_ile(kullanici_adi):
        return jsonify({'hata': 'Bu kullanıcı adı zaten kullanılıyor'}), 409
    
    if kullanici_repo.kullanici_bul_email_ile(email):
        return jsonify({'hata': 'Bu e-posta adresi zaten kayıtlı'}), 409
    
    # Kullanıcıyı ekle
    kullanici_id = kullanici_repo.kullanici_ekle(kullanici_adi, email, sifre)
    
    if not kullanici_id:
        return jsonify({'hata': 'Kayıt işlemi başarısız'}), 500
    
    # Token oluştur
    token = jwt_token_olustur(kullanici_id, kullanici_adi)
    
    return jsonify({
        'mesaj': 'Kayıt başarılı',
        'token': token,
        'kullanici': {
            'id': kullanici_id,
            'kullanici_adi': kullanici_adi,
            'email': email
        }
    }), 201


@bp.route('/giris', methods=['POST'])
def giris():
    """Kullanıcı girişi"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    kullanici_adi = veri.get('kullanici_adi', '').strip()
    sifre = veri.get('sifre', '')
    
    if not kullanici_adi or not sifre:
        return jsonify({'hata': 'Kullanıcı adı ve şifre gereklidir'}), 400
    
    # Kullanıcıyı bul
    kullanici = kullanici_repo.kullanici_bul_kullanici_adi_ile(kullanici_adi)
    
    if not kullanici:
        return jsonify({'hata': 'Kullanıcı adı veya şifre hatalı'}), 401
    
    # Şifreyi doğrula
    if not kullanici_repo.sifre_dogrula(kullanici, sifre):
        return jsonify({'hata': 'Kullanıcı adı veya şifre hatalı'}), 401
    
    # Token oluştur
    token = jwt_token_olustur(kullanici['id'], kullanici['kullanici_adi'])
    
    return jsonify({
        'mesaj': 'Giriş başarılı',
        'token': token,
        'kullanici': {
            'id': kullanici['id'],
            'kullanici_adi': kullanici['kullanici_adi'],
            'email': kullanici['email']
        }
    }), 200


@bp.route('/sifre-degistir', methods=['POST'])
@jwt_gerekli
def sifre_degistir():
    """Şifre değiştirme"""
    veri = request.get_json()
    
    if not veri:
        return jsonify({'hata': 'Geçersiz istek'}), 400
    
    eski_sifre = veri.get('eski_sifre', '')
    yeni_sifre = veri.get('yeni_sifre', '')
    
    if not eski_sifre or not yeni_sifre:
        return jsonify({'hata': 'Eski ve yeni şifre gereklidir'}), 400
    
    gecerli, hata_mesaji = sifre_dogrula(yeni_sifre)
    if not gecerli:
        return jsonify({'hata': hata_mesaji}), 400
    
    # Kullanıcıyı bul ve eski şifreyi doğrula
    kullanici = kullanici_repo.kullanici_bul_id_ile(request.kullanici_id)
    if not kullanici:
        return jsonify({'hata': 'Kullanıcı bulunamadı'}), 404
    
    # Eski şifreyi doğrula (şifre hash'i için tam kullanıcı bilgisi gerekli)
    tam_kullanici = kullanici_repo.kullanici_bul_kullanici_adi_ile(kullanici['kullanici_adi'])
    if not kullanici_repo.sifre_dogrula(tam_kullanici, eski_sifre):
        return jsonify({'hata': 'Eski şifre hatalı'}), 401
    
    # Şifreyi güncelle
    if kullanici_repo.sifre_guncelle(request.kullanici_id, yeni_sifre):
        return jsonify({'mesaj': 'Şifre başarıyla güncellendi'}), 200
    else:
        return jsonify({'hata': 'Şifre güncellenemedi'}), 500


@bp.route('/profil', methods=['GET'])
@jwt_gerekli
def profil():
    """Kullanıcı profil bilgileri"""
    kullanici = kullanici_repo.kullanici_bul_id_ile(request.kullanici_id)
    
    if not kullanici:
        return jsonify({'hata': 'Kullanıcı bulunamadı'}), 404
    
    return jsonify({
        'kullanici': {
            'id': kullanici['id'],
            'kullanici_adi': kullanici['kullanici_adi'],
            'email': kullanici['email']
        }
    }), 200
