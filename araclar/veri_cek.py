#!/usr/bin/env python3
"""TDK GTS, Wiktionary (IPA) ve Türkçe Vikikaynak'tan veri çekme ve zenginleştirme aracı.

Yalnızca Python 3.10+ standart kütüphanesini kullanır (sıfır dış bağımlılık).

Kullanım:
    python araclar/veri_cek.py                 # Tüm canlı zenginleştirme ve istatistikler
    python araclar/veri_cek.py --yalniz-sozluk # Yalnız TDK + Wiktionary sözlük zenginleştirme
    python araclar/veri_cek.py --yalniz-antoloji # Yalnız Vikikaynak kamu malı antoloji çekimi
    python araclar/veri_cek.py --istatistik    # Yalnız veri/istatistik.json güncelle
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

KOK_DIZIN = Path(__file__).resolve().parent.parent
VERI_DIZIN = KOK_DIZIN / "veri"
TEKERLEME_YOLU = VERI_DIZIN / "tekerlemeler.json"
SOZLUK_YOLU = VERI_DIZIN / "telaffuz_sozlugu.json"
OKUMA_YOLU = VERI_DIZIN / "okuma_metinleri.json"
ANTOLOJI_YOLU = VERI_DIZIN / "kamu_mali_antoloji.json"
EGZERSIZ_YOLU = VERI_DIZIN / "egzersizler.json"
TEST_YOLU = VERI_DIZIN / "diksiyon_testi.json"
ISTATISTIK_YOLU = VERI_DIZIN / "istatistik.json"

USER_AGENT = "diksiyon-open-source-corpus/3.0 (https://github.com/bahattinyunus/diksiyon)"

# Türkçe harf -> yaklaşık IPA eşlemesi (Wiktionary'de kayıt bulunamadığında yedek)
_HARF_IPA = {
    "a": "a",
    "â": "aː",
    "b": "b",
    "c": "dʒ",
    "ç": "tʃ",
    "d": "d",
    "e": "e",
    "f": "f",
    "g": "ɡ",
    "ğ": "ː",
    "h": "h",
    "ı": "ɯ",
    "i": "i",
    "î": "iː",
    "j": "ʒ",
    "k": "k",
    "l": "ɫ",
    "m": "m",
    "n": "n",
    "o": "o",
    "ö": "ø",
    "p": "p",
    "r": "ɾ",
    "s": "s",
    "ş": "ʃ",
    "t": "t",
    "u": "u",
    "û": "uː",
    "ü": "y",
    "v": "v",
    "y": "j",
    "z": "z",
}
_INCE_UNLULER = set("eiöüî")
_KALIN_UNLULER = set("aıouâû")
_TUM_UNLULER = _INCE_UNLULER | _KALIN_UNLULER

# Kesinlikle kamu malı olan (1955 öncesi vefat etmiş) şair ve yazarların Vikikaynak kategorileri
KAMU_MALI_YAZARLAR = [
    {"yazar": "Yunus Emre", "kategori": "Kategori:Yunus_Emre", "donem": "13.–14. yy", "tur": "siir", "hedef_hiz": 115, "odak": "Hece ölçüsü, duru ünlü geçişleri ve yumuşak ğ", "hedef_adet": 3},
    {"yazar": "Karacaoğlan", "kategori": "Kategori:Karacaoğlan_türküleri", "donem": "17. yy", "tur": "siir", "hedef_hiz": 118, "odak": "Koşma ritmi, tekrar vurgulama ve açık/kapalı e", "hedef_adet": 3},
    {"yazar": "Pir Sultan Abdal", "kategori": "Kategori:Pir_Sultan_Abdal'ın_deyişleri", "donem": "16. yy", "tur": "siir", "hedef_hiz": 115, "odak": "Nefes desteği, dize sonu uzatma ve içten tonlama", "hedef_adet": 3},
    {"yazar": "Namık Kemal", "kategori": "Kategori:Namık_Kemal_şiirleri", "donem": "19. yy", "tur": "siir", "hedef_hiz": 120, "odak": "Hitabet coşkusu, gür rezonans ve keskin durak", "hedef_adet": 3},
    {"yazar": "Tevfik Fikret", "kategori": "Kategori:Tevfik_Fikret_şiirleri", "donem": "19.–20. yy", "tur": "siir", "hedef_hiz": 118, "odak": "Anjambman geçişleri ve anlam durağı yönetimi", "hedef_adet": 3},
    {"yazar": "Ömer Seyfettin", "kategori": "Kategori:Ömer_Seyfettin_hikayeleri", "donem": "20. yy başı", "tur": "duzyazi", "hedef_hiz": 130, "odak": "Düz yazı anlatımı, diyalog geçişi ve doğal tempo", "hedef_adet": 3},
    {"yazar": "Ziya Gökalp", "kategori": "Kategori:Ziya_Gökalp_Şiirleri", "donem": "20. yy başı", "tur": "siir", "hedef_hiz": 122, "odak": "Net hece vurgusu ve öğretici tonlama", "hedef_adet": 3},
    {"yazar": "Ahmet Haşim", "kategori": "Kategori:Ahmet_Haşim_şiirleri", "donem": "20. yy başı", "tur": "siir", "hedef_hiz": 110, "odak": "Müzikal ezgi, yavaş tempo ve yumuşak ünsüzler", "hedef_adet": 3},
    {"yazar": "Mehmet Âkif Ersoy", "kategori": "Kategori:Mehmet_Âkif_Ersoy_şiirleri", "donem": "20. yy başı", "tur": "siir", "hedef_hiz": 120, "odak": "Güçlü vurgu, konuşma dili ritmi ve nefes planlaması", "hedef_adet": 3},
    {"yazar": "Orhan Veli Kanık", "kategori": "Kategori:Orhan_Veli_şiirleri", "donem": "20. yy (ö. 1950)", "tur": "siir", "hedef_hiz": 125, "odak": "Günlük konuşma doğallığı ve ince ironi tonlaması", "hedef_adet": 3},
    {"yazar": "Ahmet Haşim", "kategori": "Kategori:Ahmet_Haşim_denemeleri", "donem": "20. yy başı", "tur": "duzyazi", "hedef_hiz": 125, "odak": "Deneme üslubu, sıcak tını ve anlam durağı", "hedef_adet": 2},
    {"yazar": "Orhan Veli Kanık", "kategori": "Kategori:Orhan_Veli_yazıları", "donem": "20. yy (ö. 1950)", "tur": "duzyazi", "hedef_hiz": 128, "odak": "Sade düz yazı temposu ve doğal konuşma vurgusu", "hedef_adet": 2},
]


def _utf8_ayarla() -> None:
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except Exception:
                pass


def _turkce_kucuk(metin: str) -> str:
    return metin.replace("I", "ı").replace("İ", "i").lower()


def http_json_get(url: str, zaman_asimi: int = 12, tekrar: int = 3) -> dict | list | None:
    """Nazik yeniden denemeli ve 429 geri çekilmeli JSON GET yardımcısı."""
    for deneme in range(tekrar + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=zaman_asimi) as yanit:
                ham = yanit.read().decode("utf-8", errors="replace")
                return json.loads(ham)
        except urllib.error.HTTPError as hata:
            if hata.code == 429 and deneme < tekrar:
                bekleme = 2.0 * (deneme + 1)
                ra = hata.headers.get("Retry-After")
                if ra and ra.isdigit():
                    bekleme = min(float(ra), 10.0)
                time.sleep(bekleme)
                continue
            if deneme < tekrar and hata.code >= 500:
                time.sleep(1.0 * (deneme + 1))
                continue
            return None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
            if deneme < tekrar:
                time.sleep(0.8 * (deneme + 1))
                continue
            return None
    return None


def kural_tabanli_ipa(sozcuk: str, ince_l: bool = False) -> str:
    """Standart Türkçe için yaklaşık kural tabanlı IPA üretir."""
    temiz = _turkce_kucuk(sozcuk.strip()).split()[0].strip(".,;:!?\"'()[]")
    if not temiz:
        return ""

    # Parçaları işle
    cikti: list[str] = []
    uzunluk = len(temiz)
    for i, ch in enumerate(temiz):
        onceki = temiz[i - 1] if i > 0 else ""
        sonraki = temiz[i + 1] if i + 1 < uzunluk else ""

        if ch == "ğ":
            if onceki in _INCE_UNLULER and sonraki in _INCE_UNLULER:
                cikti.append("j")
            elif onceki in _TUM_UNLULER and (not sonraki or sonraki not in _TUM_UNLULER):
                if not cikti or not cikti[-1].endswith("ː"):
                    cikti.append("ː")
            continue

        if ch == "l":
            if ince_l or onceki in _INCE_UNLULER or sonraki in _INCE_UNLULER:
                cikti.append("l")
            else:
                cikti.append("ɫ")
            continue

        if ch in ("k", "g"):
            palatal = sonraki in _INCE_UNLULER or sonraki in ("â", "û")
            if ch == "k":
                cikti.append("c" if palatal else "k")
            else:
                cikti.append("ɟ" if palatal else "ɡ")
            continue

        cikti.append(_HARF_IPA.get(ch, ch))

    return f"[{''.join(cikti)}]"


def wiktionary_ipa_ayikla(wikitext: str) -> str | None:
    """İngilizce Wiktionary wikitext içeriğinden ==Turkish== IPA değerini çıkarır."""
    if not wikitext or "==Turkish==" not in wikitext:
        return None

    bolum = wikitext.split("==Turkish==", 1)[1]
    # Bir sonraki dil başlığında kes (ör. ==Uzbek==)
    sonraki_dil = re.search(r"\n==[^=]+==", bolum)
    if sonraki_dil:
        bolum = bolum[: sonraki_dil.start()]

    # {{IPA|tr|/foo/|[bar]|...}} kalıbını yakala
    eslesme = re.search(r"\{\{IPA\|tr\|([^}]+)\}\}", bolum)
    if not eslesme:
        return None

    parametreler = [p.strip() for p in eslesme.group(1).split("|")]
    adaylar = [p for p in parametreler if p.startswith(("/", "[")) and "=" not in p]
    if not adaylar:
        return None
    # Köşeli parantezli dar çevriyazıyı tercih et
    for aday in adaylar:
        if aday.startswith("["):
            return aday
    return adaylar[0]


def wiktionary_toplu_ipa_cek(sozcukler: list[str], grup_boyutu: int = 40) -> dict[str, str]:
    """İngilizce Wiktionary API'sinden toplu (batch) Türkçe IPA çeker."""
    benzersiz = list(dict.fromkeys(s.strip() for s in sozcukler if s and s.strip()))
    sonuc: dict[str, str] = {}

    for i in range(0, len(benzersiz), grup_boyutu):
        dilim = benzersiz[i : i + grup_boyutu]
        titles = urllib.parse.quote("|".join(dilim))
        url = (
            "https://en.wiktionary.org/w/api.php?action=query"
            f"&titles={titles}&prop=revisions&rvprop=content&format=json&formatversion=2"
        )
        veri = http_json_get(url, zaman_asimi=15)
        if not isinstance(veri, dict):
            continue
        sayfalar = veri.get("query", {}).get("pages", [])
        for sayfa in sayfalar:
            if sayfa.get("missing"):
                continue
            baslik = sayfa.get("title", "")
            revizyonlar = sayfa.get("revisions", [])
            if not revizyonlar:
                continue
            icerik = revizyonlar[0].get("content", "")
            ipa = wiktionary_ipa_ayikla(icerik)
            if ipa and baslik:
                sonuc[_turkce_kucuk(baslik)] = ipa
        time.sleep(0.15)
    return sonuc


