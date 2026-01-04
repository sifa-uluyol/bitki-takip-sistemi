"""
Bitki Repository Testleri
"""

import unittest
import sqlite3
from app.repositories.veritabani import veritabani_baglantisi_kur
from app.repositories import bitki_repo as plant_repo, kullanici_repo as user_repo


class TestPlantRepo(unittest.TestCase):
    """Bitki repository test sınıfı"""
    
    @classmethod
    def setUpClass(cls):
        """Test sınıfı başlatıldığında çalışır"""
        # In-memory veritabanı oluştur
        veritabani_baglantisi_kur(':memory:')
        
        # Şemayı oluştur
        conn = sqlite3.connect(':memory:')
        with open('migrations/schema.sql', 'r', encoding='utf-8') as f:
            conn.executescript(f.read())
        conn.close()
        
        # Test kullanıcısı oluştur
        cls.test_kullanici_id = user_repo.kullanici_ekle(
            'test_kullanici',
            'test@example.com',
            'test123'
        )
    
    def setUp(self):
        """Her test öncesi çalışır"""
        # Bitkileri temizle
        conn = sqlite3.connect(':memory:')
        conn.execute("DELETE FROM bitkiler")
        conn.commit()
        conn.close()
    
    def test_bitki_ekle(self):
        """Bitki ekleme testi"""
        bitki_id = plant_repo.bitki_ekle(
            kullanici_id=self.test_kullanici_id,
            isim='Test Bitki',
            tur='Domates',
            ekim_tarihi='2024-01-15'
        )
        
        self.assertIsNotNone(bitki_id)
        self.assertIsInstance(bitki_id, int)
    
    def test_bitki_bul_id_ile(self):
        """ID ile bitki bulma testi"""
        # Bitki ekle
        bitki_id = plant_repo.bitki_ekle(
            kullanici_id=self.test_kullanici_id,
            isim='Test Bitki',
            tur='Domates'
        )
        
        # Bitkiyi bul
        bitki = plant_repo.bitki_bul_id_ile(bitki_id, self.test_kullanici_id)
        
        self.assertIsNotNone(bitki)
        self.assertEqual(bitki['id'], bitki_id)
        self.assertEqual(bitki['isim'], 'Test Bitki')
        self.assertEqual(bitki['tur'], 'Domates')
    
    def test_bitki_guncelle(self):
        """Bitki güncelleme testi"""
        # Bitki ekle
        bitki_id = plant_repo.bitki_ekle(
            kullanici_id=self.test_kullanici_id,
            isim='Test Bitki',
            tur='Domates'
        )
        
        # Bitkiyi güncelle
        basarili = plant_repo.bitki_guncelle(
            bitki_id=bitki_id,
            kullanici_id=self.test_kullanici_id,
            isim='Güncellenmiş İsim'
        )
        
        self.assertTrue(basarili)
        
        # Güncellenmiş bitkiyi kontrol et
        bitki = plant_repo.bitki_bul_id_ile(bitki_id, self.test_kullanici_id)
        self.assertEqual(bitki['isim'], 'Güncellenmiş İsim')
    
    def test_bitki_sil(self):
        """Bitki silme testi"""
        # Bitki ekle
        bitki_id = plant_repo.bitki_ekle(
            kullanici_id=self.test_kullanici_id,
            isim='Test Bitki',
            tur='Domates'
        )
        
        # Bitkiyi sil
        basarili = plant_repo.bitki_sil(bitki_id, self.test_kullanici_id)
        self.assertTrue(basarili)
        
        # Bitkinin silindiğini kontrol et
        bitki = plant_repo.bitki_bul_id_ile(bitki_id, self.test_kullanici_id)
        self.assertIsNone(bitki)
    
    def test_bitkileri_listele(self):
        """Bitki listeleme testi"""
        # Birkaç bitki ekle
        for i in range(5):
            plant_repo.bitki_ekle(
                kullanici_id=self.test_kullanici_id,
                isim=f'Bitki {i}',
                tur='Domates'
            )
        
        # Bitkileri listele
        sonuc = plant_repo.bitkileri_listele(self.test_kullanici_id, sayfa=1, sayfa_boyutu=10)
        
        self.assertEqual(len(sonuc['bitkiler']), 5)
        self.assertEqual(sonuc['toplam'], 5)


if __name__ == '__main__':
    unittest.main()

