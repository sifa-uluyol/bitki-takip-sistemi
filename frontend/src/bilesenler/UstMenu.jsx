import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../servisler/KimlikBaglami'
import './UstMenu.css'

function UstMenu() {
  const { kullanici, cikisYap, mockGirisYap } = useAuth()
  const navigate = useNavigate()

  const handleCikis = () => {
    cikisYap()
    navigate('/')
  }

  const handleGiris = () => {
    mockGirisYap()
    navigate('/dashboard')
  }

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">
          🌱 Bitki Takip
        </Link>
        <div className="navbar-menu">
          {kullanici ? (
            <>
              <Link to="/dashboard" className="navbar-link">
                Pano
              </Link>
              <Link to="/bitkiler" className="navbar-link">
                Bitkilerim
              </Link>
              <Link to="/bitki-ekle" className="navbar-link">
                Bitki Ekle
              </Link>
              <Link to="/chatbot" className="navbar-link">
                🤖 Chatbot
              </Link>
              <span className="navbar-kullanici">
                {kullanici.kullanici_adi}
              </span>
              <button onClick={handleCikis} className="navbar-cikis">
                Çıkış
              </button>
            </>
          ) : (
            <>
              <button 
                onClick={handleGiris}
                className="navbar-link"
                style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'inherit', fontSize: 'inherit', textDecoration: 'none' }}
              >
                Giriş
              </button>
              <Link to="/kayit" className="navbar-link navbar-kayit">
                Kayıt Ol
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}

export default UstMenu

