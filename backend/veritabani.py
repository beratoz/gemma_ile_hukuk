"""Panel verileri: dosyalar, analizler, sureler, sabitlenen maddeler (SQLite, stdlib).

Muvekkil bilgisi iceren veriler tarayicida degil, bu makinedeki tek bir
SQLite dosyasinda tutulur (varsayilan: data/panel.db, git'e girmez).
"""

from __future__ import annotations

import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime

SEMA = """
CREATE TABLE IF NOT EXISTS dosyalar (
    id TEXT PRIMARY KEY,
    ad TEXT NOT NULL,
    esas_no TEXT NOT NULL DEFAULT '',
    mahkeme TEXT NOT NULL DEFAULT '',
    muvekkil TEXT NOT NULL DEFAULT '',
    sifat TEXT NOT NULL DEFAULT '',
    asama TEXT NOT NULL DEFAULT '',
    kapali INTEGER NOT NULL DEFAULT 0,
    notlar TEXT NOT NULL DEFAULT '',
    olusturma TEXT NOT NULL,
    guncelleme TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS analizler (
    id TEXT PRIMARY KEY,
    dosya_id TEXT REFERENCES dosyalar(id) ON DELETE CASCADE,
    baslik TEXT NOT NULL,
    soru TEXT NOT NULL,
    ek_soru TEXT NOT NULL DEFAULT '',
    ek_bilgi TEXT NOT NULL DEFAULT '',
    mutalaa TEXT NOT NULL,
    kavramlar TEXT NOT NULL DEFAULT '[]',
    referanslar TEXT NOT NULL DEFAULT '[]',
    kaynaksiz_araliklar TEXT NOT NULL DEFAULT '[]',
    model TEXT NOT NULL DEFAULT '',
    tamamlandi INTEGER NOT NULL DEFAULT 1,
    olusturma TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sureler (
    id TEXT PRIMARY KEY,
    dosya_id TEXT REFERENCES dosyalar(id) ON DELETE CASCADE,
    ad TEXT NOT NULL,
    son_gun TEXT NOT NULL,
    dayanak TEXT NOT NULL DEFAULT '',
    aciklama TEXT NOT NULL DEFAULT '',
    tamamlandi INTEGER NOT NULL DEFAULT 0,
    olusturma TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dosya_maddeleri (
    dosya_id TEXT NOT NULL REFERENCES dosyalar(id) ON DELETE CASCADE,
    kaynak TEXT NOT NULL,
    no INTEGER NOT NULL,
    olusturma TEXT NOT NULL,
    PRIMARY KEY (dosya_id, kaynak, no)
);
CREATE INDEX IF NOT EXISTS analizler_dosya ON analizler(dosya_id);
CREATE INDEX IF NOT EXISTS sureler_son_gun ON sureler(tamamlandi, son_gun);
"""

DOSYA_ALANLARI = ("ad", "esas_no", "mahkeme", "muvekkil", "sifat", "asama", "kapali", "notlar")
ANALIZ_DEGISEN_ALANLAR = ("dosya_id", "baslik")
SURE_ALANLARI = ("dosya_id", "ad", "son_gun", "dayanak", "aciklama", "tamamlandi")
JSON_ALANLARI = ("kavramlar", "referanslar", "kaynaksiz_araliklar")
MANTIKSAL_ALANLAR = ("kapali", "tamamlandi")

BASLIK_UZUNLUGU = 80


class KayitBulunamadi(Exception):
    """Istenen dosya, analiz veya sure yok."""


def simdi() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def baslik_uret(soru: str) -> str:
    """Olay metninin ilk cumlesinden kisa bir baslik cikarir."""
    metin = " ".join(soru.split())
    if len(metin) <= BASLIK_UZUNLUGU:
        return metin
    return metin[:BASLIK_UZUNLUGU].rsplit(" ", 1)[0] + "…"


def sozluge_cevir(satir: sqlite3.Row) -> dict:
    kayit = dict(satir)
    for alan in JSON_ALANLARI:
        if alan in kayit:
            kayit[alan] = json.loads(kayit[alan])
    for alan in MANTIKSAL_ALANLAR:
        if alan in kayit:
            kayit[alan] = bool(kayit[alan])
    return kayit


