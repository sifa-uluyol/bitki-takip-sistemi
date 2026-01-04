import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../servisler/KimlikBaglami'
import api from '../servisler/api'
import './Pano.css'

function Pano() {
  const { kullanici } = useAuth()
  const [bitkiler, setBitkiler] = useState([])
  const [yukleniyor, setYukleniyor] = useState(true)

  useEffect(() => {
    bitkileriYukle()
  }, [])

  const bitkileriYukle = async () => {
    try {
      const response = await api.get('/plants?sayfa=1&sayfa_boyutu=5')
      setBitkiler(response.data.bitkiler)
    } catch (error) {
      console.error('Bitkiler yüklenirken hata:', error)
    } finally {
      setYukleniyor(false)
    }
  }

  if (yukleniyor) {
    return <div className="yukleniyor">Yükleniyor...</div>
  }

  return (
    <div className="dashboard">
      <div className="dashboard-baslik">
        <h1>Hoş geldiniz, {kullanici?.kullanici_adi}!</h1>
        <Link to="/bitki-ekle" className="buton buton-birincil">
          + Yeni Bitki Ekle
        </Link>
      </div>

      <div className="dashboard-istatistikler grid grid-3">
        <div className="istatistik-kart">
          <div className="istatistik-deger">{bitkiler.length}</div>
          <div className="istatistik-etiket">Toplam Bitki</div>
        </div>
        <div className="istatistik-kart">
          <div className="istatistik-deger">
            {bitkiler.filter(b => b.son_sensor_verisi).length}
          </div>
          <div className="istatistik-etiket">Aktif Sensör</div>
        </div>
        <div className="istatistik-kart">
          <div className="istatistik-deger">
            {bitkiler.filter(b => {
              const sensor = b.son_sensor_verisi
              if (!sensor) return false
              const puan = sensor.verimlilik_puani || 0
              return puan > 70
            }).length}
          </div>
          <div className="istatistik-etiket">Sağlıklı Bitki</div>
        </div>
      </div>

      <div className="dashboard-bitkiler kart">
        <h2 className="kart-baslik">Son Bitkilerim</h2>
        {bitkiler.length === 0 ? (
          <div className="bos-durum">
            <h3>Henüz bitki eklenmemiş</h3>
            <p>İlk bitkinizi ekleyerek başlayın!</p>
            <Link to="/bitki-ekle" className="buton buton-birincil">
              Bitki Ekle
            </Link>
          </div>
        ) : (
          <div className="bitki-listesi">
            {bitkiler.map(bitki => (
              <Link
                key={bitki.id}
                to={`/bitki/${bitki.id}`}
                className="bitki-kart-link"
              >
                <div className="bitki-kart">
                  <div className="bitki-bilgi">
                    <h3>{bitki.isim}</h3>
                    <p className="bitki-tur">{bitki.tur}</p>
                    {bitki.son_sensor_verisi && (
                      <div className="bitki-sensor">
                        <span>🌡️ {bitki.son_sensor_verisi.sicaklik}°C</span>
                        <span>💧 {bitki.son_sensor_verisi.toprak_nemi}%</span>
                      </div>
                    )}
                  </div>
                  <div className="bitki-ok">→</div>
                </div>
              </Link>
            ))}
          </div>
        )}
        {bitkiler.length > 0 && (
          <div style={{ textAlign: 'center', marginTop: '1.5rem' }}>
            <Link to="/bitkiler" className="buton buton-ikincil">
              Tüm Bitkileri Gör
            </Link>
          </div>
        )}
      </div>
    </div>
  )
}

export default Pano


