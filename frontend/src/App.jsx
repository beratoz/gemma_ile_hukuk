import { BrowserRouter, Link, Route, Routes } from 'react-router'
import Kabuk from './components/Kabuk'
import { SayfaBasligi } from './components/arayuz'
import AnalizSaglayici from './durum/AnalizSaglayici'
import MaddeSaglayici from './durum/MaddeSaglayici'
import AnaSayfa from './sayfalar/AnaSayfa'
import Analizler from './sayfalar/Analizler'
import DosyaDetay from './sayfalar/DosyaDetay'
import Dosyalar from './sayfalar/Dosyalar'
import KayitliAnaliz from './sayfalar/KayitliAnaliz'
import Mevzuat from './sayfalar/Mevzuat'
import Sureler from './sayfalar/Sureler'
import SurenAnaliz from './sayfalar/SurenAnaliz'

function Bulunamadi() {
  return (
    <>
      <SayfaBasligi baslik="Sayfa bulunamadı" />
      <Link to="/" className="text-yesil underline underline-offset-[3px]">
        Ana sayfaya dön
      </Link>
    </>
  )
}

export default function App() {
  return (
    <BrowserRouter>
      <AnalizSaglayici>
        <MaddeSaglayici>
          <Routes>
            <Route element={<Kabuk />}>
              <Route index element={<AnaSayfa />} />
              <Route path="analiz" element={<SurenAnaliz />} />
              <Route path="analizler" element={<Analizler />} />
              <Route path="analizler/:id" element={<KayitliAnaliz />} />
              <Route path="dosyalar" element={<Dosyalar />} />
              <Route path="dosyalar/:id" element={<DosyaDetay />} />
              <Route path="mevzuat/:kaynak?/:no?" element={<Mevzuat />} />
              <Route path="sureler" element={<Sureler />} />
              <Route path="*" element={<Bulunamadi />} />
            </Route>
          </Routes>
        </MaddeSaglayici>
      </AnalizSaglayici>
    </BrowserRouter>
  )
}
