#!/usr/bin/env python3
"""Diksiyon çalışması için bağımlılıksız Python CLI ve metin analiz aracı (Python 3.10+)."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

KOK_DIZIN = Path(__file__).resolve().parent.parent
VERI_DIZIN = KOK_DIZIN / "veri"
VERI_YOLU = VERI_DIZIN / "tekerlemeler.json"
SOZLUK_YOLU = VERI_DIZIN / "telaffuz_sozlugu.json"
OKUMA_YOLU = VERI_DIZIN / "okuma_metinleri.json"
ANTOLOJI_YOLU = VERI_DIZIN / "kamu_mali_antoloji.json"
EGZERSIZ_YOLU = VERI_DIZIN / "egzersizler.json"
TEST_YOLU = VERI_DIZIN / "diksiyon_testi.json"
ISTATISTIK_YOLU = VERI_DIZIN / "istatistik.json"
PAKET_YOLU = KOK_DIZIN / "uygulama" / "veri_paketi.js"

GUNLUK_YOLU = KOK_DIZIN / "kayitlar" / "pratik_gunlugu.csv"
ORNEK_METIN_YOLU = KOK_DIZIN / "05-hitabet-ve-okuma" / "ornek.md"

ZORUNLU_ALANLAR = ("id", "grup", "tur", "zorluk", "metin", "odak", "yaygin_hata")
GECERLI_TURLER = {"geleneksel", "calisma-cumlesi"}
GECERLI_ZORLUKLAR = {"kolay", "orta", "ileri"}
GUNLUK_BASLIKLAR = ("tarih", "sure_dk", "puan_30", "grup", "not")

SOZLUK_ZORUNLU = ("id", "sozcuk", "kategori", "dogru_soyleyis", "ipa", "yaygin_hata", "kural", "ornek_cumle")
OKUMA_ZORUNLU = ("id", "baslik", "tur", "zorluk", "hedef_hiz", "kaynak", "odak", "metin", "isaretli_metin", "calisma_notu")
OKUMA_TURLERI = {"haber", "belgesel", "siir", "sunum", "diyalog", "ses-odakli"}
ANTOLOJI_ZORUNLU = ("id", "baslik", "yazar", "donem", "tur", "kaynak_url", "lisans", "kelime_sayisi", "hedef_hiz", "odak", "metin")
EGZERSIZ_ZORUNLU = ("id", "baslik", "kategori", "sure_sn", "zorluk", "hedef", "adimlar", "dikkat_notu")
TEST_ZORUNLU = ("id", "kategori", "soru", "secenekler", "dogru_indeks", "aciklama")

TURKCE_UNLULER = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")
TURKCE_UNSUZLER = set("bcçdfgğhjklmnprsştvyzBCÇDFGĞHJKLMNPRSŞTVYZ")


def _utf8_ayarla() -> None:
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except Exception:
                pass


def _turkce_kucuk(metin: str) -> str:
    return metin.replace("I", "ı").replace("İ", "i").lower()


def json_yukle(yol: Path) -> dict:
    if not yol.exists():
        print(f"Veri dosyası bulunamadı: {yol}", file=sys.stderr)
        sys.exit(1)
    try:
        with yol.open("r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except json.JSONDecodeError as hata:
        print(f"JSON biçim hatası ({yol}): {hata}", file=sys.stderr)
        sys.exit(1)


def veri_yukle(yol: Path = VERI_YOLU) -> dict:
    return json_yukle(yol)


def kayitlari_filtrele(
    kayitlar: list[dict],
    grup: str | None = None,
    tur: str | None = None,
    zorluk: str | None = None,
) -> list[dict]:
    sonuc = kayitlar
    if grup:
        sonuc = [k for k in sonuc if k.get("grup") == grup]
    if tur:
        sonuc = [k for k in sonuc if k.get("tur") == tur]
    if zorluk:
        sonuc = [k for k in sonuc if k.get("zorluk") == zorluk]
    return sonuc


def okuma_suresi_hesapla(metin: str, dk_kelime: int) -> tuple[int, int, int]:
    """(kelime_sayisi, dakika, saniye) döner."""
    if dk_kelime <= 0:
        raise ValueError("Okuma hızı sıfırdan büyük olmalıdır.")
    kelime_sayisi = len(metin.split())
    toplam_saniye = round((kelime_sayisi / dk_kelime) * 60)
    dakika, saniye = divmod(toplam_saniye, 60)
    return kelime_sayisi, dakika, saniye


def hece_say(sozcuk: str) -> int:
    """Türkçe ünlü sayısına göre hece sayısını döndürür."""
    return sum(1 for ch in sozcuk if ch in TURKCE_UNLULER)


def _temiz_sozcukler_ve_araliklar(metin: str) -> list[tuple[str, str]]:
    """Metindeki sözcükleri ve bir sonraki sözcükle aralarındaki karakterleri döner."""
    eslesmeler = list(re.finditer(r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû']+", metin))
    sonuc: list[tuple[str, str]] = []
    for i, m in enumerate(eslesmeler):
        aralik = metin[m.end() : eslesmeler[i + 1].start()] if i + 1 < len(eslesmeler) else ""
        sonuc.append((m.group(0), aralik))
    return sonuc


def ulamalari_bul(metin: str) -> list[str]:
    """Aralarında noktalama durağı olmayan ünsüz->ünlü ulama çiftlerini bulur."""
    ciftler: list[str] = []
    parcalar = _temiz_sozcukler_ve_araliklar(metin)
    durak_isaretleri = {",", ".", ";", ":", "!", "?", "/", "—", "–", "\n", ")", "("}
    for i in range(len(parcalar) - 1):
        s1, aralik = parcalar[i]
        s2, _ = parcalar[i + 1]
        if any(isaret in aralik for isaret in durak_isaretleri):
            continue
        t1 = s1.strip("'")
        t2 = s2.strip("'")
        if not t1 or not t2:
            continue
        if t1[-1] in TURKCE_UNSUZLER and t2[0] in TURKCE_UNLULER:
            ciftler.append(f"{t1}‿{t2}")
    return ciftler


def metin_analiz_et(metin: str, sozluk_kayitlari: list[dict] | None = None) -> dict:
    """Türkçe bir metni diksiyon, ritim, ulama ve telaffuz tuzakları açısından analiz eder."""
    parcalar = _temiz_sozcukler_ve_araliklar(metin)
    sozcukler = [s for s, _ in parcalar]
    kelime_sayisi = len(sozcukler)
    toplam_hece = sum(hece_say(s) for s in sozcukler)
    ort_hece = round(toplam_hece / kelime_sayisi, 2) if kelime_sayisi else 0.0

    uzun_sozcukler = list(
        dict.fromkeys(
            s.strip("'")
            for s in sozcukler
            if hece_say(s) >= 5 and len(s.strip("'")) >= 9
        )
    )
    yumusak_g = list(dict.fromkeys(s.strip("'") for s in sozcukler if "ğ" in _turkce_kucuk(s)))
    sapkali = list(dict.fromkeys(s.strip("'") for s in sozcukler if any(h in s.lower() for h in ("â", "î", "û"))))
    ulamalar = ulamalari_bul(metin)

    # Sözlük eşleştirmesi (telaffuz tuzakları)
    tuzaklar: list[dict] = []
    if sozluk_kayitlari:
        kucuk_tokenler = {_turkce_kucuk(s.split("'")[0]) for s in sozcukler}
        gorulen_sozcuk: set[str] = set()
        for k in sozluk_kayitlari:
            anahtar = _turkce_kucuk(k["sozcuk"].split("'")[0])
            sorgu = _turkce_kucuk(k.get("tdk_sorgu", ""))
            # Tam kelime eşleşmesi öncelikli; en az 4 harfli kısaltma/kök eşleşmesi
            eslesti = (
                anahtar in kucuk_tokenler
                or (len(sorgu) >= 4 and sorgu in kucuk_tokenler and k.get("kategori") != "yer-adi-vurgusu")
                or (k.get("kategori") == "yer-adi-vurgusu" and anahtar in kucuk_tokenler)
            )
            if eslesti and anahtar not in gorulen_sozcuk:
                gorulen_sozcuk.add(anahtar)
                tuzaklar.append(
                    {
                        "sozcuk": k["sozcuk"],
                        "kategori": k["kategori"],
                        "dogru_soyleyis": k["dogru_soyleyis"],
                        "yaygin_hata": k["yaygin_hata"],
                        "ipa": k.get("ipa", ""),
                    }
                )

    sureler = {}
    for hiz in (115, 130, 145):
        _, dk, sn = okuma_suresi_hesapla(metin, hiz) if kelime_sayisi else (0, 0, 0)
        sureler[str(hiz)] = f"{dk} dk {sn:02d} sn"

    return {
        "kelime_sayisi": kelime_sayisi,
        "hece_sayisi": toplam_hece,
        "ortalama_hece": ort_hece,
        "sureler": sureler,
        "uzun_sozcukler": uzun_sozcukler,
        "yumusak_g_sozcukler": yumusak_g,
        "sapkali_sozcukler": sapkali,
        "ulamalar": ulamalar,
        "telaffuz_tuzaklari": tuzaklar,
    }


def veriyi_denetle(veri: dict) -> list[str]:
    """Tekerleme veri seti şema ve tutarlılık hatalarını liste olarak döner."""
    kayitlar = veri.get("tekerlemeler")
    if not isinstance(kayitlar, list) or not kayitlar:
        return ["'tekerlemeler' boş olmayan bir liste olmalıdır."]

    hatalar: list[str] = []
    gorulen_idler: set[str] = set()

    for idx, kayit in enumerate(kayitlar):
        if not isinstance(kayit, dict):
            hatalar.append(f"Kayıt #{idx}: nesne (dict) olmalıdır.")
            continue
        for alan in ZORUNLU_ALANLAR:
            deger = kayit.get(alan)
            if not isinstance(deger, str) or not deger.strip():
                hatalar.append(
                    f"Kayıt #{idx} ({kayit.get('id', '?')}): '{alan}' boş veya eksik."
                )
        kayit_id = kayit.get("id")
        if isinstance(kayit_id, str):
            if kayit_id in gorulen_idler:
                hatalar.append(f"Yinelenen id: '{kayit_id}'")
            gorulen_idler.add(kayit_id)
        tur = kayit.get("tur")
        if isinstance(tur, str) and tur not in GECERLI_TURLER:
            hatalar.append(
                f"Kayıt '{kayit_id}': geçersiz tür '{tur}' (beklenen: {sorted(GECERLI_TURLER)})"
            )
        zorluk = kayit.get("zorluk")
        if isinstance(zorluk, str) and zorluk not in GECERLI_ZORLUKLAR:
            hatalar.append(
                f"Kayıt '{kayit_id}': geçersiz zorluk '{zorluk}' "
                f"(beklenen: {sorted(GECERLI_ZORLUKLAR)})"
            )
    return hatalar


def _liste_sema_denetle(
    etiket: str,
    kayitlar: object,
    zorunlu_str: tuple[str, ...],
    id_alani: str = "id",
) -> list[str]:
    if not isinstance(kayitlar, list) or not kayitlar:
        return [f"{etiket}: boş olmayan bir liste olmalıdır."]
    hatalar: list[str] = []
    gorulen: set[str] = set()
    for idx, kayit in enumerate(kayitlar):
        if not isinstance(kayit, dict):
            hatalar.append(f"{etiket} #{idx}: dict olmalıdır.")
            continue
        kid = kayit.get(id_alani)
        if isinstance(kid, str):
            if kid in gorulen:
                hatalar.append(f"{etiket}: yinelenen id '{kid}'")
            gorulen.add(kid)
        for alan in zorunlu_str:
            deger = kayit.get(alan)
            if not isinstance(deger, str) or not deger.strip():
                hatalar.append(f"{etiket} #{idx} ({kid}): '{alan}' boş veya eksik.")
    return hatalar


def tum_verileri_denetle(veri_dizini: Path = VERI_DIZIN) -> dict[str, list[str]]:
    """Tüm 6 yapılandırılmış JSON veri setinin şemasını doğrular."""
    sonuclar: dict[str, list[str]] = {}

    # 1. tekerlemeler.json
    tek_yol = veri_dizini / "tekerlemeler.json"
    sonuclar["tekerlemeler.json"] = (
        veriyi_denetle(json_yukle(tek_yol)) if tek_yol.exists() else ["Dosya bulunamadı."]
    )

    # 2. telaffuz_sozlugu.json
    soz_yol = veri_dizini / "telaffuz_sozlugu.json"
    if soz_yol.exists():
        v = json_yukle(soz_yol)
        sonuclar["telaffuz_sozlugu.json"] = _liste_sema_denetle(
            "telaffuz_sozlugu", v.get("kayitlar"), SOZLUK_ZORUNLU
        )
    else:
        sonuclar["telaffuz_sozlugu.json"] = ["Dosya bulunamadı."]

    # 3. okuma_metinleri.json
    okm_yol = veri_dizini / "okuma_metinleri.json"
    if okm_yol.exists():
        v = json_yukle(okm_yol)
        kayitlar = v.get("metinler")
        hatalar = _liste_sema_denetle(
            "okuma_metinleri",
            kayitlar,
            tuple(a for a in OKUMA_ZORUNLU if a != "hedef_hiz"),
        )
        if isinstance(kayitlar, list):
            for k in kayitlar:
                if not isinstance(k, dict):
                    continue
                if k.get("tur") not in OKUMA_TURLERI:
                    hatalar.append(f"okuma_metinleri ({k.get('id')}): geçersiz tur '{k.get('tur')}'")
                if k.get("zorluk") not in GECERLI_ZORLUKLAR:
                    hatalar.append(f"okuma_metinleri ({k.get('id')}): geçersiz zorluk '{k.get('zorluk')}'")
                if not isinstance(k.get("hedef_hiz"), int) or k["hedef_hiz"] <= 0:
                    hatalar.append(f"okuma_metinleri ({k.get('id')}): geçersiz hedef_hiz")
        sonuclar["okuma_metinleri.json"] = hatalar
    else:
        sonuclar["okuma_metinleri.json"] = ["Dosya bulunamadı."]

    # 4. kamu_mali_antoloji.json
    ant_yol = veri_dizini / "kamu_mali_antoloji.json"
    if ant_yol.exists():
        v = json_yukle(ant_yol)
        eserler = v.get("eserler")
        hatalar = _liste_sema_denetle(
            "kamu_mali_antoloji",
            eserler,
            tuple(a for a in ANTOLOJI_ZORUNLU if a not in ("kelime_sayisi", "hedef_hiz")),
        )
        if isinstance(eserler, list):
            for k in eserler:
                if not isinstance(k, dict):
                    continue
                if not isinstance(k.get("kelime_sayisi"), int) or k["kelime_sayisi"] <= 0:
                    hatalar.append(f"kamu_mali_antoloji ({k.get('id')}): geçersiz kelime_sayisi")
                if not isinstance(k.get("hedef_hiz"), int) or k["hedef_hiz"] <= 0:
                    hatalar.append(f"kamu_mali_antoloji ({k.get('id')}): geçersiz hedef_hiz")
        sonuclar["kamu_mali_antoloji.json"] = hatalar
    else:
        sonuclar["kamu_mali_antoloji.json"] = ["Dosya bulunamadı."]

    # 5. egzersizler.json
    egz_yol = veri_dizini / "egzersizler.json"
    if egz_yol.exists():
        v = json_yukle(egz_yol)
        egzersizler = v.get("egzersizler")
        hatalar = _liste_sema_denetle(
            "egzersizler",
            egzersizler,
            tuple(a for a in EGZERSIZ_ZORUNLU if a not in ("sure_sn", "adimlar")),
        )
        if isinstance(egzersizler, list):
            for k in egzersizler:
                if not isinstance(k, dict):
                    continue
                if not isinstance(k.get("sure_sn"), int) or k["sure_sn"] <= 0:
                    hatalar.append(f"egzersizler ({k.get('id')}): geçersiz sure_sn")
                if k.get("zorluk") not in GECERLI_ZORLUKLAR:
                    hatalar.append(f"egzersizler ({k.get('id')}): geçersiz zorluk")
                adimlar = k.get("adimlar")
                if not isinstance(adimlar, list) or len(adimlar) < 3:
                    hatalar.append(f"egzersizler ({k.get('id')}): en az 3 adım olmalıdır")
        sonuclar["egzersizler.json"] = hatalar
    else:
        sonuclar["egzersizler.json"] = ["Dosya bulunamadı."]

    # 6. diksiyon_testi.json
    tst_yol = veri_dizini / "diksiyon_testi.json"
    if tst_yol.exists():
        v = json_yukle(tst_yol)
        sorular = v.get("sorular")
        hatalar = _liste_sema_denetle(
            "diksiyon_testi",
            sorular,
            ("id", "kategori", "soru", "aciklama"),
        )
        if isinstance(sorular, list):
            for k in sorular:
                if not isinstance(k, dict):
                    continue
                sec = k.get("secenekler")
                if not isinstance(sec, list) or len(sec) != 4 or not all(isinstance(s, str) and s.strip() for s in sec):
                    hatalar.append(f"diksiyon_testi ({k.get('id')}): 4 dolu seçenek olmalıdır")
                di = k.get("dogru_indeks")
                if not isinstance(di, int) or not (0 <= di <= 3):
                    hatalar.append(f"diksiyon_testi ({k.get('id')}): dogru_indeks 0..3 olmalıdır")
        sonuclar["diksiyon_testi.json"] = hatalar
    else:
        sonuclar["diksiyon_testi.json"] = ["Dosya bulunamadı."]

    return sonuclar


def geri_sayim(etiket: str, saniye: int) -> None:
    for kalan in range(saniye, 0, -1):
        print(f"\r{etiket}: {kalan:2d} sn ", end="", flush=True)
        time.sleep(1)
    print(f"\r{etiket}: tamamlandı   ")


def nefes_dongusu(al: int, tut: int, ver: int, tur: int) -> None:
    if al <= 0 or tut < 0 or ver <= 0 or tur <= 0:
        print("Süreler pozitif tam sayı olmalı (--tut 0 olabilir).", file=sys.stderr)
        sys.exit(1)

    print(f"Diyafram nefesi: {al} al / {tut} tut / {ver} ver ({tur} tur)")
    print("Omuzları kaldırmadan burundan al, kontrollü 'sss' ile ver.\n")
    try:
        for i in range(1, tur + 1):
            print(f"--- Tur {i}/{tur} ---")
            geri_sayim("Nefes al ", al)
            if tut > 0:
                geri_sayim("Tut      ", tut)
            geri_sayim("Ver (sss)", ver)
    except KeyboardInterrupt:
        print("\nEgzersiz yarıda bırakıldı.")


def tekerleme_sec(
    grup: str | None, tur: str | None, zorluk: str | None, adet: int
) -> None:
    veri = veri_yukle()
    tum_kayitlar = veri.get("tekerlemeler", [])
    kayitlar = kayitlari_filtrele(tum_kayitlar, grup=grup, tur=tur, zorluk=zorluk)

    if not kayitlar:
        mevcut = sorted({k.get("grup", "") for k in tum_kayitlar if k.get("grup")})
        print(
            f"Eşleşen kayıt bulunamadı. Mevcut gruplar: {', '.join(mevcut)}",
            file=sys.stderr,
        )
        sys.exit(1)

    secilenler = random.sample(kayitlar, k=min(max(adet, 1), len(kayitlar)))
    for i, kayit in enumerate(secilenler, 1):
        print(
            f"\n[{i}] ({kayit['id']}) Grup: {kayit['grup']} | "
            f"Tür: {kayit['tur']} | Zorluk: {kayit['zorluk']}"
        )
        print(f"Metin: {kayit['metin']}")
        print(f"Odak : {kayit['odak']}")
        print(f"Not  : {kayit['yaygin_hata']}")


def gruplari_listele() -> None:
    veri = veri_yukle()
    kayitlar = veri.get("tekerlemeler", [])
    sayac = Counter(k.get("grup", "belirsiz") for k in kayitlar)
    zorluk_sayac = Counter(k.get("zorluk", "belirsiz") for k in kayitlar)
    print(f"Toplam {len(kayitlar)} kayıt, {len(sayac)} ses grubu:\n")
    for grup, sayi in sorted(sayac.items()):
        print(f"  - {grup:<14} ({sayi} kayıt)")
    print(
        "\nZorluk dağılımı: "
        + ", ".join(f"{z}={zorluk_sayac.get(z, 0)}" for z in ("kolay", "orta", "ileri"))
    )


def sozluk_ara_filtrele(
    kayitlar: list[dict],
    ara: str | None = None,
    kategori: str | None = None,
) -> list[dict]:
    sonuc = kayitlar
    if kategori:
        sonuc = [k for k in sonuc if k.get("kategori") == kategori]
    if ara:
        terim = _turkce_kucuk(ara.strip())
        sonuc = [
            k
            for k in sonuc
            if terim in _turkce_kucuk(k.get("sozcuk", ""))
            or terim in _turkce_kucuk(k.get("dogru_soyleyis", ""))
            or terim in _turkce_kucuk(k.get("yaygin_hata", ""))
            or terim in _turkce_kucuk(k.get("kural", ""))
            or terim in _turkce_kucuk(k.get("tdk_anlam", ""))
        ]
    return sonuc


def sozluk_komut(
    ara: str | None, kategori: str | None, adet: int, rastgele: bool
) -> None:
    veri = json_yukle(SOZLUK_YOLU)
    kayitlar = sozluk_ara_filtrele(veri.get("kayitlar", []), ara=ara, kategori=kategori)
    if not kayitlar:
        kategoriler = sorted({k.get("kategori", "") for k in veri.get("kayitlar", [])})
        print(
            f"Sözlükte eşleşen kayıt bulunamadı. Kategoriler: {', '.join(kategoriler)}",
            file=sys.stderr,
        )
        sys.exit(1)

    secilen = (
        random.sample(kayitlar, k=min(max(adet, 1), len(kayitlar)))
        if rastgele
        else kayitlar[: max(adet, 1)]
    )
    print(f"Telaffuz Sözlüğü — {len(kayitlar)} eşleşmeden {len(secilen)} kayıt gösteriliyor:")
    for k in secilen:
        print(f"\n• {k['sozcuk']} ({k['kategori']}) {k.get('ipa', '')}")
        print(f"  Doğru söyleyiş : {k['dogru_soyleyis']}")
        print(f"  Yaygın hata    : {k['yaygin_hata']}")
        print(f"  Kural          : {k['kural']}")
        if k.get("tdk_madde"):
            ek = f" | ek: -{k['tdk_taki']}" if k.get("tdk_taki") else ""
            tlf = f" | TDK telaffuz: {k['tdk_telaffuz']}" if k.get("tdk_telaffuz") else ""
            lsn = f" | köken: {k['tdk_lisan']}" if k.get("tdk_lisan") else ""
            print(f"  TDK            : {k['tdk_madde']}{ek}{tlf}{lsn}")
        if k.get("tdk_anlam"):
            print(f"  Anlam          : {k['tdk_anlam']}")
        print(f"  Örnek          : {k['ornek_cumle']}")


def egzersiz_komut(kategori: str | None, zorluk: str | None, adet: int) -> None:
    veri = json_yukle(EGZERSIZ_YOLU)
    kayitlar = veri.get("egzersizler", [])
    if kategori:
        kayitlar = [k for k in kayitlar if k.get("kategori") == kategori]
    if zorluk:
        kayitlar = [k for k in kayitlar if k.get("zorluk") == zorluk]
    if not kayitlar:
        print("Eşleşen egzersiz bulunamadı.", file=sys.stderr)
        sys.exit(1)

    secilen = random.sample(kayitlar, k=min(max(adet, 1), len(kayitlar)))
    for i, k in enumerate(secilen, 1):
        print(
            f"\n[{i}] {k['baslik']} ({k['id']}) | {k['kategori']} | "
            f"{k['zorluk']} | {k['sure_sn']} sn"
        )
        print(f"Hedef: {k['hedef']}")
        for j, adim in enumerate(k["adimlar"], 1):
            print(f"  {j}. {adim}")
        print(f"Dikkat: {k['dikkat_notu']}")


def metin_komut(
    tur: str | None, zorluk: str | None, isaretli: bool, antoloji: bool, adet: int
) -> None:
    if antoloji:
        veri = json_yukle(ANTOLOJI_YOLU)
        liste = veri.get("eserler", [])
        if tur:
            liste = [k for k in liste if k.get("tur") == tur]
        if not liste:
            print("Eşleşen kamu malı eser bulunamadı.", file=sys.stderr)
            sys.exit(1)
        for k in random.sample(liste, k=min(max(adet, 1), len(liste))):
            _, dk, sn = okuma_suresi_hesapla(k["metin"], k["hedef_hiz"])
            print(f"\n=== {k['baslik']} — {k['yazar']} ({k['donem']}) ===")
            print(f"Tür: {k['tur']} | Kelime: {k['kelime_sayisi']} | Hedef: {k['hedef_hiz']} k/dk (~{dk} dk {sn:02d} sn)")
            print(f"Odak: {k['odak']}")
            print(f"Kaynak: {k['kaynak_url']}\n")
            print(k["metin"])
        return

    veri = json_yukle(OKUMA_YOLU)
    liste = veri.get("metinler", [])
    if tur:
        liste = [k for k in liste if k.get("tur") == tur]
    if zorluk:
        liste = [k for k in liste if k.get("zorluk") == zorluk]
    if not liste:
        print("Eşleşen okuma metni bulunamadı.", file=sys.stderr)
        sys.exit(1)
    for k in random.sample(liste, k=min(max(adet, 1), len(liste))):
        govde = k["isaretli_metin"] if isaretli else k["metin"]
        kelime, dk, sn = okuma_suresi_hesapla(k["metin"], k["hedef_hiz"])
        print(f"\n=== {k['baslik']} ({k['id']}) ===")
        print(f"Tür: {k['tur']} | Zorluk: {k['zorluk']} | Kelime: {kelime} | Hedef: {k['hedef_hiz']} k/dk (~{dk} dk {sn:02d} sn)")
        print(f"Odak: {k['odak']}\n")
        print(govde)
        print(f"\nNot: {k['calisma_notu']}")


def sinav_komut(kategori: str | None, adet: int, onizleme: bool) -> None:
    veri = json_yukle(TEST_YOLU)
    sorular = veri.get("sorular", [])
    if kategori:
        sorular = [s for s in sorular if s.get("kategori") == kategori]
    if not sorular:
        kategoriler = sorted({s.get("kategori", "") for s in veri.get("sorular", [])})
        print(f"Eşleşen soru bulunamadı. Kategoriler: {', '.join(kategoriler)}", file=sys.stderr)
        sys.exit(1)

    secilen = random.sample(sorular, k=min(max(adet, 1), len(sorular)))
    harfler = ("A", "B", "C", "D")

    if onizleme or not sys.stdin.isatty():
        print(f"Diksiyon Sınavı Önizleme ({len(secilen)} soru):")
        for i, s in enumerate(secilen, 1):
            print(f"\n[{i}] ({s['kategori']}) {s['soru']}")
            for h, sec in zip(harfler, s["secenekler"]):
                print(f"  {h}) {sec}")
            print(f"  Doğru cevap: {harfler[s['dogru_indeks']]} — {s['aciklama']}")
        return

    dogru = 0
    for i, s in enumerate(secilen, 1):
        print(f"\n[{i}/{len(secilen)}] ({s['kategori']}) {s['soru']}")
        for h, sec in zip(harfler, s["secenekler"]):
            print(f"  {h}) {sec}")
        while True:
            yanit = input("Yanıtınız (A/B/C/D, çıkış için q): ").strip().upper()
            if yanit == "Q":
                print(f"\nSınav sonlandırıldı. Skor: {dogru}/{i - 1}")
                return
            if yanit in harfler:
                break
            print("Lütfen A, B, C veya D girin.")
        secim_idx = harfler.index(yanit)
        if secim_idx == s["dogru_indeks"]:
            dogru += 1
            print(f"✓ Doğru! {s['aciklama']}")
        else:
            print(f"✗ Yanlış. Doğru yanıt: {harfler[s['dogru_indeks']]} — {s['aciklama']}")
    print(f"\n=== Sınav Sonucu: {dogru}/{len(secilen)} (%{round(100 * dogru / len(secilen))}) ===")


def analiz_komut(dosya: Path | None, metin: str | None) -> None:
    if metin:
        icerik = metin
        etiket = "Doğrudan metin"
    elif dosya:
        if not dosya.exists():
            print(f"Dosya bulunamadı: {dosya}", file=sys.stderr)
            sys.exit(1)
        icerik = dosya.read_text(encoding="utf-8")
        etiket = str(dosya)
    else:
        print("Bir dosya yolu veya --metin parametresi verin.", file=sys.stderr)
        sys.exit(1)

    sozluk_kayitlari = json_yukle(SOZLUK_YOLU).get("kayitlar", []) if SOZLUK_YOLU.exists() else []
    sonuc = metin_analiz_et(icerik, sozluk_kayitlari=sozluk_kayitlari)

    print(f"=== Diksiyon Metin Analizi: {etiket} ===")
    print(f"Kelime sayısı     : {sonuc['kelime_sayisi']}")
    print(f"Hece sayısı       : {sonuc['hece_sayisi']} (ort. {sonuc['ortalama_hece']} hece/kelime)")
    print(
        f"Hedef süreler     : 115 k/dk -> {sonuc['sureler']['115']} | "
        f"130 k/dk -> {sonuc['sureler']['130']} | 145 k/dk -> {sonuc['sureler']['145']}"
    )
    if sonuc["uzun_sozcukler"]:
        print(f"Uzun sözcükler (5+ hece): {', '.join(sonuc['uzun_sozcukler'][:15])}")
    if sonuc["ulamalar"]:
        print(f"Olası ulama ({len(sonuc['ulamalar'])}): {', '.join(sonuc['ulamalar'][:15])}")
    if sonuc["yumusak_g_sozcukler"]:
        print(f"Yumuşak 'ğ' içeren ({len(sonuc['yumusak_g_sozcukler'])}): {', '.join(sonuc['yumusak_g_sozcukler'][:15])}")
    if sonuc["sapkali_sozcukler"]:
        print(f"Düzeltme işaretli (^) ({len(sonuc['sapkali_sozcukler'])}): {', '.join(sonuc['sapkali_sozcukler'][:15])}")
    if sonuc["telaffuz_tuzaklari"]:
        print(f"\nTelaffuz dikkat noktaları ({len(sonuc['telaffuz_tuzaklari'])}):")
        for t in sonuc["telaffuz_tuzaklari"][:12]:
            ipa = f" {t['ipa']}" if t.get("ipa") else ""
            print(f"  - {t['sozcuk']}{ipa}: {t['dogru_soyleyis']} (yaygın hata: {t['yaygin_hata']})")


def istatistik_komut() -> None:
    veri_tanimlari = [
        ("tekerlemeler.json", "tekerlemeler", "grup"),
        ("telaffuz_sozlugu.json", "kayitlar", "kategori"),
        ("okuma_metinleri.json", "metinler", "tur"),
        ("kamu_mali_antoloji.json", "eserler", "tur"),
        ("egzersizler.json", "egzersizler", "kategori"),
        ("diksiyon_testi.json", "sorular", "kategori"),
    ]
    toplam = 0
    print("=== diksiyon Veri Seti İstatistikleri ===\n")
    for dosya_adi, anahtar, kat_alani in veri_tanimlari:
        yol = VERI_DIZIN / dosya_adi
        if not yol.exists():
            print(f"  - {dosya_adi:<26} : (yok)")
            continue
        veri = json_yukle(yol)
        liste = veri.get(anahtar, [])
        toplam += len(liste)
        dagilim = Counter(k.get(kat_alani, "?") for k in liste)
        ozet = ", ".join(f"{k}:{v}" for k, v in sorted(dagilim.items()))
        print(f"  - {dosya_adi:<26} : {len(liste):>3} kayıt (sürüm {veri.get('surum', '?')})")
        print(f"      {ozet}")
    print(f"\nTOPLAM KAYIT: {toplam}")


def veri_paketi_disa_aktar(hedef: Path = PAKET_YOLU) -> Path:
    """Tüm 6 veri setini ve istatistiği çevrimdışı web stüdyosu için JS dosyasına paketler."""
    paket = {
        "uretim_tarihi": dt.date.today().isoformat(),
        "tekerlemeler": json_yukle(VERI_YOLU).get("tekerlemeler", []),
        "telaffuz_sozlugu": json_yukle(SOZLUK_YOLU).get("kayitlar", []) if SOZLUK_YOLU.exists() else [],
        "okuma_metinleri": json_yukle(OKUMA_YOLU).get("metinler", []) if OKUMA_YOLU.exists() else [],
        "kamu_mali_antoloji": json_yukle(ANTOLOJI_YOLU).get("eserler", []) if ANTOLOJI_YOLU.exists() else [],
        "egzersizler": json_yukle(EGZERSIZ_YOLU).get("egzersizler", []) if EGZERSIZ_YOLU.exists() else [],
        "diksiyon_testi": json_yukle(TEST_YOLU).get("sorular", []) if TEST_YOLU.exists() else [],
        "istatistik": json_yukle(ISTATISTIK_YOLU) if ISTATISTIK_YOLU.exists() else {},
    }
    hedef.parent.mkdir(parents=True, exist_ok=True)
    icerik = (
        "// Otomatik üretildi: python araclar/pratik_sayaci.py disa-aktar\n"
        "window.DIKSIYON_VERI = "
        + json.dumps(paket, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    hedef.write_text(icerik, encoding="utf-8")
    return hedef


def sure_hesapla_komut(dosya_yolu: Path, dk_kelime: int) -> None:
    if dk_kelime <= 0:
        print("Okuma hızı (--hiz) sıfırdan büyük olmalıdır.", file=sys.stderr)
        sys.exit(1)
    if not dosya_yolu.exists():
        print(f"Dosya bulunamadı: {dosya_yolu}", file=sys.stderr)
        sys.exit(1)

    metin = dosya_yolu.read_text(encoding="utf-8")
    kelime_sayisi, dakika, saniye = okuma_suresi_hesapla(metin, dk_kelime)
    print(f"Dosya         : {dosya_yolu}")
    print(f"Kelime sayısı : {kelime_sayisi}")
    print(f"Hedef tempo   : {dk_kelime} kelime/dk")
    print(f"Tahmini süre  : {dakika} dk {saniye:02d} sn")


def metronom_calistir(bpm: int, sure: int) -> None:
    if bpm < 60 or bpm > 220:
        print("BPM değeri 60–220 aralığında olmalıdır.", file=sys.stderr)
        sys.exit(1)
    if sure <= 0:
        print("Süre pozitif tam sayı olmalıdır.", file=sys.stderr)
        sys.exit(1)

    aralik = 60.0 / bpm
    toplam_vurus = max(1, round(sure / aralik))
    print(f"Konuşma ritim metronomu: {bpm} vuruş/dk | Süre: {sure} sn ({toplam_vurus} vuruş)")
    print("Durdurmak için Ctrl+C.\n")
    try:
        for i in range(1, toplam_vurus + 1):
            isaret = "●" if (i - 1) % 4 == 0 else "○"
            cubuk = ("● " if (i - 1) % 4 == j else "○ " for j in range(4))
            print(f"\r[{''.join(cubuk).strip()}] {isaret} vuruş {i:3d}/{toplam_vurus}", end="", flush=True)
            time.sleep(aralik)
        print("\nMetronom tamamlandı.")
    except KeyboardInterrupt:
        print("\nMetronom durduruldu.")


def gunluk_ekle(
    sure_dk: int,
    puan: int | None,
    grup: str,
    not_metni: str,
    yol: Path = GUNLUK_YOLU,
) -> Path:
    if sure_dk <= 0:
        raise ValueError("Süre pozitif olmalıdır.")
    if puan is not None and not (6 <= puan <= 30):
        raise ValueError("Rubrik puanı 6 ile 30 arasında olmalıdır.")

    yol.parent.mkdir(parents=True, exist_ok=True)
    yeni_dosya = not yol.exists()
    with yol.open("a", encoding="utf-8", newline="") as dosya:
        yazici = csv.DictWriter(dosya, fieldnames=GUNLUK_BASLIKLAR)
        if yeni_dosya:
            yazici.writeheader()
        yazici.writerow(
            {
                "tarih": dt.date.today().isoformat(),
                "sure_dk": sure_dk,
                "puan_30": "" if puan is None else puan,
                "grup": grup,
                "not": not_metni.strip(),
            }
        )
    return yol


def gunluk_ozet(yol: Path = GUNLUK_YOLU) -> None:
    if not yol.exists():
        print(f"Henüz pratik günlüğü kaydı yok ({yol}).")
        print('İlk kaydı eklemek için: python araclar/pratik_sayaci.py gunluk --sure 15 --not "İlk çalışma"')
        return

    with yol.open("r", encoding="utf-8", newline="") as dosya:
        satirlar = list(csv.DictReader(dosya))

    if not satirlar:
        print("Günlük dosyası boş.")
        return

    toplam_dk = sum(int(s["sure_dk"]) for s in satirlar if s.get("sure_dk", "").isdigit())
    puanlar = [int(s["puan_30"]) for s in satirlar if s.get("puan_30", "").isdigit()]
    print(f"Pratik Günlüğü Özeti ({yol}):")
    print(f"  Toplam oturum : {len(satirlar)}")
    print(f"  Toplam süre   : {toplam_dk} dk")
    if puanlar:
        print(f"  Son rubrik    : {puanlar[-1]}/30 (ortalama: {sum(puanlar)/len(puanlar):.1f}/30)")
    print("\nSon 5 kayıt:")
    for s in satirlar[-5:]:
        puan_str = f"{s['puan_30']}/30" if s.get("puan_30") else "-"
        print(f"  {s['tarih']} | {s['sure_dk']:>2} dk | puan: {puan_str:<5} | {s['grup'] or '-'} | {s['not']}")


def oturum_rehberi(grup: str | None, zorluk: str | None, hizli: bool) -> None:
    print("=== 15 Dakikalık Rehberli Diksiyon Oturumu ===\n")
    if not hizli:
        print("1) Diyafram Nefesi (3 tur, 4-2-8):")
        nefes_dongusu(al=4, tut=2, ver=8, tur=3)
    else:
        print("1) Diyafram Nefesi: Hızlı modda atlandı (önerilen: 4 al / 2 tut / 8 ver, 5 tur).")

    print("\n2) 2 Dakikalık Isınma Kontrol Listesi:")
    print("   - Esne ve yumuşak 'haaa' iç çekişi")
    print("   - Dudak titretme ('brrrr') ve 'mmm' mırıldanma")
    print("   - 'i-u' dudak geçişi + 'pa-ta-ka / ba-da-ga'")

    print("\n3) Günün Tekerlemeleri (3 geçiş kuralı: yavaş -> doğal -> kayıt):")
    tekerleme_sec(grup=grup, tur=None, zorluk=zorluk, adet=3)

    if ORNEK_METIN_YOLU.exists():
        print("\n4) Sesli Okuma Hedefi:")
        sure_hesapla_komut(ORNEK_METIN_YOLU, 130)

    print("\n5) Kapanış: Kaydını dinle ve tek düzeltme notunu günlüğe ekle:")
    print('   python araclar/pratik_sayaci.py gunluk --sure 15 --not "Tek düzeltme notun"')


def veriyi_dogrula_komut() -> None:
    sonuclar = tum_verileri_denetle()
    hata_var = False
    for dosya_adi, hatalar in sonuclar.items():
        if hatalar:
            hata_var = True
            print(f"[HATA] {dosya_adi}:", file=sys.stderr)
            for h in hatalar:
                print(f"  - {h}", file=sys.stderr)
        else:
            print(f"[OK]   {dosya_adi}")
    if hata_var:
        sys.exit(1)

    tek_veri = veri_yukle()
    kayitlar = tek_veri["tekerlemeler"]
    gruplar = sorted({k["grup"] for k in kayitlar})
    print(
        f"\nDoğrulama başarılı: 6 veri seti geçerli "
        f"(tekerlemeler: {len(kayitlar)} kayıt, {len(gruplar)} grup, sürüm {tek_veri.get('surum', '?')})."
    )


def main() -> None:
    _utf8_ayarla()
    parser = argparse.ArgumentParser(description="Diksiyon pratik ve analiz yardımcısı")
    alt = parser.add_subparsers(dest="komut", required=True)

    p_nefes = alt.add_parser("nefes", help="Zamanlı diyafram nefesi döngüsü")
    p_nefes.add_argument("--al", type=int, default=4, help="Nefes alma süresi (sn)")
    p_nefes.add_argument("--tut", type=int, default=4, help="Tutma süresi (sn, 0 olabilir)")
    p_nefes.add_argument("--ver", type=int, default=8, help="Verme süresi (sn)")
    p_nefes.add_argument("--tur", type=int, default=5, help="Tur sayısı")

    p_tek = alt.add_parser("tekerleme", help="Rastgele tekerleme getir")
    p_tek.add_argument("--grup", type=str, default=None, help="Ses grubu filtresi (ör. s-s)")
    p_tek.add_argument("--tur", type=str, default=None, choices=sorted(GECERLI_TURLER), help="Kayıt türü filtresi")
    p_tek.add_argument("--zorluk", type=str, default=None, choices=("kolay", "orta", "ileri"), help="Zorluk seviyesi filtresi")
    p_tek.add_argument("--adet", type=int, default=3, help="Seçilecek kayıt sayısı")

    alt.add_parser("gruplar", help="Mevcut ses gruplarını ve kayıt sayılarını listele")

    p_okuma = alt.add_parser("okuma", help="Metin için hedef okuma süresi hesapla")
    p_okuma.add_argument("dosya", type=Path, help="Okunacak metin dosyası")
    p_okuma.add_argument("--hiz", type=int, default=130, help="Dakikada kelime sayısı")

    p_met = alt.add_parser("metronom", help="Konuşma ritmi için görsel metronom")
    p_met.add_argument("--bpm", type=int, default=130, help="Dakikada vuruş sayısı (60–220)")
    p_met.add_argument("--sure", type=int, default=30, help="Toplam süre (sn)")

    p_gun = alt.add_parser("gunluk", help="Günlük çalışma kaydı ekle veya özet görüntüle")
    p_gun.add_argument("--ozet", action="store_true", help="Kayıt özetini göster")
    p_gun.add_argument("--sure", type=int, default=15, help="Çalışma süresi (dk)")
    p_gun.add_argument("--puan", type=int, default=None, help="Rubrik puanı (6–30)")
    p_gun.add_argument("--grup", type=str, default="genel", help="Çalışılan ses grubu")
    p_gun.add_argument("--not", dest="not_metni", type=str, default="", help="Tek düzeltme notu")

    p_oturum = alt.add_parser("oturum", help="Rehberli 15 dakikalık günlük çalışma akışı")
    p_oturum.add_argument("--grup", type=str, default=None, help="Odaklanılacak ses grubu")
    p_oturum.add_argument("--zorluk", type=str, default=None, choices=("kolay", "orta", "ileri"), help="Tekerleme zorluk filtresi")
    p_oturum.add_argument("--hizli", action="store_true", help="Nefes geri sayımını atla")

    p_soz = alt.add_parser("sozluk", help="TDK doğrulamalı telaffuz sözlüğünde ara")
    p_soz.add_argument("--ara", type=str, default=None, help="Arama terimi")
    p_soz.add_argument("--kategori", type=str, default=None, help="Kategori filtresi")
    p_soz.add_argument("--adet", type=int, default=5, help="Gösterilecek kayıt sayısı")
    p_soz.add_argument("--rastgele", action="store_true", help="Rastgele seçim yap")

    p_egz = alt.add_parser("egzersiz", help="Yapılandırılmış diksiyon egzersizi getir")
    p_egz.add_argument("--kategori", type=str, default=None, help="Kategori filtresi")
    p_egz.add_argument("--zorluk", type=str, default=None, choices=("kolay", "orta", "ileri"), help="Zorluk filtresi")
    p_egz.add_argument("--adet", type=int, default=2, help="Gösterilecek egzersiz sayısı")

    p_mtn = alt.add_parser("metin", help="Okuma metni veya kamu malı antoloji eseri getir")
    p_mtn.add_argument("--tur", type=str, default=None, help="Metin türü")
    p_mtn.add_argument("--zorluk", type=str, default=None, choices=("kolay", "orta", "ileri"), help="Zorluk filtresi")
    p_mtn.add_argument("--isaretli", action="store_true", help="Durak ve vurgu işaretli sürümü göster")
    p_mtn.add_argument("--antoloji", action="store_true", help="Vikikaynak kamu malı antolojisinden seç")
    p_mtn.add_argument("--adet", type=int, default=1, help="Gösterilecek metin sayısı")

    p_snv = alt.add_parser("sinav", help="Çoktan seçmeli diksiyon sınavı")
    p_snv.add_argument("--kategori", type=str, default=None, help="Kategori filtresi")
    p_snv.add_argument("--adet", type=int, default=5, help="Soru sayısı")
    p_snv.add_argument("--onizleme", action="store_true", help="Soruları yanıtlarıyla listele")

    p_anl = alt.add_parser("analiz", help="Türkçe metni diksiyon, ulama ve telaffuz tuzakları için analiz et")
    p_anl.add_argument("dosya", nargs="?", type=Path, default=None, help="Analiz edilecek metin dosyası")
    p_anl.add_argument("--metin", type=str, default=None, help="Doğrudan analiz edilecek metin")

    alt.add_parser("istatistik", help="Tüm veri setlerinin kayıt istatistiklerini göster")

    p_exp = alt.add_parser("disa-aktar", help="Veri setlerini uygulama/veri_paketi.js dosyasına paketle")
    p_exp.add_argument("--hedef", type=Path, default=PAKET_YOLU, help="Çıktı JS dosyası yolu")

    alt.add_parser("dogrula", help="veri/ altındaki tüm JSON veri setlerini doğrula")

    args = parser.parse_args()
    if args.komut == "nefes":
        nefes_dongusu(args.al, args.tut, args.ver, args.tur)
    elif args.komut == "tekerleme":
        tekerleme_sec(args.grup, args.tur, args.zorluk, args.adet)
    elif args.komut == "gruplar":
        gruplari_listele()
    elif args.komut == "okuma":
        sure_hesapla_komut(args.dosya, args.hiz)
    elif args.komut == "metronom":
        metronom_calistir(args.bpm, args.sure)
    elif args.komut == "gunluk":
        if args.ozet:
            gunluk_ozet()
        else:
            try:
                yol = gunluk_ekle(args.sure, args.puan, args.grup, args.not_metni)
            except ValueError as hata:
                print(f"Hata: {hata}", file=sys.stderr)
                sys.exit(1)
            print(f"Çalışma kaydedildi: {yol}")
    elif args.komut == "oturum":
        oturum_rehberi(args.grup, args.zorluk, args.hizli)
    elif args.komut == "sozluk":
        sozluk_komut(args.ara, args.kategori, args.adet, args.rastgele)
    elif args.komut == "egzersiz":
        egzersiz_komut(args.kategori, args.zorluk, args.adet)
    elif args.komut == "metin":
        metin_komut(args.tur, args.zorluk, args.isaretli, args.antoloji, args.adet)
    elif args.komut == "sinav":
        sinav_komut(args.kategori, args.adet, args.onizleme)
    elif args.komut == "analiz":
        analiz_komut(args.dosya, args.metin)
    elif args.komut == "istatistik":
        istatistik_komut()
    elif args.komut == "disa-aktar":
        hedef = veri_paketi_disa_aktar(args.hedef)
        boyut_kb = hedef.stat().st_size / 1024
        print(f"Veri paketi oluşturuldu: {hedef} ({boyut_kb:.1f} KB)")
    elif args.komut == "dogrula":
        veriyi_dogrula_komut()


if __name__ == "__main__":
    main()