def tdk_sorgula(sozcuk: str) -> dict | None:
    """TDK Güncel Türkçe Sözlük (sozluk.gov.tr/gts) üzerinden madde bilgisi çeker."""
    if not sozcuk or not sozcuk.strip():
        return None
    sorgu = urllib.parse.quote(sozcuk.strip())
    url = f"https://sozluk.gov.tr/gts?ara={sorgu}"
    veri = http_json_get(url, zaman_asimi=12, tekrar=2)
    if not isinstance(veri, list) or not veri:
        return None

    ilk = veri[0]
    if not isinstance(ilk, dict) or ilk.get("error"):
        return None

    anlam_liste = ilk.get("anlamlarListe") or []
    ilk_anlam = ""
    if anlam_liste and isinstance(anlam_liste[0], dict):
        ilk_anlam = str(anlam_liste[0].get("anlam") or "").strip()
        ilk_anlam = re.sub(r"\s+", " ", ilk_anlam)

    return {
        "tdk_madde": str(ilk.get("madde") or "").strip(),
        "tdk_taki": str(ilk.get("taki") or "").strip(),
        "tdk_telaffuz": str(ilk.get("telaffuz") or "").strip(),
        "tdk_lisan": str(ilk.get("lisan") or "").strip(),
        "tdk_anlam": ilk_anlam[:240],
    }


