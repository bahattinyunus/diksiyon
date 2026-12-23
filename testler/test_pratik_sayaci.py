"""araclar/pratik_sayaci.py ve veri/tekerlemeler.json için birim testleri."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "araclar"))

import pratik_sayaci as ps  # noqa: E402


class PratikSayaciTestleri(unittest.TestCase):
    def test_veri_seti_gecerli_ve_kapsamli(self) -> None:
        veri = ps.veri_yukle()
        hatalar = ps.veriyi_denetle(veri)
        self.assertEqual(hatalar, [], f"Veri seti hataları: {hatalar}")
        self.assertGreaterEqual(len(veri["tekerlemeler"]), 50)

    def test_filtreleme_grup_tur_zorluk(self) -> None:
        veri = ps.veri_yukle()
        kayitlar = veri["tekerlemeler"]
        ss = ps.kayitlari_filtrele(kayitlar, grup="s-s")
        self.assertTrue(ss)
        self.assertTrue(all(k["grup"] == "s-s" for k in ss))

        ileri = ps.kayitlari_filtrele(kayitlar, zorluk="ileri")
        self.assertTrue(ileri)
        self.assertTrue(all(k["zorluk"] == "ileri" for k in ileri))

        geleneksel_kolay = ps.kayitlari_filtrele(
            kayitlar, tur="geleneksel", zorluk="kolay"
        )
        self.assertTrue(geleneksel_kolay)

    def test_okuma_suresi_hesapla(self) -> None:
        metin = "kelime " * 130
        kelime, dk, sn = ps.okuma_suresi_hesapla(metin, 130)
        self.assertEqual((kelime, dk, sn), (130, 1, 0))

        with self.assertRaises(ValueError):
            ps.okuma_suresi_hesapla(metin, 0)

    def test_veriyi_denetle_hatalari_yakalar(self) -> None:
        hatali = {
            "tekerlemeler": [
                {
                    "id": "x-01",
                    "grup": "l",
                    "tur": "gecersiz-tur",
                    "zorluk": "imkansiz",
                    "metin": "",
                    "odak": "test",
                    "yaygin_hata": "test",
                }
            ]
        }
        hatalar = ps.veriyi_denetle(hatali)
        self.assertGreaterEqual(len(hatalar), 3)

    def test_gunluk_ekle_ve_oku(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            yol = Path(gecici) / "gunluk.csv"
            ps.gunluk_ekle(15, 24, "s-s", "Son hecelere dikkat", yol=yol)
            self.assertTrue(yol.exists())
            icerik = yol.read_text(encoding="utf-8")
            self.assertIn("24", icerik)
            self.assertIn("Son hecelere dikkat", icerik)

            with self.assertRaises(ValueError):
                ps.gunluk_ekle(15, 35, "s-s", "Geçersiz puan", yol=yol)


if __name__ == "__main__":
    unittest.main()
