import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../servisler/api'
import './BitkiEkle.css'

function BitkiEkle() {
  const [formData, setFormData] = useState({
    isim: '',
    tur: '',
    bilimsel_isim: '',
    ekim_tarihi: '',
    notlar: ''
  })
  const [hata, setHata] = useState('')
  const [yukleniyor, setYukleniyor] = useState(false)
  const navigate = useNavigate()

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setHata('')
    setYukleniyor(true)

    try {
      await api.post('/plants', formData)
      navigate('/bitkiler')
    } catch (error) {
      setHata(error.response?.data?.hata || 'Bitki eklenirken bir hata oluştu')
      setYukleniyor(false)
    }
  }

  return (
    <div className="bitki-ekle-sayfasi">
      <div className="kart">
        <h2 className="kart-baslik">Yeni Bitki Ekle</h2>
        {hata && <div className="mesaj mesaj-hata">{hata}</div>}
        <form onSubmit={handleSubmit}>
          <div className="form-grup">
            <label>Bitki Adı *</label>
            <input
              type="text"
              name="isim"
              value={formData.isim}
              onChange={handleChange}
              required
              placeholder="Örn: Domates Fidesi"
            />
          </div>
          <div className="form-grup">
            <label>Bitki Türü *</label>
            <input
              type="text"
              name="tur"
              value={formData.tur}
              onChange={handleChange}
              required
              placeholder="Örn: Domates"
            />
          </div>
          <div className="form-grup">
            <label>Bilimsel İsim</label>
            <input
              type="text"
              name="bilimsel_isim"
              value={formData.bilimsel_isim}
              onChange={handleChange}
              placeholder="Örn: Solanum lycopersicum"
            />
          </div>
          <div className="form-grup">
            <label>Ekim Tarihi</label>
            <input
              type="date"
              name="ekim_tarihi"
              value={formData.ekim_tarihi}
              onChange={handleChange}
            />
          </div>
          <div className="form-grup">
            <label>Notlar</label>
            <textarea
              name="notlar"
              value={formData.notlar}
              onChange={handleChange}
              placeholder="Bitki hakkında notlar..."
              rows="4"
            />
          </div>
          <div className="form-aksiyonlar">
            <button type="submit" className="buton buton-birincil" disabled={yukleniyor}>
              {yukleniyor ? 'Ekleniyor...' : 'Bitki Ekle'}
            </button>
            <button
              type="button"
              onClick={() => navigate('/bitkiler')}
              className="buton buton-ikincil"
            >
              İptal
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default BitkiEkle


