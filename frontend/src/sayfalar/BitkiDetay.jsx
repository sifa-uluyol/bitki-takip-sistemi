import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import api from '../servisler/api'
import './BitkiDetay.css'

function BitkiDetay() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [bitki, setBitki] = useState(null)
  const [yukleniyor, setYukleniyor] = useState(true)
  const [hata, setHata] = useState('')

  useEffect(() => {
    bitkiYukle()
  }, [id])

  const bitkiYukle = async () => {
    try {
      const response = await api.get(`/plants/${id}`)
      setBitki(response.data.bitki)
    } catch (error) {
      setHata('Bitki bulunamadı')
    } finally {
      setYukleniyor(false)
    }
  }

  const handleSil = async () => {
    if (!window.confirm('Bu bitkiyi silmek istediğinizden emin misiniz?')) {
      return
    }

    try {
      await api.delete(`/plants/${id}`)
      navigate('/bitkiler')
    } catch (error) {
      setHata('Bitki silinirken bir hata oluştu')
    }
  }

  if (yukleniyor) {
    return <div className="yukleniyor">Yükleniyor...</div>
  }

  if (hata || !bitki) {
    return (
      <div className="kart">
        <div className="mesaj mesaj-hata">{hata || 'Bitki bulunamadı'}</div>
        <button onClick={() => navigate('/bitkiler')} className="buton buton-ikincil">
          Bitkiler Listesine Dön
        </button>
      </div>
    )
  }

  return (
    <div className="bitki-detay">
      <div className="bitki-detay-baslik">
        <h1>{bitki.isim}</h1>
        <div className="bitki-detay-aksiyonlar">
          <button
            onClick={() => navigate(`/bitki/${id}/duzenle`)}
            className="buton buton-ikincil"
          >
            Düzenle
          </button>
          <button onClick={handleSil} className="buton buton-tehlike">
            Sil
          </button>
        </div>
      </div>

      <div className="grid grid-2">
        <div className="kart">
          <h2 className="kart-baslik">Genel Bilgiler</h2>
          <div className="bilgi-listesi">
            <div className="bilgi-item">
              <span className="bilgi-etiket">Tür:</span>
              <span className="bilgi-deger">{bitki.tur}</span>
            </div>
            {bitki.bilimsel_isim && (
              <div className="bilgi-item">
                <span className="bilgi-etiket">Bilimsel İsim:</span>
                <span className="bilgi-deger">{bitki.bilimsel_isim}</span>
              </div>
            )}
            {bitki.ekim_tarihi && (
              <div className="bilgi-item">
                <span className="bilgi-etiket">Ekim Tarihi:</span>
                <span className="bilgi-deger">{bitki.ekim_tarihi}</span>
              </div>
            )}
            {bitki.notlar && (
              <div className="bilgi-item">
                <span className="bilgi-etiket">Notlar:</span>
                <span className="bilgi-deger">{bitki.notlar}</span>
              </div>
            )}
          </div>
        </div>

        {bitki.son_sensor_verisi && (
          <div className="kart">
            <h2 className="kart-baslik">Son Sensör Verisi</h2>
            <div className="sensor-verileri">
              <div className="sensor-item">
                <span className="sensor-ikon">🌡️</span>
                <div>
                  <div className="sensor-etiket">Sıcaklık</div>
                  <div className="sensor-deger">{bitki.son_sensor_verisi.sicaklik}°C</div>
                </div>
              </div>
              <div className="sensor-item">
                <span className="sensor-ikon">💧</span>
                <div>
                  <div className="sensor-etiket">Toprak Nemi</div>
                  <div className="sensor-deger">{bitki.son_sensor_verisi.toprak_nemi}%</div>
                </div>
              </div>
              <div className="sensor-item">
                <span className="sensor-ikon">🌫️</span>
                <div>
                  <div className="sensor-etiket">Nem</div>
                  <div className="sensor-deger">{bitki.son_sensor_verisi.nem}%</div>
                </div>
              </div>
              <div className="sensor-item">
                <span className="sensor-ikon">☀️</span>
                <div>
                  <div className="sensor-etiket">Işık</div>
                  <div className="sensor-deger">{bitki.son_sensor_verisi.isik} lux</div>
                </div>
              </div>
              {bitki.son_sensor_verisi.toprak_ph && (
                <div className="sensor-item">
                  <span className="sensor-ikon">🧪</span>
                  <div>
                    <div className="sensor-etiket">Toprak pH</div>
                    <div className="sensor-deger">{bitki.son_sensor_verisi.toprak_ph}</div>
                  </div>
                </div>
              )}
            </div>
            <div className="sensor-zaman">
              Son ölçüm: {new Date(bitki.son_sensor_verisi.zaman_damgasi).toLocaleString('tr-TR')}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default BitkiDetay