def sozluk_zenginlestir(yol: Path = SOZLUK_YOLU, max_worker: int = 6) -> dict:
    """veri/telaffuz_sozlugu.json kayıtlarını canlı TDK GTS ve Wiktionary IPA ile zenginleştirir."""
    veri = json.loads(yol.read_text(encoding="utf-8"))
    kayitlar: list[dict] = veri.get("kayitlar", [])

    sorgu_listesi = list(
        dict.fromkeys(k.get("tdk_sorgu", k["sozcuk"]).strip() for k in kayitlar if k.get("tdk_sorgu") or k.get("sozcuk"))
    )
    print(f"[TDK] {len(sorgu_listesi)} benzersiz madde sorgulanıyor...")

    tdk_onbellek: dict[str, dict | None] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_worker) as havuz:
        gelecekler = {havuz.submit(tdk_sorgula, s): s for s in sorgu_listesi}
        for idx, gel in enumerate(concurrent.futures.as_completed(gelecekler), 1):
            kelime = gelecekler[gel]
            try:
                tdk_onbellek[kelime] = gel.result()
            except Exception:
                tdk_onbellek[kelime] = None
            if idx % 50 == 0 or idx == len(sorgu_listesi):
                bulunan = sum(1 for v in tdk_onbellek.values() if v)
                print(f"  TDK ilerleme: {idx}/{len(sorgu_listesi)} (bulunan: {bulunan})")

    # Wiktionary IPA çekimi
    print(f"[Wiktionary] {len(sorgu_listesi)} madde için Türkçe IPA sorgulanıyor...")
    ipa_sozluk = wiktionary_toplu_ipa_cek(sorgu_listesi, grup_boyutu=40)
    print(f"  Wiktionary bulunan IPA: {len(ipa_sozluk)}")

    tdk_bulunan = 0
    wikt_ipa_sayisi = 0
    for k in kayitlar:
        sorgu = k.get("tdk_sorgu", k["sozcuk"]).strip()
        tdk_bilgi = tdk_onbellek.get(sorgu)
        if tdk_bilgi:
            tdk_bulunan += 1
            k.update(tdk_bilgi)
        else:
            k.setdefault("tdk_madde", "")
            k.setdefault("tdk_taki", "")
            k.setdefault("tdk_telaffuz", "")
            k.setdefault("tdk_lisan", "")
            k.setdefault("tdk_anlam", "")

        sorgu_kucuk = _turkce_kucuk(sorgu)
        if sorgu_kucuk in ipa_sozluk:
            k["ipa"] = ipa_sozluk[sorgu_kucuk]
            k["ipa_kaynak"] = "wiktionary"
            wikt_ipa_sayisi += 1
        elif not k.get("ipa"):
            ince_l_bayrak = k.get("kategori") == "ince-l" or "ince" in k.get("tdk_telaffuz", "").lower()
            k["ipa"] = kural_tabanli_ipa(k["sozcuk"], ince_l=ince_l_bayrak)
            k["ipa_kaynak"] = "kural-tabanli"
        else:
            k.setdefault("ipa_kaynak", "kural-tabanli")

    veri["guncelleme"] = dt.date.today().isoformat()
    veri["kaynaklar"] = [
        "TDK Güncel Türkçe Sözlük API (https://sozluk.gov.tr/gts)",
        "English Wiktionary API (https://en.wiktionary.org/w/api.php)",
        "TDK Yazım Kuralları (https://tdk.gov.tr/icerik/yazim-kurallari/)",
    ]
    veri["zenginlestirme_ozeti"] = {
        "toplam_kayit": len(kayitlar),
        "tdk_eslesen": tdk_bulunan,
        "wiktionary_ipa": wikt_ipa_sayisi,
        "kural_tabanli_ipa": len(kayitlar) - wikt_ipa_sayisi,
    }
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"[Sözlük Tamamlandı] {len(kayitlar)} kayıt | "
        f"TDK eşleşen: {tdk_bulunan} | Wiktionary IPA: {wikt_ipa_sayisi}"
    )
    return veri["zenginlestirme_ozeti"]


