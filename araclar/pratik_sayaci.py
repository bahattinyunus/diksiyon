#!/usr/bin/env python3
"""Diksiyon çalışması için bağımlılıksız Python CLI aracı (Python 3.10+)."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import random
import sys
import time
from collections import Counter
from pathlib import Path

KOK_DIZIN = Path(__file__).resolve().parent.parent
VERI_YOLU = KOK_DIZIN / "veri" / "tekerlemeler.json"
GUNLUK_YOLU = KOK_DIZIN / "kayitlar" / "pratik_gunlugu.csv"
ORNEK_METIN_YOLU = KOK_DIZIN / "05-hitabet-ve-okuma" / "ornek.md"

ZORUNLU_ALANLAR = ("id", "grup", "tur", "zorluk", "metin", "odak", "yaygin_hata")
GECERLI_TURLER = {"geleneksel", "calisma-cumlesi"}
GECERLI_ZORLUKLAR = {"kolay", "orta", "ileri"}
GUNLUK_BASLIKLAR = ("tarih", "sure_dk", "puan_30", "grup", "not")


def _utf8_ayarla() -> None:
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except Exception:
                pass


def veri_yukle(yol: Path = VERI_YOLU) -> dict:
    if not yol.exists():
        print(f"Veri dosyası bulunamadı: {yol}", file=sys.stderr)
        sys.exit(1)

    try:
        with yol.open("r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except json.JSONDecodeError as hata:
        print(f"JSON biçim hatası ({yol}): {hata}", file=sys.stderr)
        sys.exit(1)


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


def veriyi_denetle(veri: dict) -> list[str]:
    """Şema ve tutarlılık hatalarını liste olarak döner."""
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
        print(f"  - {grup:<12} ({sayi} kayıt)")
    print(
        "\nZorluk dağılımı: "
        + ", ".join(f"{z}={zorluk_sayac.get(z, 0)}" for z in ("kolay", "orta", "ileri"))
    )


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
        print("İlk kaydı eklemek için: python araclar/pratik_sayaci.py gunluk --sure 15 --not \"İlk çalışma\"")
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
    veri = veri_yukle()
    hatalar = veriyi_denetle(veri)
    if hatalar:
        print("Doğrulama başarısız:", file=sys.stderr)
        for hata in hatalar:
            print(f"  - {hata}", file=sys.stderr)
        sys.exit(1)

    kayitlar = veri["tekerlemeler"]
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
    p_tek.add_argument(
        "--zorluk",
        type=str,
        default=None,
        choices=("kolay", "orta", "ileri"),
        help="Zorluk seviyesi filtresi",
    )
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
    p_oturum.add_argument(
        "--zorluk",
        type=str,
        default=None,
        choices=("kolay", "orta", "ileri"),
        help="Tekerleme zorluk filtresi",
    )
    p_oturum.add_argument("--hizli", action="store_true", help="Nefes geri sayımını atla")

    alt.add_parser("dogrula", help="veri/tekerlemeler.json şemasını doğrula")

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
    elif args.komut == "dogrula":
        veriyi_dogrula_komut()


if __name__ == "__main__":
    main()
