import React, { createContext, useState, useContext, useEffect } from 'react'
import api from './api'

const KimlikBaglami = createContext()

export function useAuth() {
  return useContext(KimlikBaglami)
}

export function AuthProvider({ children }) {
  const [kullanici, setKullanici] = useState(null)
  const [yukleniyor, setYukleniyor] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('token')
    const kullaniciData = localStorage.getItem('kullanici')
    
    if (token && kullaniciData) {
      try {
        setKullanici(JSON.parse(kullaniciData))
      } catch (e) {
        localStorage.removeItem('token')
        localStorage.removeItem('kullanici')
      }
    }
    setYukleniyor(false)
  }, [])

  const girisYap = async (kullanici_adi, sifre) => {
    try {
      const response = await api.post('/auth/giris', { kullanici_adi, sifre })
      const { token, kullanici: kullaniciData } = response.data
      
      localStorage.setItem('token', token)
      localStorage.setItem('kullanici', JSON.stringify(kullaniciData))
      setKullanici(kullaniciData)
      
      return { basarili: true }
    } catch (error) {
      return {
        basarili: false,
        hata: error.response?.data?.hata || 'Giriş başarısız'
      }
    }
  }

  const kayitOl = async (kullanici_adi, email, sifre) => {
    try {
      const response = await api.post('/auth/kayit', { kullanici_adi, email, sifre })
      const { token, kullanici: kullaniciData } = response.data
      
      localStorage.setItem('token', token)
      localStorage.setItem('kullanici', JSON.stringify(kullaniciData))
      setKullanici(kullaniciData)
      
      return { basarili: true }
    } catch (error) {
      return {
        basarili: false,
        hata: error.response?.data?.hata || 'Kayıt başarısız'
      }
    }
  }

  const cikisYap = () => {
    localStorage.removeItem('token')
    localStorage.removeItem('kullanici')
    setKullanici(null)
  }

  // Mock giriş - kayıt olmadan direkt giriş yap
  const mockGirisYap = () => {
    const mockKullanici = {
      id: 1,
      kullanici_adi: 'Demo Kullanıcı',
      email: 'demo@example.com'
    }
    // Mock token oluştur (basit bir string)
    const mockToken = 'mock_token_demo_kullanici'
    
    localStorage.setItem('token', mockToken)
    localStorage.setItem('kullanici', JSON.stringify(mockKullanici))
    setKullanici(mockKullanici)
    
    return { basarili: true }
  }

  const deger = {
    kullanici,
    yukleniyor,
    girisYap,
    kayitOl,
    cikisYap,
    mockGirisYap
  }

  return <KimlikBaglami.Provider value={deger}>{children}</KimlikBaglami.Provider>
}