def wikisource_temizle(wikitext: str, tur: str = "siir", max_kelime: int = 240) -> str:
    """Türkçe Vikikaynak wikitext içeriğini okunabilir düz metne dönüştürür."""
    if not wikitext:
        return ""

    metin = wikitext
    # Yönlendirme sayfalarını atla
    if re.match(r"^\s*#(YÖNLENDİRME|REDIRECT)", metin, flags=re.IGNORECASE):
        return ""

    # <poem> varsa içeriğini önceliklendir (şiirlerde en temiz bölüm)
    poem_eslesme = re.findall(r"<poem[^>]*>(.*?)</poem>", metin, flags=re.DOTALL | re.IGNORECASE)
    if poem_eslesme:
        aday = "\n\n".join(p.strip() for p in poem_eslesme if p.strip())
        if len(aday.split()) >= 25:
            metin = aday

    # Yorumlar, kaynak notları ve gereksiz etiketleri kaldır
    metin = re.sub(r"<!--.*?-->", "", metin, flags=re.DOTALL)
    metin = re.sub(r"<ref[^>]*>.*?</ref>", "", metin, flags=re.DOTALL | re.IGNORECASE)
    metin = re.sub(r"<ref[^>]*/?>", "", metin, flags=re.IGNORECASE)
    metin = re.sub(r"<noinclude>.*?</noinclude>", "", metin, flags=re.DOTALL | re.IGNORECASE)
    metin = re.sub(r"<br\s*/?>", "\n", metin, flags=re.IGNORECASE)

    # Şablonları iç içe temizle ({{...}})
    for _ in range(8):
        yeni = re.sub(r"\{\{[^{}]*\}\}", "", metin)
        if yeni == metin:
            break
        metin = yeni

    # Kategoriler ve dosyaları temizle
    metin = re.sub(r"\[\[(?:Kategori|Category|Dosya|File|Resim|Image):[^\]]+\]\]", "", metin, flags=re.IGNORECASE)
    # Wiki bağlantıları: [[hedef|görünür]] -> görünür, [[kelime]] -> kelime
    metin = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", metin)
    metin = re.sub(r"\[\[([^\]]+)\]\]", r"\1", metin)
    # Dış bağlantılar
    metin = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", r"\1", metin)
    metin = re.sub(r"\[https?://[^\s\]]+\]", "", metin)
    # HTML etiketleri ve kalın/eğik işaretleri
    metin = re.sub(r"<[^>]+>", "", metin)
    metin = re.sub(r"'{2,}", "", metin)
    metin = re.sub(r"^=+\s*.*?\s*=+\s*$", "", metin, flags=re.MULTILINE)
    metin = html.unescape(metin)
    # Baş/son boşluk ve aşırı satır sonu düzenle
    satirlar = [re.sub(r"[ \t]+", " ", s).strip() for s in metin.splitlines()]
    temiz_satirlar: list[str] = []
    onceki_bos = True
    for s in satirlar:
        if s.startswith(("|", "}", "{", "__")):
            continue
        if re.match(r"^-{3,}$", s):
            # Sözlük/dipnot ayırıcısı: eğer öncesinde yeterli metin varsa kes, yoksa sıfırla
            if len(" ".join(temiz_satirlar).split()) >= 25:
                break
            temiz_satirlar.clear()
            onceki_bos = True
            continue
        # Wiki girinti işaretini (:) kaldır; ancak "Kelime : Anlam" sözlük satırlarını atla
        if s.startswith(":"):
            icerik = s.lstrip(":").strip()
            if re.match(r"^[A-ZÇĞİÖŞÜa-zçğıöşüÂÎÛâîû'\- ]{1,24}\s*:\s+[A-ZÇĞİÖŞÜ]", icerik):
                continue
            s = icerik
        # Satır içi wiki dilbilgisi notlarını temizle: (-me,isim fiil)
        s = re.sub(r"\(-[^)]{1,35}\)", "", s)
        s = re.sub(r"[ \t]+", " ", s).strip()
        if not s:
            if not onceki_bos:
                temiz_satirlar.append("")
            onceki_bos = True
        else:
            # Wikikaynak üst başlık artıklarını temizle
            if re.match(r"^(Kaynakça|Ayrıca bakınız|Notlar|Dış bağlantılar|Sözlük|Kelimeler)$", s, flags=re.IGNORECASE):
                break
            temiz_satirlar.append(s)
            onceki_bos = False

    sonuc = "\n".join(temiz_satirlar).strip()
    kelimeler = sonuc.split()
    if len(kelimeler) > max_kelime:
        # Paragraf / dörtlük sınırında düzgün kes
        bloklar = [b.strip() for b in sonuc.split("\n\n") if b.strip()]
        secili: list[str] = []
        sayac = 0
        for b in bloklar:
            b_kelime = len(b.split())
            if secili and sayac + b_kelime > max_kelime:
                break
            secili.append(b)
            sayac += b_kelime
        sonuc = "\n\n".join(secili).strip()
        if len(sonuc.split()) > max_kelime:
            sonuc = " ".join(sonuc.split()[:max_kelime]).rstrip(".,;:") + "…"
    return sonuc


