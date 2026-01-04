import React, { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../servisler/KimlikBaglami'
import './Kayit.css'

function Kayit() {
  const [kullanici_adi, setKullaniciAdi] = useState('')
  const [email, setEmail] = useState('')
  const [sifre, setSifre] = useState('')
  const [sifreTekrar, setSifreTekrar] = useState('')
  const [hata, setHata] = useState('')
  const [yukleniyor, setYukleniyor] = useState(false)
  
  const { kayitOl } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    setHata('')

    if (sifre !== sifreTekrar) {
      setHata('Şifreler eşleşmiyor')
      return
    }

    if (sifre.length < 6) {
      setHata('Şifre en az 6 karakter olmalıdır')
      return
    }

    setYukleniyor(true)

    const sonuc = await kayitOl(kullanici_adi, email, sifre)
    
    if (sonuc.basarili) {
      navigate('/dashboard')
    } else {
      setHata(sonuc.hata)
      setYukleniyor(false)
    }
  }

  return (
    <div className="kayit-sayfasi">
      <div className="kayit-kart">
        <h2>Kayıt Ol</h2>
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
            <label>E-posta</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="form-grup">
            <label>Şifre</label>
            <input
              type="password"
              value={sifre}
              onChange={(e) => setSifre(e.target.value)}
              required
              minLength={6}
            />
          </div>
          <div className="form-grup">
            <label>Şifre Tekrar</label>
            <input
              type="password"
              value={sifreTekrar}
              onChange={(e) => setSifreTekrar(e.target.value)}
              required
              minLength={6}
            />
          </div>
          <button type="submit" className="buton buton-birincil" disabled={yukleniyor}>
            {yukleniyor ? 'Kayıt yapılıyor...' : 'Kayıt Ol'}
          </button>
        </form>
        <p className="kayit-giris-link">
          Zaten hesabınız var mı? <Link to="/giris">Giriş yapın</Link>
        </p>
      </div>
    </div>
  )
}

export default Kayit

