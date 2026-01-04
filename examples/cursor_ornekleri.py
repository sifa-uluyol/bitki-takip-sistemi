"""
SQLite Cursor Kullanım Örnekleri
Veritabanı işlemleri için örnek kodlar
"""

from app.repositories.veritabani import veritabani_baglantisi_kur, veritabani_cursor
import sqlite3


def ornek_1_basit_sorgu():
    """Basit SELECT sorgusu örneği"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    with veritabani_cursor() as cursor:
        cursor.execute("SELECT * FROM bitkiler LIMIT 5")
        bitkiler = cursor.fetchall()
        
        for bitki in bitkiler:
            print(f"ID: {bitki['id']}, İsim: {bitki['isim']}, Tür: {bitki['tur']}")


def ornek_2_parametreli_sorgu():
    """Parametreli sorgu örneği (SQL injection önleme)"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    kullanici_id = 1
    
    # DOĞRU: Parametreli sorgu
    with veritabani_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM bitkiler WHERE kullanici_id = ?",
            (kullanici_id,)
        )
        bitkiler = cursor.fetchall()
        print(f"Kullanıcı {kullanici_id} için {len(bitkiler)} bitki bulundu")
    
    # YANLIŞ: String interpolation (SQL injection riski!)
    # cursor.execute(f"SELECT * FROM bitkiler WHERE kullanici_id = {kullanici_id}")
    # BUNU ASLA YAPMAYIN!


def ornek_3_ekleme():
    """INSERT örneği"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    with veritabani_cursor() as cursor:
        cursor.execute(
            """INSERT INTO bitkiler (kullanici_id, isim, tur, ekim_tarihi)
               VALUES (?, ?, ?, ?)""",
            (1, 'Örnek Bitki', 'Domates', '2024-01-01')
        )
        yeni_id = cursor.lastrowid
        print(f"Yeni bitki eklendi, ID: {yeni_id}")


def ornek_4_guncelleme():
    """UPDATE örneği"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    bitki_id = 1
    yeni_isim = "Güncellenmiş İsim"
    
    with veritabani_cursor() as cursor:
        cursor.execute(
            "UPDATE bitkiler SET isim = ? WHERE id = ?",
            (yeni_isim, bitki_id)
        )
        if cursor.rowcount > 0:
            print(f"Bitki {bitki_id} güncellendi")
        else:
            print("Güncellenecek kayıt bulunamadı")


def ornek_5_silme():
    """DELETE örneği"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    bitki_id = 1
    
    with veritabani_cursor() as cursor:
        cursor.execute("DELETE FROM bitkiler WHERE id = ?", (bitki_id,))
        if cursor.rowcount > 0:
            print(f"Bitki {bitki_id} silindi")
        else:
            print("Silinecek kayıt bulunamadı")


def ornek_6_son_sensor_verisi():
    """Her bitki için son sensör verisini getirme"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    with veritabani_cursor() as cursor:
        # Her bitki için en son sensör verisini al
        cursor.execute("""
            SELECT b.id, b.isim, 
                   sv.zaman_damgasi, sv.sicaklik, sv.toprak_nemi, sv.nem
            FROM bitkiler b
            LEFT JOIN (
                SELECT bitki_id, zaman_damgasi, sicaklik, toprak_nemi, nem,
                       ROW_NUMBER() OVER (PARTITION BY bitki_id ORDER BY zaman_damgasi DESC) as rn
                FROM sensor_verileri
            ) sv ON b.id = sv.bitki_id AND sv.rn = 1
            ORDER BY b.id
        """)
        
        sonuclar = cursor.fetchall()
        for satir in sonuclar:
            print(f"Bitki: {satir['isim']}")
            if satir['zaman_damgasi']:
                print(f"  Son ölçüm: {satir['zaman_damgasi']}")
                print(f"  Sıcaklık: {satir['sicaklik']}°C")
                print(f"  Toprak Nemi: {satir['toprak_nemi']}%")
            else:
                print("  Henüz sensör verisi yok")


def ornek_7_gunluk_ortalama():
    """Günlük ortalama değerleri hesaplama"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    bitki_id = 1
    tarih = '2024-01-15'
    
    with veritabani_cursor() as cursor:
        cursor.execute("""
            SELECT 
                AVG(nem) as ortalama_nem,
                AVG(toprak_nemi) as ortalama_toprak_nemi,
                AVG(sicaklik) as ortalama_sicaklik,
                AVG(isik) as ortalama_isik,
                MIN(sicaklik) as min_sicaklik,
                MAX(sicaklik) as max_sicaklik,
                COUNT(*) as kayit_sayisi
            FROM sensor_verileri
            WHERE bitki_id = ? AND DATE(zaman_damgasi) = ?
        """, (bitki_id, tarih))
        
        sonuc = cursor.fetchone()
        if sonuc and sonuc['kayit_sayisi'] > 0:
            print(f"Tarih: {tarih}")
            print(f"Kayıt Sayısı: {sonuc['kayit_sayisi']}")
            print(f"Ortalama Sıcaklık: {sonuc['ortalama_sicaklik']:.2f}°C")
            print(f"Min Sıcaklık: {sonuc['min_sicaklik']:.2f}°C")
            print(f"Max Sıcaklık: {sonuc['max_sicaklik']:.2f}°C")
            print(f"Ortalama Nem: {sonuc['ortalama_nem']:.2f}%")
        else:
            print(f"{tarih} için veri bulunamadı")


def ornek_8_eksik_veri_araliklari():
    """Eksik veri aralıklarını tespit etme"""
    veritabani_baglantisi_kur('bitki_takip.db')
    
    bitki_id = 1
    beklenen_aralik_saat = 2  # 2 saatte bir ölçüm bekleniyor
    
    with veritabani_cursor() as cursor:
        cursor.execute("""
            SELECT 
                zaman_damgasi,
                LAG(zaman_damgasi) OVER (ORDER BY zaman_damgasi) as onceki_zaman
            FROM sensor_verileri
            WHERE bitki_id = ?
            ORDER BY zaman_damgasi
        """, (bitki_id,))
        
        kayitlar = cursor.fetchall()
        eksik_araliklar = []
        
        for i, kayit in enumerate(kayitlar):
            if i > 0 and kayit['onceki_zaman']:
                # Zaman farkını hesapla (saat cinsinden)
                import datetime
                onceki = datetime.datetime.fromisoformat(kayit['onceki_zaman'])
                simdiki = datetime.datetime.fromisoformat(kayit['zaman_damgasi'])
                fark_saat = (simdiki - onceki).total_seconds() / 3600
                
                if fark_saat > beklenen_aralik_saat * 2:
                    eksik_araliklar.append({
                        'baslangic': kayit['onceki_zaman'],
                        'bitis': kayit['zaman_damgasi'],
                        'fark_saat': fark_saat
                    })
        
        if eksik_araliklar:
            print(f"Eksik veri aralıkları bulundu: {len(eksik_araliklar)}")
            for aralik in eksik_araliklar:
                print(f"  {aralik['baslangic']} - {aralik['bitis']} ({aralik['fark_saat']:.1f} saat)")
        else:
            print("Eksik veri aralığı bulunamadı")


if __name__ == '__main__':
    print("=== Örnek 1: Basit Sorgu ===")
    ornek_1_basit_sorgu()
    
    print("\n=== Örnek 2: Parametreli Sorgu ===")
    ornek_2_parametreli_sorgu()
    
    print("\n=== Örnek 6: Son Sensör Verisi ===")
    ornek_6_son_sensor_verisi()
    
    print("\n=== Örnek 7: Günlük Ortalama ===")
    ornek_7_gunluk_ortalama()