def wikisource_kategori_uyeleri(kategori: str, limit: int = 20) -> list[str]:
    """Bir Vikikaynak kategorisindeki ana ad alanı (ns=0) sayfa başlıklarını döndürür."""
    encoded = urllib.parse.quote(kategori)
    url = (
        "https://tr.wikisource.org/w/api.php?action=query&list=categorymembers"
        f"&cmtitle={encoded}&cmnamespace=0&cmlimit={limit}&format=json"
    )
    veri = http_json_get(url, zaman_asimi=12)
    if not isinstance(veri, dict):
        return []
    uyeler = veri.get("query", {}).get("categorymembers", [])
    return [u["title"] for u in uyeler if isinstance(u, dict) and u.get("title")]


def wikisource_sayfa_icerigi(basliklar: list[str]) -> dict[str, str]:
    """Sayfa başlıkları listesi için ham wikitext çeker."""
    sonuc: dict[str, str] = {}
    for i in range(0, len(basliklar), 10):
        dilim = basliklar[i : i + 10]
        titles = urllib.parse.quote("|".join(dilim))
        url = (
            "https://tr.wikisource.org/w/api.php?action=query"
            f"&titles={titles}&prop=revisions&rvprop=content&format=json&formatversion=2"
        )
        veri = http_json_get(url, zaman_asimi=15)
        if not isinstance(veri, dict):
            continue
        for sayfa in veri.get("query", {}).get("pages", []):
            if sayfa.get("missing"):
                continue
            rev = sayfa.get("revisions", [])
            if rev:
                sonuc[sayfa.get("title", "")] = rev[0].get("content", "")
        time.sleep(0.75)
    return sonuc