class PanelVeritabani:
    def __init__(self, yol: str):
        self.yol = yol
        klasor = os.path.dirname(yol)
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with self.baglan() as baglanti:
            baglanti.executescript(SEMA)

    @contextmanager
    def baglan(self):
        """Her islem icin kisa omurlu baglanti; hata olursa geri alinir."""
        baglanti = sqlite3.connect(self.yol)
        baglanti.row_factory = sqlite3.Row
        baglanti.execute("PRAGMA foreign_keys = ON")
        try:
            with baglanti:
                yield baglanti
        finally:
            baglanti.close()

    def _guncelle(self, tablo: str, kimlik: str, degerler: dict, izinli_alanlar: tuple):
        alanlar = [alan for alan in izinli_alanlar if alan in degerler]
        if not alanlar:
            return
        atamalar = ", ".join(f"{alan} = ?" for alan in alanlar)
        with self.baglan() as baglanti:
            sonuc = baglanti.execute(
                f"UPDATE {tablo} SET {atamalar} WHERE id = ?",
                [degerler[alan] for alan in alanlar] + [kimlik],
            )
            if sonuc.rowcount == 0:
                raise KayitBulunamadi()

    def _sil(self, tablo: str, kimlik: str):
        with self.baglan() as baglanti:
            if baglanti.execute(f"DELETE FROM {tablo} WHERE id = ?", [kimlik]).rowcount == 0:
                raise KayitBulunamadi()

    # --- Dosyalar ---

    def dosyalar(self) -> list[dict]:
        with self.baglan() as baglanti:
            satirlar = baglanti.execute(
                """
                SELECT d.*,
                    (SELECT COUNT(*) FROM analizler a WHERE a.dosya_id = d.id) AS analiz_sayisi,
                    (SELECT MIN(s.son_gun) FROM sureler s WHERE s.dosya_id = d.id AND s.tamamlandi = 0) AS siradaki_sure
                FROM dosyalar d
                ORDER BY d.kapali, d.guncelleme DESC
                """
            ).fetchall()
        return [sozluge_cevir(satir) for satir in satirlar]

    def dosya_ekle(self, bilgiler: dict) -> dict:
        kimlik = str(uuid.uuid4())
        zaman = simdi()
        with self.baglan() as baglanti:
            baglanti.execute(
                "INSERT INTO dosyalar (id, ad, olusturma, guncelleme) VALUES (?, ?, ?, ?)",
                [kimlik, bilgiler["ad"], zaman, zaman],
            )
        self._guncelle("dosyalar", kimlik, bilgiler, DOSYA_ALANLARI)
        return self.dosya(kimlik)

    def dosya(self, kimlik: str) -> dict:
        with self.baglan() as baglanti:
            satir = baglanti.execute("SELECT * FROM dosyalar WHERE id = ?", [kimlik]).fetchone()
            if satir is None:
                raise KayitBulunamadi()
            maddeler = baglanti.execute(
                "SELECT kaynak, no FROM dosya_maddeleri WHERE dosya_id = ? ORDER BY kaynak DESC, no",
                [kimlik],
            ).fetchall()
        dosya = sozluge_cevir(satir)
        dosya["maddeler"] = [dict(madde) for madde in maddeler]
        dosya["analizler"] = self.analizler(dosya_id=kimlik)
        dosya["sureler"] = self.sureler(dosya_id=kimlik)
        return dosya

    def dosya_guncelle(self, kimlik: str, degerler: dict) -> dict:
        self._guncelle("dosyalar", kimlik, degerler, DOSYA_ALANLARI)
        self._dosyaya_dokun(kimlik)
        return self.dosya(kimlik)

    def dosya_sil(self, kimlik: str):
        self._sil("dosyalar", kimlik)

    def _dosyaya_dokun(self, kimlik: str | None):
        """Dosyanin son islem zamanini yeniler."""
        if not kimlik:
            return
        with self.baglan() as baglanti:
            baglanti.execute("UPDATE dosyalar SET guncelleme = ? WHERE id = ?", [simdi(), kimlik])

    def madde_sabitle(self, dosya_id: str, kaynak: str, numara: int):
        with self.baglan() as baglanti:
            baglanti.execute(
                "INSERT OR IGNORE INTO dosya_maddeleri (dosya_id, kaynak, no, olusturma) VALUES (?, ?, ?, ?)",
                [dosya_id, kaynak, numara, simdi()],
            )
        self._dosyaya_dokun(dosya_id)

    def madde_birak(self, dosya_id: str, kaynak: str, numara: int):
        with self.baglan() as baglanti:
            baglanti.execute(
                "DELETE FROM dosya_maddeleri WHERE dosya_id = ? AND kaynak = ? AND no = ?",
                [dosya_id, kaynak, numara],
            )
        self._dosyaya_dokun(dosya_id)

    # --- Analizler ---

    def analizler(self, dosya_id: str | None = None, limit: int = 200) -> list[dict]:
        """Liste gorunumu icin mutalaa metni olmadan dondurur."""
        kosul = "WHERE a.dosya_id = ?" if dosya_id else ""
        degerler = [dosya_id] if dosya_id else []
        with self.baglan() as baglanti:
            satirlar = baglanti.execute(
                f"""
                SELECT a.id, a.dosya_id, a.baslik, a.referanslar, a.tamamlandi, a.olusturma, d.ad AS dosya_adi
                FROM analizler a LEFT JOIN dosyalar d ON d.id = a.dosya_id
                {kosul}
                ORDER BY a.olusturma DESC, a.rowid DESC LIMIT ?
                """,
                degerler + [limit],
            ).fetchall()
        return [sozluge_cevir(satir) for satir in satirlar]

    def analiz_ekle(self, bilgiler: dict) -> dict:
        kimlik = str(uuid.uuid4())
        with self.baglan() as baglanti:
            baglanti.execute(
                """
                INSERT INTO analizler (id, dosya_id, baslik, soru, ek_soru, ek_bilgi, mutalaa, kavramlar,
                    referanslar, kaynaksiz_araliklar, model, tamamlandi, olusturma)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    kimlik,
                    bilgiler.get("dosya_id"),
                    bilgiler.get("baslik") or baslik_uret(bilgiler["soru"]),
                    bilgiler["soru"],
                    bilgiler.get("ek_soru", ""),
                    bilgiler.get("ek_bilgi", ""),
                    bilgiler["mutalaa"],
                    json.dumps(bilgiler.get("kavramlar", []), ensure_ascii=False),
                    json.dumps(bilgiler.get("referanslar", []), ensure_ascii=False),
                    json.dumps(bilgiler.get("kaynaksiz_araliklar", []), ensure_ascii=False),
                    bilgiler.get("model", ""),
                    bilgiler.get("tamamlandi", True),
                    bilgiler.get("olusturma") or simdi(),
                ],
            )
        self._dosyaya_dokun(bilgiler.get("dosya_id"))
        return self.analiz(kimlik)

    def analiz(self, kimlik: str) -> dict:
        with self.baglan() as baglanti:
            satir = baglanti.execute(
                """
                SELECT a.*, d.ad AS dosya_adi
                FROM analizler a LEFT JOIN dosyalar d ON d.id = a.dosya_id WHERE a.id = ?
                """,
                [kimlik],
            ).fetchone()
        if satir is None:
            raise KayitBulunamadi()
        return sozluge_cevir(satir)

    def analiz_guncelle(self, kimlik: str, degerler: dict) -> dict:
        self._guncelle("analizler", kimlik, degerler, ANALIZ_DEGISEN_ALANLAR)
        self._dosyaya_dokun(degerler.get("dosya_id"))
        return self.analiz(kimlik)

    def analiz_sil(self, kimlik: str):
        self._sil("analizler", kimlik)

    # --- Sureler ---

    def sureler(self, dosya_id: str | None = None, yalniz_acik: bool = False) -> list[dict]:
        kosullar = []
        degerler = []
        if dosya_id:
            kosullar.append("s.dosya_id = ?")
            degerler.append(dosya_id)
        if yalniz_acik:
            kosullar.append("s.tamamlandi = 0")
        kosul = "WHERE " + " AND ".join(kosullar) if kosullar else ""

        with self.baglan() as baglanti:
            satirlar = baglanti.execute(
                f"""
                SELECT s.*, d.ad AS dosya_adi
                FROM sureler s LEFT JOIN dosyalar d ON d.id = s.dosya_id
                {kosul}
                ORDER BY s.tamamlandi, s.son_gun, s.rowid
                """,
                degerler,
            ).fetchall()
        return [sozluge_cevir(satir) for satir in satirlar]

    def sure_ekle(self, bilgiler: dict) -> dict:
        kimlik = str(uuid.uuid4())
        with self.baglan() as baglanti:
            baglanti.execute(
                "INSERT INTO sureler (id, ad, son_gun, olusturma) VALUES (?, ?, ?, ?)",
                [kimlik, bilgiler["ad"], bilgiler["son_gun"], simdi()],
            )
        self._guncelle("sureler", kimlik, bilgiler, SURE_ALANLARI)
        self._dosyaya_dokun(bilgiler.get("dosya_id"))
        return self.sure(kimlik)

    def sure(self, kimlik: str) -> dict:
        with self.baglan() as baglanti:
            satir = baglanti.execute(
                """
                SELECT s.*, d.ad AS dosya_adi
                FROM sureler s LEFT JOIN dosyalar d ON d.id = s.dosya_id WHERE s.id = ?
                """,
                [kimlik],
            ).fetchone()
        if satir is None:
            raise KayitBulunamadi()
        return sozluge_cevir(satir)

    def sure_guncelle(self, kimlik: str, degerler: dict) -> dict:
        self._guncelle("sureler", kimlik, degerler, SURE_ALANLARI)
        return self.sure(kimlik)

    def sure_sil(self, kimlik: str):
        self._sil("sureler", kimlik)
