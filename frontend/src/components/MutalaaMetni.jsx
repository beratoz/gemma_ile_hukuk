import { memo, useMemo } from 'react'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { atifAdresiniOku, atifAnahtari, remarkAtif } from '../lib/atif'
import AtifBaglantisi from './AtifBaglantisi'

const EKLENTILER = [remarkGfm, remarkAtif]
const YASAK_OGELER = ['img']

// Model ciktisi. Yalnizca madde atiflari tiklanabilir; modelin yazdigi adresler duz metin kalir.
function MutalaaMetni({ metin, atiflar }) {
  const bilesenler = useMemo(() => {
    const durumlar = new Map((atiflar || []).map((atif) => [atifAnahtari(atif), atif.durum]))

    function Baglanti({ href, children }) {
      const atif = atifAdresiniOku(href)
      if (!atif) {
        return <span>{children}</span>
      }
      return (
        <AtifBaglantisi atif={atif} durum={durumlar.get(atifAnahtari(atif))}>
          {children}
        </AtifBaglantisi>
      )
    }

    return { a: Baglanti }
  }, [atiflar])

  return (
    <div className="mutalaa">
      <Markdown remarkPlugins={EKLENTILER} components={bilesenler} disallowedElements={YASAK_OGELER}>
        {metin}
      </Markdown>
    </div>
  )
}

export default memo(MutalaaMetni)