def antoloji_cek(yol: Path = ANTOLOJI_YOLU) -> int:
    """Türkçe Vikikaynak'tan 25+ kamu malı şiir ve düz yazı eseri çeker."""
    kayitlar: list[dict] = []
    gorulen_basliklar: set[str] = set()
    print("[Vikikaynak] Kamu malı Türkçe eserler çekiliyor...")

    for grup in KAMU_MALI_YAZARLAR:
        uyeler = wikisource_kategori_uyeleri(grup["kategori"], limit=15)
        time.sleep(0.6)
        if not uyeler:
            print(f"  {grup['yazar']} ({grup['kategori']}): üye bulunamadı")
            continue
        icerikler = wikisource_sayfa_icerigi(uyeler)
        time.sleep(0.6)
        eklenen = 0
        for baslik in uyeler:
            if eklenen >= grup["hedef_adet"]:
                break
            if baslik in gorulen_basliklar:
                continue
            if any(x in baslik.lower() for x in ("dizin", "biyografi", "hakkında", "mektup")):
                continue
            ham = icerikler.get(baslik, "")
            max_k = 260 if grup["tur"] == "duzyazi" else 180
            temiz = wikisource_temizle(ham, tur=grup["tur"], max_kelime=max_k)
            kelime_sayisi = len(temiz.split())
            if kelime_sayisi < 32:
                continue
            # Çok fazla wikitext artığı kalan metinleri ele
            if "{{" in temiz or "}}" in temiz or "[[" in temiz or "]]" in temiz:
                continue
            # Aşırı kısa/başlık-only satırları ele
            if temiz.count("/") > 8:
                continue

            gorulen_basliklar.add(baslik)
            kaynak_url = "https://tr.wikisource.org/wiki/" + urllib.parse.quote(baslik.replace(" ", "_"))
            kayitlar.append(
                {
                    "id": f"ant-{len(kayitlar) + 1:02d}",
                    "baslik": baslik,
                    "yazar": grup["yazar"],
                    "donem": grup["donem"],
                    "tur": grup["tur"],
                    "kaynak_url": kaynak_url,
                    "lisans": "Kamu Malı / Vikikaynak",
                    "kelime_sayisi": kelime_sayisi,
                    "hedef_hiz": grup["hedef_hiz"],
                    "odak": grup["odak"],
                    "metin": temiz,
                }
            )
            eklenen += 1
        print(f"  {grup['yazar']}: {eklenen} eser eklendi")

    cikti = {
        "surum": "1.0",
        "guncelleme": dt.date.today().isoformat(),
        "aciklama": "Türkçe Vikikaynak üzerinden derlenen, 1955 öncesi vefat etmiş şair ve yazarlara ait kamu malı sesli okuma antolojisi",
        "kaynak": "https://tr.wikisource.org/w/api.php",
        "eserler": kayitlar,
    }
    yol.write_text(json.dumps(cikti, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[Antoloji Tamamlandı] Toplam {len(kayitlar)} kamu malı eser kaydedildi.")
    return len(kayitlar)


def istatistik_olustur(yol: Path = ISTATISTIK_YOLU) -> dict:
    """Tüm veri setlerinin özet istatistik manifestosunu üretir."""
    veri_tanimlari = [
        ("tekerlemeler.json", "tekerlemeler", "grup"),
        ("telaffuz_sozlugu.json", "kayitlar", "kategori"),
        ("okuma_metinleri.json", "metinler", "tur"),
        ("kamu_mali_antoloji.json", "eserler", "tur"),
        ("egzersizler.json", "egzersizler", "kategori"),
        ("diksiyon_testi.json", "sorular", "kategori"),
    ]
    ozet: dict = {
        "guncelleme": dt.date.today().isoformat(),
        "toplam_kayit": 0,
        "veri_setleri": {},
        "canli_kaynaklar": [
            "TDK Güncel Türkçe Sözlük API (https://sozluk.gov.tr/gts)",
            "English Wiktionary API (https://en.wiktionary.org/w/api.php)",
            "Türkçe Vikikaynak API (https://tr.wikisource.org/w/api.php)",
        ],
    }

    for dosya_adi, anahtar, kategori_alani in veri_tanimlari:
        dosya_yolu = VERI_DIZIN / dosya_adi
        if not dosya_yolu.exists():
            continue
        veri = json.loads(dosya_yolu.read_text(encoding="utf-8"))
        liste = veri.get(anahtar, [])
        dagilim = dict(sorted(Counter(item.get(kategori_alani, "belirsiz") for item in liste).items()))
        bilgi: dict = {
            "surum": veri.get("surum", "1.0"),
            "kayit_sayisi": len(liste),
            "dagilim_alani": kategori_alani,
            "dagilim": dagilim,
        }
        if dosya_adi == "tekerlemeler.json":
            bilgi["zorluk_dagilimi"] = dict(sorted(Counter(item.get("zorluk", "?") for item in liste).items()))
            bilgi["tur_dagilimi"] = dict(sorted(Counter(item.get("tur", "?") for item in liste).items()))
        if dosya_adi == "telaffuz_sozlugu.json" and "zenginlestirme_ozeti" in veri:
            bilgi["zenginlestirme_ozeti"] = veri["zenginlestirme_ozeti"]
        ozet["veri_setleri"][dosya_adi] = bilgi
        ozet["toplam_kayit"] += len(liste)

    yol.write_text(json.dumps(ozet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[İstatistik] {ozet['toplam_kayit']} toplam kayıt -> {yol}")
    return ozet


def main() -> None:
    _utf8_ayarla()
    parser = argparse.ArgumentParser(description="Canlı TDK, Wiktionary ve Vikikaynak veri çekici")
    parser.add_argument("--yalniz-sozluk", action="store_true", help="Yalnız telaffuz sözlüğünü zenginleştir")
    parser.add_argument("--yalniz-antoloji", action="store_true", help="Yalnız Vikikaynak antolojisini çek")
    parser.add_argument("--istatistik", action="store_true", help="Yalnız veri/istatistik.json güncelle")
    args = parser.parse_args()

    if args.istatistik:
        istatistik_olustur()
        return

    if args.yalniz_sozluk:
        sozluk_zenginlestir()
        istatistik_olustur()
        return

    if args.yalniz_antoloji:
        antoloji_cek()
        istatistik_olustur()
        return

    if SOZLUK_YOLU.exists():
        sozluk_zenginlestir()
    else:
        print(f"Uyarı: {SOZLUK_YOLU} bulunamadı, sözlük zenginleştirme atlandı.", file=sys.stderr)

    antoloji_cek()
    istatistik_olustur()


if __name__ == "__main__":
    main()
