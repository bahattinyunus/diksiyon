# TDK Doğrulamalı Telaffuz ve Sesletim Rehberi

Bu rehber, Türkçede en sık hata yapılan **ince `l`**, **düzeltme işareti (`^`)**, **uzun ünlü**, **kısaltma okunuşu**, **yer adı vurgusu** ve **gündelik söyleyiş tuzaklarını** özetler. Tam ve canlı TDK/Wiktionary verisiyle zenginleştirilmiş **230 kayıtlı sözlük** [`veri/telaffuz_sozlugu.json`](../veri/telaffuz_sozlugu.json) dosyasında tutulur.

```bash
# Sözlükte arama yap
python araclar/pratik_sayaci.py sozluk --ara alkol

# Kategori bazlı rastgele 5 kayıt getir
python araclar/pratik_sayaci.py sozluk --kategori ince-l --rastgele --adet 5
```

## 1. İnce `l` Alan Alıntı Sözcükler

Son ünlüsü kalın görünmesine karşın söyleyişte ince `l` taşıyan sözcükler **ince ünlülü ek** alır:

| Kök | Doğru Eklenmiş Biçim | Yaygın Hata |
| :--- | :--- | :--- |
| `alkol` | **alkolü**, alkolde | ~~alkolu~~ |
| `kabul` | **kabulü**, kabulüne | ~~kabulu~~ |
| `kontrol` | **kontrolü**, kontrolsüz | ~~kontrolu~~ |
| `protokol` | **protokolü**, protokole | ~~protokolu~~ |
| `rol` / `gol` | **rolü**, **golü** | ~~rolu / golu~~ |
| `santral` | **santraller**, santrali | ~~santrallar~~ |
| `sembol` / `petrol` | **sembolü**, **petrolü** | ~~sembolu / petrolu~~ |
| `kalp` / `hayal` | **kalbi**, **hayali**, **hayaller** | ~~kalbı / hayalı~~ |
| `saat` / `hakikat` / `dikkat` | **saate**, **hakikati**, **dikkati** | ~~saata / hakikatı / dikkatı~~ |
| `harf` ≠ `zarf` | **harfi** ama **zarfı** | İkisini karıştırmak |

## 2. Düzeltme İşareti (`^`) ve Anlam Ayıran Çiftler

| Kısa / Kalın | Anlam | Uzun / İnce (`^`) | Anlam |
| :--- | :--- | :--- | :--- |
| `kar` | Yağış | **kâr** | Kazanç |
| `hal` | Sebze/meyve pazarı | **hâl** | Durum, vaziyet |
| `hala` | Babanın kız kardeşi | **hâlâ** | Henüz, şimdiye kadar |
| `alem` | Bayrak, simge | **âlem** | Dünya, evren |
| `adet` | Sayı | **âdet** | Gelenek, alışkanlık |
| `aşık` | Eklem kemiği | **âşık** | Tutkun, halk ozanı |
| `şura` | Şu yer | **şûra** | Danışma kurulu |
| `resmi` / `askeri` | İyelik veya belirtme | **resmî** / **askerî** | Nispet eki (`-î`, sıfat) |

> **İnce `k` ve `g`:** *hikâye, kâğıt, kâtip, dükkân, mekân, imkân, mahkûm, sükûn, sükût, rüzgâr, tezgâh, dergâh, karargâh, yadigâr* sözcüklerinde `k` ve `g` ön damakta ince söylenir.

## 3. Kısaltma Okunuşları

- **Harf harf okunan büyük harfli kısaltmalar:** Türkçede `ka` harf adı yoktur; `K` harfi **`ke`** okunur.
  - `TDK'nin` (*Te-De-Ke'nin*), `TSK'nin`, `KDV'yi`, `SGK'ye`, `THY'ye`, `TBMM'ye`, `TRT'ye`, `PTT'ye`.
- **Kelime gibi okunan büyük harfli kısaltmalar:** Ek okunuşa göre gelir.
  - `TÜBİTAK'ın`, `ASELSAN'a`, `BOTAŞ'ın`, `ODTÜ'ye`, `İTÜ'nün`, `RTÜK'e`.
- **Söyleyişte yumuşama:** Yazımda `ÇUKOBİRLİK'e` korunur; sesli okumada **`Çukobirliğe`** biçiminde yumuşatılır.
- **Küçük harfli ölçü kısaltmaları:** Ek açılıma göre gelir (`kg'dan` = kilogramdan).

## 4. Yer Adlarında Vurgu

Çoğu Türkçe sözcüğün vurgusu sondadır; ancak yer adlarının çoğunda vurgu **ilk veya orta heceye** kayar:

- **AN**-ka-ra, **İs**-**TAN**-bul, **İZ**-mir, **BUR**-sa, **A-DA**-na, **An-TAL**-ya, **ER**-zu-rum, **TRAB**-zon
- **Anlam ayırt eden ikililer:** *TOR-ba-lı* (ilçe) ≠ *tor-ba-LI* (sıfat) · *OR-du* (şehir) ≠ *or-DU* (birlik) · *KAR-tal* (ilçe) ≠ *kar-TAL* (kuş) · *BE-bek* (semt) ≠ *be-BEK* (çocuk) · *MI-sır* (ülke) ≠ *mı-SIR* (tahıl)

## 5. Kendi Metninde Telaffuz Tuzaklarını Tara

```bash
python araclar/pratik_sayaci.py analiz 05-hitabet-ve-okuma/ornek.md
```

---

← [Çene, Dudak ve Dil Egzersizleri](cene-dudak-dil-egzersizleri.md) · İleri: [Ses Grupları Rehberi →](../02-tekerlemeler/ses-gruplari-rehberi.md)
