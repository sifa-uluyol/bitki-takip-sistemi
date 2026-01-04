import React, { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../servisler/KimlikBaglami'
import './Giris.css'

function Giris() {
  const [kullanici_adi, setKullaniciAdi] = useState('')
  const [sifre, setSifre] = useState('')
  const [hata, setHata] = useState('')
  const [yukleniyor, setYukleniyor] = useState(false)
  
  const { girisYap, mockGirisYap } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    // Direkt mock giriş yap ve dashboard'a yönlendir
    mockGirisYap()
    navigate('/dashboard')
  }

  return (
    <div className="giris-sayfasi">
      <div className="giris-kart">
        <h2>Giriş Yap</h2>
        {hata && <div className="mesaj mesaj-hata">{hata}</div>}
        <form onSubmit={handleSubmit}>
          <div className="form-grup">
            <label>Kullanıcı Adı</label>
            <input
              type="text"
              value={kullanici_adi}
              onChange={(e) => setKullaniciAdi(e.target.value)}
              required
              autoFocus
            />
          </div>
          <div className="form-grup">
            <label>Şifre</label>
            <input
              type="password"
              value={sifre}
              onChange={(e) => setSifre(e.target.value)}
              required
            />
          </div>
          <button type="submit" className="buton buton-birincil" disabled={yukleniyor}>
            {yukleniyor ? 'Giriş yapılıyor...' : 'Giriş Yap'}
          </button>
        </form>
        <p className="giris-kayit-link">
          Hesabınız yok mu? <Link to="/kayit">Kayıt olun</Link>
        </p>
      </div>
    </div>
  )
}

export default Giris

