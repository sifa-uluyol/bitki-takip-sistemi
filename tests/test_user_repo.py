"""
Kullanıcı Repository Testleri
"""

import unittest
import sqlite3
from app.repositories.veritabani import veritabani_baglantisi_kur, veritabani_olustur
from app.repositories import kullanici_repo as user_repo


class TestUserRepo(unittest.TestCase):
    """Kullanıcı repository test sınıfı"""
    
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
    
    def setUp(self):
        """Her test öncesi çalışır"""
        # Kullanıcıları temizle
        conn = sqlite3.connect(':memory:')
        conn.execute("DELETE FROM kullanicilar")
        conn.commit()
        conn.close()
    
    def test_kullanici_ekle(self):
        """Kullanıcı ekleme testi"""
        kullanici_id = user_repo.kullanici_ekle(
            'test_kullanici',
            'test@example.com',
            'test123'
        )
        
        self.assertIsNotNone(kullanici_id)
        self.assertIsInstance(kullanici_id, int)
    
    def test_kullanici_bul_kullanici_adi_ile(self):
        """Kullanıcı adı ile kullanıcı bulma testi"""
        # Önce kullanıcı ekle
        kullanici_id = user_repo.kullanici_ekle(
            'test_kullanici',
            'test@example.com',
            'test123'
        )
        
        # Kullanıcıyı bul
        kullanici = user_repo.kullanici_bul_kullanici_adi_ile('test_kullanici')
        
        self.assertIsNotNone(kullanici)
        self.assertEqual(kullanici['id'], kullanici_id)
        self.assertEqual(kullanici['kullanici_adi'], 'test_kullanici')
        self.assertEqual(kullanici['email'], 'test@example.com')
    
    def test_sifre_dogrula(self):
        """Şifre doğrulama testi"""
        # Kullanıcı ekle
        kullanici_id = user_repo.kullanici_ekle(
            'test_kullanici',
            'test@example.com',
            'test123'
        )
        
        # Kullanıcıyı bul
        kullanici = user_repo.kullanici_bul_kullanici_adi_ile('test_kullanici')
        
        # Doğru şifre
        self.assertTrue(user_repo.sifre_dogrula(kullanici, 'test123'))
        
        # Yanlış şifre
        self.assertFalse(user_repo.sifre_dogrula(kullanici, 'yanlis_sifre'))
    
    def test_sifre_guncelle(self):
        """Şifre güncelleme testi"""
        # Kullanıcı ekle
        kullanici_id = user_repo.kullanici_ekle(
            'test_kullanici',
            'test@example.com',
            'test123'
        )
        
        # Şifreyi güncelle
        basarili = user_repo.sifre_guncelle(kullanici_id, 'yeni_sifre123')
        self.assertTrue(basarili)
        
        # Yeni şifre ile doğrula
        kullanici = user_repo.kullanici_bul_kullanici_adi_ile('test_kullanici')
        self.assertTrue(user_repo.sifre_dogrula(kullanici, 'yeni_sifre123'))
        self.assertFalse(user_repo.sifre_dogrula(kullanici, 'test123'))


if __name__ == '__main__':
    unittest.main()

