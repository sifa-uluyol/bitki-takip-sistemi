import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './servisler/KimlikBaglami'
import UstMenu from './bilesenler/UstMenu'
import AnaSayfa from './sayfalar/AnaSayfa'
import Giris from './sayfalar/Giris'
import Kayit from './sayfalar/Kayit'
import Pano from './sayfalar/Pano'
import Bitkiler from './sayfalar/Bitkiler'
import BitkiEkle from './sayfalar/BitkiEkle'
import BitkiDetay from './sayfalar/BitkiDetay'
import SohbetBotu from './sayfalar/SohbetBotu'
import './App.css'

function App() {
  return (
    <AuthProvider>
      <Router>
        <div className="app">
          <UstMenu />
          <main className="main-content">
            <Routes>
              <Route path="/" element={<AnaSayfa />} />
              <Route path="/giris" element={<Giris />} />
              <Route path="/kayit" element={<Kayit />} />
              <Route path="/dashboard" element={<Pano />} />
              <Route path="/bitkiler" element={<Bitkiler />} />
              <Route path="/bitki-ekle" element={<BitkiEkle />} />
              <Route path="/bitki/:id" element={<BitkiDetay />} />
              <Route path="/chatbot" element={<SohbetBotu />} />
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </main>
        </div>
      </Router>
    </AuthProvider>
  )
}

export default App

