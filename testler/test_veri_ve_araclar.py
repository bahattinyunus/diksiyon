"""Tüm veri setleri, metin analiz motoru, CLI yardımcıları ve veri_cek ayrıştırıcıları için testler."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "araclar"))

import pratik_sayaci as ps  # noqa: E402
import veri_cek as vc  # noqa: E402


class VeriVeAraclarTestleri(unittest.TestCase):
    def test_tum_veri_setleri_gecerli_ve_alt_sinirlari_sagliyor(self) -> None:
        sonuclar = ps.tum_verileri_denetle()
        for dosya, hatalar in sonuclar.items():
            self.assertEqual(hatalar, [], f"{dosya} doğrulama hataları: {hatalar}")

        tek = ps.json_yukle(ps.VERI_YOLU)["tekerlemeler"]
        soz = ps.json_yukle(ps.SOZLUK_YOLU)["kayitlar"]
        okm = ps.json_yukle(ps.OKUMA_YOLU)["metinler"]
        ant = ps.json_yukle(ps.ANTOLOJI_YOLU)["eserler"]
        egz = ps.json_yukle(ps.EGZERSIZ_YOLU)["egzersizler"]
        tst = ps.json_yukle(ps.TEST_YOLU)["sorular"]

        self.assertGreaterEqual(len(tek), 150)
        self.assertGreaterEqual(len(soz), 200)
        self.assertGreaterEqual(len(okm), 20)
        self.assertGreaterEqual(len(ant), 20)
        self.assertGreaterEqual(len(egz), 40)
        self.assertGreaterEqual(len(tst), 75)

        # Mevcut 52 ID korundu mu?
        idler = {k["id"] for k in tek}
        for beklenen in ("bpm-01", "ss-01", "yg-01", "l-02", "uzun-04"):
            self.assertIn(beklenen, idler)

        # Canlı TDK ve Wiktionary zenginleştirme kontrolü
        tdk_eslesen = sum(1 for k in soz if k.get("tdk_madde"))
        self.assertGreaterEqual(tdk_eslesen, 180)

    def test_hece_say_ve_ulamalari_bul(self) -> None:
        self.assertEqual(ps.hece_say("diksiyon"), 3)
        self.assertEqual(ps.hece_say("sürdürülebilirlik"), 7)
        self.assertEqual(ps.hece_say("kâğıt"), 2)

        ulamalar = ps.ulamalari_bul("Dün akşam evin önünde bekledik.")
        self.assertIn("Dün‿akşam", ulamalar)
        self.assertIn("akşam‿evin", ulamalar)
        self.assertIn("evin‿önünde", ulamalar)

        # Noktalama durağı ulamayı engeller
        durakli = ps.ulamalari_bul("Ahmet, okula erken ulaştı.")
        self.assertNotIn("Ahmet‿okula", durakli)
        self.assertIn("erken‿ulaştı", durakli)

    def test_metin_analiz_et(self) -> None:
        sozluk = ps.json_yukle(ps.SOZLUK_YOLU)["kayitlar"]
        ornek = "Rüzgârlı ve yağmurlu bir akşam alkolü ve protokolü kontrol eden eşofmanlı ekip Ankara'ya ulaştı."
        sonuc = ps.metin_analiz_et(ornek, sozluk_kayitlari=sozluk)
        self.assertGreater(sonuc["kelime_sayisi"], 8)
        self.assertGreater(sonuc["hece_sayisi"], sonuc["kelime_sayisi"])
        self.assertTrue(sonuc["yumusak_g_sozcukler"])
        self.assertTrue(sonuc["sapkali_sozcukler"])
        tuzak_sozcukler = {t["sozcuk"] for t in sonuc["telaffuz_tuzaklari"]}
        self.assertIn("alkolü", tuzak_sozcukler)
        self.assertIn("protokolü", tuzak_sozcukler)
        self.assertIn("Ankara", tuzak_sozcukler)

    def test_sozluk_ara_filtrele(self) -> None:
        sozluk = ps.json_yukle(ps.SOZLUK_YOLU)["kayitlar"]
        ince_l = ps.sozluk_ara_filtrele(sozluk, kategori="ince-l")
        self.assertGreaterEqual(len(ince_l), 40)
        self.assertTrue(all(k["kategori"] == "ince-l" for k in ince_l))

        alkol = ps.sozluk_ara_filtrele(sozluk, ara="alkol")
        self.assertTrue(alkol)
        self.assertEqual(alkol[0]["sozcuk"], "alkolü")

    def test_disa_aktar_ve_veri_paketi(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            hedef = Path(gecici) / "veri_paketi.js"
            ps.veri_paketi_disa_aktar(hedef)
            self.assertTrue(hedef.exists())
            icerik = hedef.read_text(encoding="utf-8")
            self.assertIn("window.DIKSIYON_VERI =", icerik)
            json_kismi = icerik.split("window.DIKSIYON_VERI = ", 1)[1].rstrip().rstrip(";")
            paket = json.loads(json_kismi)
            for anahtar in (
                "tekerlemeler",
                "telaffuz_sozlugu",
                "okuma_metinleri",
                "kamu_mali_antoloji",
                "egzersizler",
                "diksiyon_testi",
            ):
                self.assertTrue(paket.get(anahtar), f"Paket anahtarı boş: {anahtar}")

    def test_veri_cek_ayristiricilari(self) -> None:
        wikt = (
            "==English==\n{{IPA|en|/test/}}\n"
            "==Turkish==\n===Pronunciation===\n{{IPA|tr|/al.col/|[aɫ.coˈly]}}\n"
            "==Uzbek==\n{{IPA|uz|/alkol/}}\n"
        )
        self.assertEqual(vc.wiktionary_ipa_ayikla(wikt), "[aɫ.coˈly]")
        self.assertIsNone(vc.wiktionary_ipa_ayikla("==English==\n{{IPA|en|/test/}}"))

        wiki_ham = (
            "{{şablon|deneme}}\n<poem>\n:İlk dize güzel.\n:İkinci dize(-me,isim) açık.\n</poem>\n"
            "[[Kategori:Test]]"
        )
        temiz = vc.wikisource_temizle(wiki_ham)
        self.assertIn("İlk dize güzel.", temiz)
        self.assertNotIn("{{", temiz)
        self.assertNotIn("(-me,isim)", temiz)
        self.assertNotIn("Kategori:", temiz)

        self.assertTrue(vc.kural_tabanli_ipa("değil").startswith("["))
        self.assertIn("l", vc.kural_tabanli_ipa("alkol", ince_l=True))


if __name__ == "__main__":
    unittest.main()
