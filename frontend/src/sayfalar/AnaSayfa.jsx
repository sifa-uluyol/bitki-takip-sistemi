import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../servisler/KimlikBaglami'
import './AnaSayfa.css'

function AnaSayfa() {
  const { kullanici, mockGirisYap } = useAuth()
  const navigate = useNavigate()

  const handleGirisYap = () => {
    mockGirisYap()
    navigate('/dashboard')
  }

  return (
    <div className="ana-sayfa">
      <div className="ana-sayfa-hero">
        <h1>🌱 Bitki Takip Sistemi</h1>
        <p className="ana-sayfa-aciklama">
          Bitkilerinizi takip edin, sensör verilerini analiz edin ve 
          sağlıklı bir bahçe yetiştirin.
        </p>
        {!kullanici ? (
          <div className="ana-sayfa-aksiyonlar">
            <Link to="/kayit" className="buton buton-birincil">
              Hemen Başla
            </Link>
            <button onClick={handleGirisYap} className="buton buton-ikincil">
              Giriş Yap
            </button>
          </div>
        ) : (
          <div className="ana-sayfa-aksiyonlar">
            <Link to="/dashboard" className="buton buton-birincil">
              Pano'ya Git
            </Link>
            <Link to="/bitkiler" className="buton buton-ikincil">
              Bitkilerim
            </Link>
          </div>
        )}
      </div>

      <div className="ana-sayfa-ozellikler grid grid-3">
        <div className="ozellik-kart">
          <div className="ozellik-ikon">📊</div>
          <h3>Sensör Takibi</h3>
          <p>Bitkilerinizin nem, sıcaklık, ışık ve toprak pH değerlerini takip edin.</p>
        </div>
        <div className="ozellik-kart">
          <div className="ozellik-ikon">📅</div>
          <h3>Takvim & Analitik</h3>
          <p>Günlük, haftalık, aylık ve yıllık performans metriklerini görüntüleyin.</p>
        </div>
        <div className="ozellik-kart">
          <div className="ozellik-ikon">🤖</div>
          <h3>Akıllı Chatbot</h3>
          <p>Bitki türleriniz hakkında bilimsel bilgiler ve yetiştirme ipuçları alın.</p>
        </div>
      </div>
    </div>
  )
}

export default AnaSayfa

