import React, { useState, useEffect } from 'react'
import api from '../servisler/api'
import './SohbetBotu.css'

function SohbetBotu() {
  const [aramaMetni, setAramaMetni] = useState('')
  const [bitkiBilgisi, setBitkiBilgisi] = useState(null)
  const [tumBitkiler, setTumBitkiler] = useState([])
  const [yukleniyor, setYukleniyor] = useState(false)
  const [hata, setHata] = useState('')
  const [tumBitkilerYukleniyor, setTumBitkilerYukleniyor] = useState(false)

  useEffect(() => {
    tumBitkileriYukle()
  }, [])

  const tumBitkileriYukle = async () => {
    setTumBitkilerYukleniyor(true)
    try {
      const response = await api.get('/chatbot/tum-bitkiler')
      setTumBitkiler(response.data.bitkiler || [])
    } catch (error) {
      console.error('Bitkiler yüklenirken hata:', error)
    } finally {
      setTumBitkilerYukleniyor(false)
    }
  }

  const bitkiAra = async (e) => {
    e.preventDefault()
    if (!aramaMetni.trim()) {
      setHata('Lütfen bir bitki adı girin')
      return
    }

    setYukleniyor(true)
    setHata('')
    setBitkiBilgisi(null)

    try {
      const response = await api.get(`/chatbot/bilgi?tur=${encodeURIComponent(aramaMetni.trim())}`)
      
      if (response.data.bulundu) {
        setBitkiBilgisi(response.data.bilgi)
        setHata('')
      } else {
        setHata('Bu bitki türü için bilgi bulunamadı. Lütfen farklı bir bitki adı deneyin.')
        setBitkiBilgisi(null)
      }
    } catch (error) {
      if (error.response?.status === 404) {
        setHata('Bu bitki türü için bilgi bulunamadı. Lütfen farklı bir bitki adı deneyin.')
      } else {
        setHata('Arama yapılırken bir hata oluştu. Lütfen tekrar deneyin.')
      }
      setBitkiBilgisi(null)
    } finally {
      setYukleniyor(false)
    }
  }

  const bitkiSec = (bitki) => {
    setAramaMetni(bitki.tur)
    setBitkiBilgisi(null)
    setHata('')
  }

  return (
    <div className="sohbet-botu">
      <div className="sohbet-botu-baslik">
        <h1>🤖 Bitki Bilgi Chatbot</h1>
        <p>Bitki türleriniz hakkında bilimsel bilgiler ve yetiştirme ipuçları alın</p>
      </div>

      <div className="sohbet-botu-icerik">
        <div className="sohbet-botu-arama">
          <form onSubmit={bitkiAra} className="arama-formu">
            <div className="arama-input-grup">
              <input
                type="text"
                value={aramaMetni}
                onChange={(e) => setAramaMetni(e.target.value)}
                placeholder="Bitki adı girin (örn: domates, biber, fesleğen)"
                className="arama-input"
                disabled={yukleniyor}
              />
              <button 
                type="submit" 
                className="arama-buton"
                disabled={yukleniyor || !aramaMetni.trim()}
              >
                {yukleniyor ? 'Aranıyor...' : '🔍 Ara'}
              </button>
            </div>
          </form>

          {hata && (
            <div className="hata-mesaji">
              {hata}
            </div>
          )}
        </div>

        {bitkiBilgisi && (
          <div className="bitki-bilgi-kart">
            <div className="bitki-bilgi-baslik">
              <h2>{bitkiBilgisi.tur}</h2>
              {bitkiBilgisi.bilimsel_isim && (
                <p className="bilimsel-isim">
                  <em>{bitkiBilgisi.bilimsel_isim}</em>
                </p>
              )}
            </div>

            {bitkiBilgisi.aciklama && (
              <div className="bitki-bilgi-bolum">
                <h3>📖 Açıklama</h3>
                <p>{bitkiBilgisi.aciklama}</p>
              </div>
            )}

            {bitkiBilgisi.yetiştirme_ipuclari && (
              <div className="bitki-bilgi-bolum">
                <h3>🌱 Yetiştirme İpuçları</h3>
                <div className="ipucu-grid">
                  {bitkiBilgisi.yetiştirme_ipuclari.toprak && (
                    <div className="ipucu-kart">
                      <h4>🌍 Toprak</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.toprak}</p>
                    </div>
                  )}
                  {bitkiBilgisi.yetiştirme_ipuclari.sulama && (
                    <div className="ipucu-kart">
                      <h4>💧 Sulama</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.sulama}</p>
                    </div>
                  )}
                  {bitkiBilgisi.yetiştirme_ipuclari.sicaklik && (
                    <div className="ipucu-kart">
                      <h4>🌡️ Sıcaklık</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.sicaklik}</p>
                    </div>
                  )}
                  {bitkiBilgisi.yetiştirme_ipuclari.isik && (
                    <div className="ipucu-kart">
                      <h4>☀️ Işık</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.isik}</p>
                    </div>
                  )}
                  {bitkiBilgisi.yetiştirme_ipuclari.gubreleme && (
                    <div className="ipucu-kart">
                      <h4>🌿 Gübreleme</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.gubreleme}</p>
                    </div>
                  )}
                  {bitkiBilgisi.yetiştirme_ipuclari.hasat && (
                    <div className="ipucu-kart">
                      <h4>✂️ Hasat</h4>
                      <p>{bitkiBilgisi.yetiştirme_ipuclari.hasat}</p>
                    </div>
                  )}
                </div>
              </div>
            )}

            {bitkiBilgisi.hastaliklar && bitkiBilgisi.hastaliklar.length > 0 && (
              <div className="bitki-bilgi-bolum">
                <h3>⚠️ Yaygın Hastalıklar</h3>
                <ul className="hastalik-listesi">
                  {bitkiBilgisi.hastaliklar.map((hastalik, index) => (
                    <li key={index}>{hastalik}</li>
                  ))}
                </ul>
              </div>
            )}

            {bitkiBilgisi.onemli_notlar && (
              <div className="bitki-bilgi-bolum onemli-not">
                <h3>💡 Önemli Notlar</h3>
                <p>{bitkiBilgisi.onemli_notlar}</p>
              </div>
            )}
          </div>
        )}

        <div className="tum-bitkiler-bolum">
          <h3>📚 Mevcut Bitki Türleri</h3>
          {tumBitkilerYukleniyor ? (
            <p>Yükleniyor...</p>
          ) : tumBitkiler.length > 0 ? (
            <div className="bitki-listesi">
              {tumBitkiler.map((bitki, index) => (
                <button
                  key={index}
                  onClick={() => bitkiSec(bitki)}
                  className="bitki-etiket"
                >
                  {bitki.tur}
                  {bitki.bilimsel_isim && (
                    <span className="bilimsel-isim-kucuk">
                      {' '}({bitki.bilimsel_isim})
                    </span>
                  )}
                </button>
              ))}
            </div>
          ) : (
            <p>Bitki listesi yüklenemedi.</p>
          )}
        </div>
      </div>
    </div>
  )
}

export default SohbetBotu

