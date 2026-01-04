import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import api from '../servisler/api'
import './Bitkiler.css'

function Bitkiler() {
  const [bitkiler, setBitkiler] = useState([])
  const [yukleniyor, setYukleniyor] = useState(true)
  const [sayfa, setSayfa] = useState(1)
  const [toplam, setToplam] = useState(0)
  const sayfaBoyutu = 20

  useEffect(() => {
    bitkileriYukle()
  }, [sayfa])

  const bitkileriYukle = async () => {
    setYukleniyor(true)
    try {
      const response = await api.get(`/plants?sayfa=${sayfa}&sayfa_boyutu=${sayfaBoyutu}`)
      setBitkiler(response.data.bitkiler)
      setToplam(response.data.toplam)
    } catch (error) {
      console.error('Bitkiler yüklenirken hata:', error)
    } finally {
      setYukleniyor(false)
    }
  }

  const toplamSayfa = Math.ceil(toplam / sayfaBoyutu)

  if (yukleniyor) {
    return <div className="yukleniyor">Yükleniyor...</div>
  }

  return (
    <div className="bitkiler-sayfasi">
      <div className="bitkiler-baslik">
        <h1>Bitkilerim</h1>
        <Link to="/bitki-ekle" className="buton buton-birincil">
          + Yeni Bitki Ekle
        </Link>
      </div>

      {bitkiler.length === 0 ? (
        <div className="bos-durum kart">
          <h3>Henüz bitki eklenmemiş</h3>
          <p>İlk bitkinizi ekleyerek başlayın!</p>
          <Link to="/bitki-ekle" className="buton buton-birincil">
            Bitki Ekle
          </Link>
        </div>
      ) : (
        <>
          <div className="bitkiler-grid grid grid-3">
            {bitkiler.map(bitki => (
              <Link
                key={bitki.id}
                to={`/bitki/${bitki.id}`}
                className="bitki-kart-detay"
              >
                <div className="bitki-kart-ikon">🌱</div>
                <h3>{bitki.isim}</h3>
                <p className="bitki-kart-tur">{bitki.tur}</p>
                {bitki.bilimsel_isim && (
                  <p className="bitki-kart-bilimsel">{bitki.bilimsel_isim}</p>
                )}
                {bitki.son_sensor_verisi && (
                  <div className="bitki-kart-sensor">
                    <div>🌡️ {bitki.son_sensor_verisi.sicaklik}°C</div>
                    <div>💧 {bitki.son_sensor_verisi.toprak_nemi}%</div>
                  </div>
                )}
              </Link>
            ))}
          </div>

          {toplamSayfa > 1 && (
            <div className="sayfalama">
              <button
                onClick={() => setSayfa(s => Math.max(1, s - 1))}
                disabled={sayfa === 1}
                className="buton buton-ikincil"
              >
                Önceki
              </button>
              <span className="sayfa-bilgisi">
                Sayfa {sayfa} / {toplamSayfa}
              </span>
              <button
                onClick={() => setSayfa(s => Math.min(toplamSayfa, s + 1))}
                disabled={sayfa === toplamSayfa}
                className="buton buton-ikincil"
              >
                Sonraki
              </button>
            </div>
          )}
        </>
      )}
    </div>
  )
}

export default Bitkiler


