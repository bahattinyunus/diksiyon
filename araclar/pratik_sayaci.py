#!/usr/bin/env python3
"""Diksiyon çalışması için bağımlılıksız Python CLI aracı (Python 3.10+)."""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
from collections import Counter
from pathlib import Path

VERI_YOLU = Path(__file__).resolve().parent.parent / "veri" / "tekerlemeler.json"
ZORUNLU_ALANLAR = ("id", "grup", "tur", "metin", "odak", "yaygin_hata")
GECERLI_TURLER = {"geleneksel", "calisma-cumlesi"}


def _utf8_ayarla() -> None:
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except Exception:
                pass


def _veri_yukle() -> dict:
    if not VERI_YOLU.exists():
        print(f"Veri dosyası bulunamadı: {VERI_YOLU}", file=sys.stderr)
        sys.exit(1)

    try:
        with VERI_YOLU.open("r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except json.JSONDecodeError as hata:
        print(f"JSON biçim hatası ({VERI_YOLU}): {hata}", file=sys.stderr)
        sys.exit(1)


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


def tekerleme_sec(grup: str | None, tur: str | None, adet: int) -> None:
    veri = _veri_yukle()
    tum_kayitlar = veri.get("tekerlemeler", [])
    kayitlar = tum_kayitlar

    if grup:
        kayitlar = [k for k in kayitlar if k.get("grup") == grup]
    if tur:
        kayitlar = [k for k in kayitlar if k.get("tur") == tur]

    if not kayitlar:
        mevcut = sorted({k.get("grup", "") for k in tum_kayitlar if k.get("grup")})
        print(
            f"Eşleşen kayıt bulunamadı. Mevcut gruplar: {', '.join(mevcut)}",
            file=sys.stderr,
        )
        sys.exit(1)

    secilenler = random.sample(kayitlar, k=min(max(adet, 1), len(kayitlar)))
    for i, kayit in enumerate(secilenler, 1):
        print(f"\n[{i}] ({kayit['id']}) Grup: {kayit['grup']} | Tür: {kayit['tur']}")
        print(f"Metin: {kayit['metin']}")
        print(f"Odak : {kayit['odak']}")
        print(f"Not  : {kayit['yaygin_hata']}")


def gruplari_listele() -> None:
    veri = _veri_yukle()
    kayitlar = veri.get("tekerlemeler", [])
    sayac = Counter(k.get("grup", "belirsiz") for k in kayitlar)
    print(f"Toplam {len(kayitlar)} kayıt, {len(sayac)} ses grubu:\n")
    for grup, sayi in sorted(sayac.items()):
        print(f"  - {grup:<12} ({sayi} kayıt)")


def sure_hesapla(dosya_yolu: Path, dk_kelime: int) -> None:
    if dk_kelime <= 0:
        print("Okuma hızı (--hiz) sıfırdan büyük olmalıdır.", file=sys.stderr)
        sys.exit(1)
    if not dosya_yolu.exists():
        print(f"Dosya bulunamadı: {dosya_yolu}", file=sys.stderr)
        sys.exit(1)

    metin = dosya_yolu.read_text(encoding="utf-8")
    kelime_sayisi = len(metin.split())
    toplam_saniye = round((kelime_sayisi / dk_kelime) * 60)
    dakika, saniye = divmod(toplam_saniye, 60)
    print(f"Dosya         : {dosya_yolu}")
    print(f"Kelime sayısı : {kelime_sayisi}")
    print(f"Hedef tempo   : {dk_kelime} kelime/dk")
    print(f"Tahmini süre  : {dakika} dk {saniye:02d} sn")


def veriyi_dogrula() -> None:
    veri = _veri_yukle()
    kayitlar = veri.get("tekerlemeler")
    if not isinstance(kayitlar, list) or not kayitlar:
        print("Hata: 'tekerlemeler' boş olmayan bir liste olmalıdır.", file=sys.stderr)
        sys.exit(1)

    hatalar: list[str] = []
    gorulen_idler: set[str] = set()

    for idx, kayit in enumerate(kayitlar):
        if not isinstance(kayit, dict):
            hatalar.append(f"Kayıt #{idx}: nesne (dict) olmalıdır.")
            continue
        for alan in ZORUNLU_ALANLAR:
            deger = kayit.get(alan)
            if not isinstance(deger, str) or not deger.strip():
                hatalar.append(f"Kayıt #{idx} ({kayit.get('id', '?')}): '{alan}' boş veya eksik.")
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

    if hatalar:
        print("Doğrulama başarısız:", file=sys.stderr)
        for hata in hatalar:
            print(f"  - {hata}", file=sys.stderr)
        sys.exit(1)

    gruplar = sorted({k["grup"] for k in kayitlar})
    print(
        f"Doğrulama başarılı: {len(kayitlar)} kayıt, {len(gruplar)} grup "
        f"(sürüm {veri.get('surum', '?')})."
    )


def main() -> None:
    _utf8_ayarla()
    parser = argparse.ArgumentParser(description="Diksiyon pratik yardımcısı")
    alt = parser.add_subparsers(dest="komut", required=True)

    p_nefes = alt.add_parser("nefes", help="Zamanlı diyafram nefesi döngüsü")
    p_nefes.add_argument("--al", type=int, default=4, help="Nefes alma süresi (sn)")
    p_nefes.add_argument("--tut", type=int, default=4, help="Tutma süresi (sn, 0 olabilir)")
    p_nefes.add_argument("--ver", type=int, default=8, help="Verme süresi (sn)")
    p_nefes.add_argument("--tur", type=int, default=5, help="Tur sayısı")

    p_tek = alt.add_parser("tekerleme", help="Rastgele tekerleme getir")
    p_tek.add_argument("--grup", type=str, default=None, help="Ses grubu filtresi (ör. s-s)")
    p_tek.add_argument(
        "--tur",
        type=str,
        default=None,
        choices=sorted(GECERLI_TURLER),
        help="Kayıt türü filtresi",
    )
    p_tek.add_argument("--adet", type=int, default=3, help="Seçilecek kayıt sayısı")

    alt.add_parser("gruplar", help="Mevcut ses gruplarını ve kayıt sayılarını listele")

    p_okuma = alt.add_parser("okuma", help="Metin için hedef okuma süresi hesapla")
    p_okuma.add_argument("dosya", type=Path, help="Okunacak metin dosyası")
    p_okuma.add_argument("--hiz", type=int, default=130, help="Dakikada kelime sayısı")

    alt.add_parser("dogrula", help="veri/tekerlemeler.json şemasını doğrula")

    args = parser.parse_args()
    if args.komut == "nefes":
        nefes_dongusu(args.al, args.tut, args.ver, args.tur)
    elif args.komut == "tekerleme":
        tekerleme_sec(args.grup, args.tur, args.adet)
    elif args.komut == "gruplar":
        gruplari_listele()
    elif args.komut == "okuma":
        sure_hesapla(args.dosya, args.hiz)
    elif args.komut == "dogrula":
        veriyi_dogrula()


if __name__ == "__main__":
    main()
