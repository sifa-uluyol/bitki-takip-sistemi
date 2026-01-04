"""
Chatbot Route'ları
Bitki bilgisi ve yetiştirme ipuçları
"""

from flask import Blueprint, request, jsonify
import json
import os

bp = Blueprint('chatbot', __name__)

# Bitki bilgisi JSON dosyasını yükle
BILGI_DOSYASI = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                              'knowledge', 'plant_knowledge.json')

_bilgi_veritabani = None


def _bilgi_veritabanini_yukle():
    """Bitki bilgisi veritabanını yükler"""
    global _bilgi_veritabani
    if _bilgi_veritabani is None:
        try:
            with open(BILGI_DOSYASI, 'r', encoding='utf-8') as f:
                _bilgi_veritabani = json.load(f)
        except FileNotFoundError:
            _bilgi_veritabani = {}
        except json.JSONDecodeError:
            _bilgi_veritabani = {}
    return _bilgi_veritabani


@bp.route('/bilgi', methods=['GET'])
def bitki_bilgisi():
    """
    Bitki türüne göre bilimsel bilgi ve yetiştirme ipuçları döner
    
    Query parametreleri:
        tur: Bitki türü (örn: "domates", "biber", "fesleğen")
        bilimsel_isim: Bilimsel isim (opsiyonel, daha spesifik arama için)
    """
    tur = request.args.get('tur', '').strip().lower()
    bilimsel_isim = request.args.get('bilimsel_isim', '').strip().lower()
    
    if not tur and not bilimsel_isim:
        return jsonify({'hata': 'Bitki türü veya bilimsel isim gereklidir'}), 400
    
    bilgi_db = _bilgi_veritabanini_yukle()
    
    # Önce bilimsel isme göre ara
    if bilimsel_isim:
        for bitki in bilgi_db.get('bitkiler', []):
            if bitki.get('bilimsel_isim', '').lower() == bilimsel_isim:
                return jsonify({
                    'bulundu': True,
                    'bilgi': bitki
                }), 200
    
    # Tür adına göre ara
    if tur:
        for bitki in bilgi_db.get('bitkiler', []):
            bitki_tur = bitki.get('tur', '').lower()
            bitki_isimler = [isim.lower() for isim in bitki.get('isimler', [])]
            
            if tur in bitki_tur or tur in bitki_isimler:
                return jsonify({
                    'bulundu': True,
                    'bilgi': bitki
                }), 200
    
    # Bulunamadı
    return jsonify({
        'bulundu': False,
        'mesaj': 'Bu bitki türü için bilgi bulunamadı',
        'arama_kriterleri': {
            'tur': tur,
            'bilimsel_isim': bilimsel_isim
        }
    }), 404


@bp.route('/tum-bitkiler', methods=['GET'])
def tum_bitkiler():
    """Tüm kayıtlı bitki türlerini listeler"""
    bilgi_db = _bilgi_veritabanini_yukle()
    
    bitkiler = []
    for bitki in bilgi_db.get('bitkiler', []):
        bitkiler.append({
            'tur': bitki.get('tur'),
            'bilimsel_isim': bitki.get('bilimsel_isim'),
            'isimler': bitki.get('isimler', [])
        })
    
    return jsonify({
        'toplam': len(bitkiler),
        'bitkiler': bitkiler
    }), 200

