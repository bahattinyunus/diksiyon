![diksiyon — Açık kaynaklı Türkçe diksiyon çalışma deposu](gorseller/diksiyon-banner.jpg)

# diksiyon

Türkçede nefes, sesletim, vurgu, konuşma kusurlarını düzeltme ve etkili hitabet için açık kaynaklı eğitim ve başvuru deposu.

![Lisans: MIT / CC BY-SA 4.0](https://img.shields.io/badge/lisans-MIT%20%2F%20CC%20BY--SA%204.0-333333?style=flat-square)
![Dil: Türkçe](https://img.shields.io/badge/dil-T%C3%BCrk%C3%A7e-b22222?style=flat-square)
![Araç: Python 3.10+](https://img.shields.io/badge/ara%C3%A7-Python%203.10%2B-3776ab?style=flat-square)
![Son Güncelleme: Aralık 2026](https://img.shields.io/badge/g%C3%BCncelleme-Aral%C4%B1k%202026-2e7d32?style=flat-square)

---

> "Anlayışın süsü dil, dilin süsü sözdür; insanın süsü yüz, yüzün süsü gözdür."
> — **Yusuf Has Hacib**, *Kutadgu Bilig*

> "Söz ola kese savaşı, söz ola bitire başı;
> Söz ola ağulu aşı, bal ile yağ ede bir söz."
> — **Yunus Emre**

> "Retorik, her belirli durumda iknanın mevcut araçlarını gözlemleme yetisidir."
> — **Aristoteles**, *Retorik* (Kitap I, Bölüm 2)

---

## İçindekiler

1. [Amaç ve İlkeler](#amaç-ve-ilkeler)
2. [Hızlı Başlangıç](#hızlı-başlangıç)
3. [Depo Modülleri ve Dizin Yapısı](#depo-modülleri-ve-dizin-yapısı)
4. [Ücretsiz Çevrimiçi Eğitimler ve Sertifikalı Programlar](#ücretsiz-çevrimiçi-eğitimler-ve-sertifikalı-programlar)
5. [Üniversite Açık Dersleri ve Akademik Makaleler](#üniversite-açık-dersleri-ve-akademik-makaleler)
6. [TDK, Fonetik ve Sözlük Başvuruları](#tdk-fonetik-ve-sözlük-başvuruları)
7. [Ücretsiz Video Serileri, Konuşmalar ve Podcastler](#ücretsiz-video-serileri-konuşmalar-ve-podcastler)
8. [Ücretsiz Araçlar, Açık Kaynak Yazılımlar ve Mobil Uygulamalar](#ücretsiz-araçlar-açık-kaynak-yazılımlar-ve-mobil-uygulamalar)
9. [Uluslararası Kaynaklar, Topluluklar ve Ücretli Referanslar](#uluslararası-kaynaklar-topluluklar-ve-ücretli-referanslar)
10. [Türkçenin Ses Sistemi: Hızlı Özet](#türkçenin-ses-sistemi-hızlı-özet)
11. [Komut Satırı Pratik Aracı](#komut-satırı-pratik-aracı)
12. [Ses Sağlığı ve Güvenlik Notları](#ses-sağlığı-ve-güvenlik-notları)
13. [Temel Kitaplık](#temel-kitaplık)
14. [Katkı ve Lisans](#katkı-ve-lisans)

---

## Amaç ve İlkeler

Diksiyon; hızlı tekerleme okumak veya yapay bir spiker tonu taklit etmek değildir. Temel hedef; doğru solunum desteğiyle çalışan, hece yutmayan, anlam durağını ve vurguyu yerinde kullanan **anlaşılır, doğal ve ölçülebilir** bir konuşma alışkanlığı kazanmaktır.

- **Fesahat (Diksiyon):** Sesin doğru üretimi, boğumlama netliği, vurgu, tonlama ve ulama.
- **Belagat (Hitabet):** Düzgün söylenen sözün hedef kitleye ve bağlama uygun biçimde kurulması.
- **Doğal standart Türkçe:** Aşırı teatral ya da yapay tonlamadan uzak, yazı ve konuşma dengesini gözeten duru anlatım.
- **Önce netlik, sonra hız:** Hız yalnızca boğumlama bozulmadığında artırılır (~120–140 kelime/dk dengeli anlatım bandıdır).
- **Kayıtla ölçüm:** Gelişim tahmine değil, haftalık ses kaydı ve rubrik puanlamasına dayanır.
- **Sürdürülebilirlik:** Haftada bir yapılan uzun çalışma yerine her gün 10–15 dakikalık düzenli tekrar esas alınır.

### Kimler İçin?

- Teknik sunum, mülakat veya topluluk önünde konuşma pratiği yapmak isteyenler
- Podcast, video anlatımı veya sesli içerik üretenler
- Öğretmenler, eğitmenler ve gönüllü gençlik liderleri
- Türkçenin sesletim kurallarını sistematik bir başvuru kaynağıyla çalışmak isteyenler

---

## Hızlı Başlangıç

1. **Başlangıç kaydını al:** [`05-hitabet-ve-okuma/ornek.md`](05-hitabet-ve-okuma/ornek.md) metnini telefonla kaydet ve [`degerlendirme-rubrigi.md`](06-pratik-programlar/degerlendirme-rubrigi.md) ile puanla.
2. **Tarayıcıda veya terminalde çalış:** Etkileşimli çalışma stüdyosu için [`uygulama/index.html`](uygulama/index.html) dosyasını tarayıcıda açabilir ya da `python araclar/pratik_sayaci.py oturum` komutunu çalıştırabilirsin.
3. **Günlük rutini başlat:** [`gunluk-15-dakika.md`](06-pratik-programlar/gunluk-15-dakika.md) her gün uygulanacak kısa akıştır.
4. **30 günlük planı takip et:** [`30-gunluk-plan.md`](06-pratik-programlar/30-gunluk-plan.md) gün gün hangi modülü çalışacağını gösterir.

---

## Depo Modülleri ve Dizin Yapısı

| Dizin | Kapsam | Temel Çıktı |
| :--- | :--- | :--- |
| [`00-temeller/`](00-temeller/) | Diyafram solunumu, ses üretim mekanizması, ses hijyeni | Sağlam nefes desteği ve doğru duruş |
| [`01-artikulasyon/`](01-artikulasyon/) | 8 ünlü, ünsüz çıkış yerleri, `ğ`, çene-dudak-dil, TDK telaffuz rehberi | Harf, hece ve standart söyleyiş netliği |
| [`02-tekerlemeler/`](02-tekerlemeler/) | 16 ses grubuna göre sınıflandırılmış alıştırma rehberi | Temiz geçiş ve kas hafızası |
| [`03-vurgu-tonlama-durak/`](03-vurgu-tonlama-durak/) | Sözcük ve cümle vurgusu, ulama, anlam durağı, ritim ve ezgi | Anlam aktarımı ve tekdüzelikten çıkış |
| [`04-konusma-kusurlari/`](04-konusma-kusurlari/) | Ses yutma, aşınma, dolgu sesler, yöresel etkilerden geçiş | Farkındalık ve sade konuşma |
| [`05-hitabet-ve-okuma/`](05-hitabet-ve-okuma/) | Haber, düz yazı, şiir, Vikikaynak kamu malı antoloji, mülakat ve mikrofon | Gerçek senaryoda uygulama |
| [`06-pratik-programlar/`](06-pratik-programlar/) | 15 dakikalık günlük rutin, 30 günlük plan, rubrik, haftalık test/analiz | Düzenli takip ve objektif ölçüm |
| [`veri/`](veri/) | 6 yapılandırılmış JSON veri seti (**570+ kayıt**; TDK, Wiktionary, Vikikaynak) | Arama, sınav, analiz ve filtreleme |
| [`araclar/`](araclar/) | Bağımlılıksız Python CLI (`pratik_sayaci.py`) + canlı veri çekici (`veri_cek.py`) | Terminal pratik, analiz ve veri zenginleştirme |
| [`uygulama/`](uygulama/) | 8 sekmeli, %100 çevrimdışı web stüdyosu (`index.html` + `veri_paketi.js`) | Nefes, metronom, kayıt, sözlük, analiz, sınav, grafik |
| [`gorseller/`](gorseller/) | Özel eğitim diyagramları (diyafram nefesi, konuşma organları, kapak) | Görsel kavrama |
| [`testler/`](testler/) | `unittest` birim testleri ve GitHub Actions CI doğrulaması | Veri, ayrıştırıcı ve kod tutarlılığı |
| [`kaynaklar/`](kaynaklar/) | Kategorize edilmiş kaynak listesi ve bağlantılar | Derinleşme |

```text
diksiyon/
├── README.md
├── LICENSE
├── .gitignore
├── .github/workflows/ci.yml             # Otomatik şema, birim testi ve bağlantı kontrolü
├── gorseller/
│   ├── diksiyon-banner.jpg              # Depo kapak görseli
│   ├── diyafram-nefesi.jpg              # Göğüs nefesi vs. diyafram nefesi diyagramı
│   └── eklemleme-yerleri.jpg            # Konuşma organları ve eklemleme bölgeleri (1–10)
├── 00-temeller/
│   ├── diyafram-ve-nefes.md             # Solunum fizyolojisi, kontrol testleri, egzersizler
│   ├── ses-olusumu-ve-hijyen.md         # 4 aşama, rezonans, ısınma, ses sağlığı
│   └── istanbul-turkcesi-ilkeleri.md    # Standart sesletim ve ölçülü konuşma dengesi
├── 01-artikulasyon/
│   ├── unluler-ve-unsuzler-rehberi.md   # 8 ünlü, ünsüz matrisi, ğ, açık/kapalı e, IPA
│   ├── cene-dudak-dil-egzersizleri.md   # Çene, dudak, dil ısınma ve çeviklik rutini
│   └── telaffuz-ve-tdk-rehberi.md       # İnce l, ^, kısaltmalar ve yer adı vurguları
├── 02-tekerlemeler/
│   └── ses-gruplari-rehberi.md          # 3 geçiş kuralı ve 16 ses grubu çalışma sırası
├── 03-vurgu-tonlama-durak/
│   └── vurgu-ulama-durak-ezgi.md        # Sözcük/cümle vurgusu, ulama, durak işaretleme
├── 04-konusma-kusurlari/
│   └── hata-teshis-ve-duzeltme.md       # Atlama, aşınma, gevşeklik, dolgu sesler, yöre ağzı
├── 05-hitabet-ve-okuma/
│   ├── sesli-okuma-secimleri.md         # Haber, düz yazı, şiir ve doğaçlama sunum pratiği
│   ├── sunum-ve-ikna-akisi.md           # Ethos-pathos-logos, sahne stresi, soru-cevap
│   ├── haber-ve-siir-metinleri.md       # Durak işaretli haber, belgesel ve klasik şiir seçkisi
│   ├── kamu-mali-antoloji.md            # Vikikaynak kamu malı klasik eser rehberi
│   ├── mulakat-ve-mikrofon-rehberi.md   # Mülakat, çevrimiçi toplantı ve mikrofon tekniği
│   └── ornek.md                         # Başlangıç/final kaydı ve süre ölçümü için örnek metin
├── 06-pratik-programlar/
│   ├── gunluk-15-dakika.md              # Günlük kısa rutin
│   ├── 30-gunluk-plan.md                # Gün 1'den Gün 30'a tam çalışma planı
│   ├── degerlendirme-rubrigi.md         # 1–5 puanlık öz değerlendirme cetveli
│   └── haftalik-test-ve-analiz.md       # Haftalık sınav, sözlük ve metin analizi protokolü
├── veri/
│   ├── tekerlemeler.json                # 16 grup, 3 zorluk seviyesi, 160 kayıt (sürüm 3.0)
│   ├── telaffuz_sozlugu.json            # 230 kayıt (TDK GTS + Wiktionary IPA zenginleştirmeli)
│   ├── okuma_metinleri.json             # 6 türde durak/vurgu işaretli 24 sesli okuma metni
│   ├── kamu_mali_antoloji.json          # Vikikaynak'tan çekilen kamu malı klasik eserler
│   ├── egzersizler.json                 # 6 kategoride 48 adım adım egzersiz
│   ├── diksiyon_testi.json              # 6 kategoride 80 çoktan seçmeli test sorusu
│   └── istatistik.json                  # Otomatik üretilen veri seti manifestosu
├── araclar/
│   ├── pratik_sayaci.py                 # Bağımlılıksız Python CLI ve metin analiz motoru
│   └── veri_cek.py                      # Canlı TDK, Wiktionary ve Vikikaynak veri çekici
├── uygulama/
│   ├── index.html                       # 8 sekmeli çevrimdışı web çalışma stüdyosu
│   └── veri_paketi.js                   # Tüm 6 veri setinin çevrimdışı JS paketi
├── testler/
│   ├── test_pratik_sayaci.py            # Temel CLI ve tekerleme testleri
│   └── test_veri_ve_araclar.py          # Çoklu veri seti, analiz ve ayrıştırıcı testleri
└── kaynaklar/
    └── tum-kaynaklar.md                 # Kategorize edilmiş tam kaynak listesi ve bağlantılar
```

---

## Ücretsiz Çevrimiçi Eğitimler ve Sertifikalı Programlar

| Platform / Kurum | Eğitim Adı | Erişim & Sertifika | Kapsam |
| :--- | :--- | :--- | :--- |
| **[HEMBA (MEB)](https://www.hemba.gov.tr/egitim-detay/diksiyon-egitimi-1457)** | Diksiyon Eğitimi | Ücretsiz, e-Devlet ile çevrimiçi kayıt ([e-Yaygın](https://e-yaygin.meb.gov.tr/)), sertifikalı | Nefes, telaffuz, süre/tonlama/ezgi/vurgu/kavşak, beden dili, kamera karşısı, röportaj, metin okuma ve sunum |
| **[BTK Akademi](https://www.btkakademi.gov.tr/portal/course/topluluk-onunde-konusma-ve-etkili-sunum-teknikleri-26459)** | Topluluk Önünde Konuşma ve Etkili Sunum Teknikleri | Ücretsiz, çevrimiçi | Sunum ilkeleri, sahne heyecanı kontrolü, topluluk önünde konuşma |
| **[BTK Akademi](https://www.btkakademi.gov.tr/portal/en/course/etkili-iletisim-stratejileri-21064)** | Etkili İletişim Stratejileri | Ücretsiz, çevrimiçi | Anlama-anlatma becerisi, iletişim engelleri ve farkındalık |
| **[BTK Akademi](https://www.btkakademi.gov.tr/portal/course/ikna-nin-sirlari-259)** | İkna'nın Sırları | Ücretsiz, çevrimiçi | İkna teknikleri ve beden dili bağlantısı |
| **[Enstitü İstanbul İSMEK](https://enstitu.ibb.istanbul/portal/egitim_detay.aspx?BransCode=6521)** | Diksiyon ve Hitabet | 40 saat, ön koşulsuz, MEB Sertifikalı (İstanbul merkezli kamu programı) | Türkçenin konuşma teknikleri, güzel ve etkili konuşma |
| **[ODTÜ Bilgeİş](https://bilgeis.net/course/index.php?categoryid=18)** | Sunum Becerileri Kategorisi | Çevrimiçi açık öğrenme portalı (ODTÜ) | Diksiyonu destekleyen sunum kurgusu ve anlatım becerileri |

> *Not:* Kamu kurslarının dönemlik kontenjan, canlı/yüz yüze veya asenkron katılım koşulları yıl içinde güncellenebilir; kayıt öncesi ilgili kurum sayfasını kontrol edin.

---

## Üniversite Açık Dersleri ve Akademik Makaleler

### Açık Ders Malzemeleri (Ankara Üniversitesi — `@nkadem`)
- **[SKY327 Diksiyon Eğitimi ve Güzel Konuşma](https://acikders.ankara.edu.tr/course/view.php?id=5211)** — Ankara Üniversitesi açık ders sayfası.
- **[SMH 254 Güzel Konuşma](https://acikders.ankara.edu.tr/course/view.php?id=4235)** — Doğru, güzel ve etkileyici konuşma içeriği ([Fonetik ve Diksiyon Farkı](https://acikders.ankara.edu.tr/course/section.php?id=58019)).
- **[DTCF — `SESLER` Ders Notu (TDS-2016)](https://acikders.ankara.edu.tr/mod/resource/view.php?id=73517)** — Belagat/diksiyon/hitabet terminolojisi, atlama, yuvarlama/aşınma, gevşeklik, daralma, artma, değiştirme ve ses olayları örnekleri.

### Açık Erişim Akademik Makaleler (DergiPark)
- **[Tekerlemelerin Diksiyon Eğitimindeki Rolü (2026)](https://dergipark.org.tr/tr/pub/ibadergi/article/1955215)** — Artikülasyon, ritim, vurgu, hafıza, akıcılık ve nefes kontrolü üzerine inceleme.
- **[Ses Eğitiminin Temel Ögeleri ve Çeşitli Söyleme Teknikleri (PDF)](https://dergipark.org.tr/tr/download/article-file/328533)** — Ses eğitimi ve diksiyon ilişkisi.
- **[Öğrencilerin Konuşmalarında Karşılaşılan Söyleyiş ve Boğumlama Sorunları](https://dergipark.org.tr/en/pub/aded/article/827716)** — Söyleyiş ve boğumlama hataları araştırması.

---

## TDK, Fonetik ve Sözlük Başvuruları

- **[TDK Güncel Türkçe Sözlük](https://sozluk.gov.tr/)** — Standart yazım, anlam ve sözcük denetimi.
- **[TDK — Düzeltme İşareti (`^`)](https://tdk.gov.tr/icerik/yazim-kurallari/duzeltme-isareti/)** — *askeri / askerî, resmi / resmî, dini / dinî* gibi anlam ayıran kullanımlar.
- **[TDK — Büyük Ünlü Uyumu ve İnce `l` Örnekleri](https://tdk.gov.tr/icerik/yazim-kurallari/buyuk-unlu-uyumu/)** — *alkolü, hakikati, kabulü, kontrolü, protokolü, saate, santraller* gibi sık yanlış söylenen alıntı sözcükler.
- **[TDK — Kısaltmalar](https://tdk.gov.tr/icerik/yazim-kurallari/kisaltmalar/)** — Kısaltma okunuşları ve söyleyişte yumuşama (*ÇUKOBİRLİK'e → ÇUKOBİRLİĞE*).
- **[TDK — Noktalama İşaretleri](https://tdk.gov.tr/icerik/yazim-kurallari/noktalama-isaretleri-aciklamalar/)** — Sesli okumada durak ve ezgiyi belirleyen temel işaretler.
- **[Wikipedia — Help:IPA/Turkish](https://en.wikipedia.org/wiki/Help:IPA/Turkish)** — Uluslararası Fonetik Alfabe ile Türkçe ünlü, ünsüz ve vurgu gösterimi (*torbalı* `[toɾbaˈɫɯ]` vs. *Torbalı* `[ˈtoɾbaɫɯ]`).

---

## Ücretsiz Video Serileri, Konuşmalar ve Podcastler

### Türkçe
- **[Diksiyon TV — Mennan Şahin (Oynatma Listeleri)](https://www.youtube.com/channel/UCBG4pQldgLk20Au1TJE2S4Q/playlists)** — *Bedava Diksiyon Eğitimi* ([Ders 1](https://www.youtube.com/watch?v=F7lTGCZofNA)), *Günlük Diksiyon Çalışmaları*, *TEKERLEMELER (Tüm Harfler)*, *Etkili Konuşma Eğitimi Tüm Dersler* ve *Ünlülerin Diksiyon Analizleri*.
- **Nurşen Aydın Bayrak | Konuşma Sanatı** — YouTube aramasında konuşma alışkanlıkları ve ses kullanımı üzerine kısa rehberler.
- **Ece Üner ile Diksiyon ve Etkili İletişim Eğitimi** (*Tecrübe Akademi TV*) — YouTube'da açık erişimli kapsamlı ders kaydı.

### İngilizce (Evrensel Ses ve Hitabet)
- **[Julian Treasure — How to Speak So That People Want to Listen (TED)](https://www.youtube.com/watch?v=eIho2S0ZahI)** — Sesin araçları (*register, timbre, prosody, pace, silence, pitch, volume*), HAIL ilkeleri ve ses ısınma rutini.
- **[Matt Abrahams — Think Fast, Talk Smart: Communication Techniques (Stanford GSB)](https://www.youtube.com/watch?v=HAnw168huqA)** ve **[Podcast Kanalı](https://www.youtube.com/@ThinkFastTalkSmart/podcasts)** — Heyecan yönetimi ve doğaçlama konuşma şablonları (*Problem → Solution → Benefits* ve *What? → So What? → Now What?*).

---

## Ücretsiz Araçlar, Açık Kaynak Yazılımlar ve Mobil Uygulamalar

| Araç | Tür | Diksiyon Çalışmasındaki Kullanımı |
| :--- | :--- | :--- |
| **[Praat](https://www.fon.hum.uva.nl/praat/)** | Ücretsiz fonetik analiz yazılımı | Spektrogram, perde (*pitch*), formant, şiddet ve ses kopması (*jitter/shimmer*) analizi |
| **[Audacity](https://www.audacityteam.org/)** | Ücretsiz, açık kaynak ses kayıt/düzenleme (Windows/macOS/Linux) | Ses kaydı alma, spektrogramla inceleme, WAV/MP3/FLAC/Ogg arşivleme |
| **[gokbilge-tts (GitHub)](https://github.com/gokbilge/gokbilge-tts)** | Açık kaynak Türkçe G2P / IPA aracı | Kural tabanlı Türkçe harften foneme (IPA) dönüşüm referansı |
| **[Diksiyon Dersleri Egzersizler (Android)](https://play.google.com/store/apps/details?id=com.stillnewagain.diksiyon&hl=tr)** | Mobil uygulama | Teleprompter, sesli sözlük, 120–140 BPM konuşma hızı metronomu, kısa ısınma |
| **[`araclar/pratik_sayaci.py`](araclar/pratik_sayaci.py)** | Bu depodaki CLI aracı | Nefes sayacı, tekerleme seçici, okuma süresi hesaplayıcı |

---

## Uluslararası Kaynaklar, Topluluklar ve Ücretli Referanslar

### Açık Klasikler ve Topluluklar
- **[Aristoteles — Rhetoric (MIT Internet Classics Archive)](https://classics.mit.edu/Aristotle/rhetoric.1.i.html)** — Ücretsiz tam metin (*İngilizce*, M.Ö. 350).
- **[Ankara Toastmasters](https://www.toastmasters.org/Find-a-Club/00006579-00006579)** — Topluluk önünde hazırlıklı ve doğaçlama konuşma pratiği kulübü (üyelik/misafir koşulları kulüp duyurularından doğrulanmalıdır).

### Ücretli / Deneme Süreli Referans Platformlar
> Bu bölümdeki kaynaklar ücretsiz sertifika vermez; karşılaştırma ve bilgi bütünlüğü amacıyla eklenmiştir (Aralık 2026 listelemesi):
- **[University of Washington — Introduction to Public Speaking (Coursera)](https://www.coursera.org/learn/public-speaking)** — Dr. Matt McGarrity, 5 modül (~13 saat), İngilizce.
- **[HarvardX — Rhetoric: The Art of Persuasive Writing and Public Speaking (edX)](https://www.edx.org/learn/rhetoric/harvard-university-rhetoric-the-art-of-persuasive-writing-and-public-speaking)** — Prof. James Engell, 8 hafta (haftada 2–3 saat), İngilizce. Deneme süresi sonrası abonelik/kurs ücreti uygulanır.
- **[TRT Akademi — Diksiyon Eğitimleri](https://www.trtakademi.com/tr/egitimler/diksiyon)** — Yüz yüze *Temel Diksiyon* programları **ücretlidir** (Aralık 2026 listelemesinde ₺14.000; birleştirilmiş spikerlik/seslendirme programları ₺30.000).

---

## Türkçenin Ses Sistemi: Hızlı Özet

1. **8 Ünlü:** Kalın/ince (`a-e, ı-i, o-ö, u-ü`), düz/yuvarlak (`a,e,ı,i` / `o,ö,u,ü`), geniş/dar (`a,e,o,ö` / `ı,i,u,ü`). Ayrıntılı tablo: [`01-artikulasyon/unluler-ve-unsuzler-rehberi.md`](01-artikulasyon/unluler-ve-unsuzler-rehberi.md).
2. **Yumuşak `g` (`ğ`):** Gırtlaktan sert sürtünmeyle okunmaz; çoğu konumda önceki ünlüyü uzatır (*dağ → daa*), iki ince ünlü arasında hafifçe `y` sesine yaklaşır (*değil → deyil*).
3. **Açık/Kapalı `e`:** Yayvan *ä* söyleminden kaçınılır; *gece, beş, kendi* gibi sözcüklerde kapalıya yakın, *ders, kel, geç* gibi sözcüklerde daha açık söylenir.
4. **Ulama ve Durak:** Ünsüzle bitip ünlüyle başlayan sözcükler durak yoksa bağlanır (*benim evim → be-ni-me-vim*); noktalama veya anlam durağı varsa bağlanmaz.
5. **Vurgu:** Sözcük vurgusu genellikle sondadır; yer adları, pekiştirmeler, olumsuzluk/soru/bağlaç yapılarında öne kayar. Ayrıntılar: [`03-vurgu-tonlama-durak/vurgu-ulama-durak-ezgi.md`](03-vurgu-tonlama-durak/vurgu-ulama-durak-ezgi.md).

---

## Komut Satırı Pratik Aracı

`araclar/pratik_sayaci.py` yalnızca Python standart kütüphanesini kullanır (**Python 3.10+**, harici paket kurulumu yok).

```bash
git clone https://github.com/bahattinyunus/diksiyon.git
cd diksiyon

# Rehberli 15 dakikalık günlük oturum
python araclar/pratik_sayaci.py oturum

# Zamanlı diyafram nefesi (4 al / 4 tut / 8 ver, 5 tur)
python araclar/pratik_sayaci.py nefes --al 4 --tut 4 --ver 8 --tur 5

# Rastgele veya ses grubuna / zorluğa göre tekerleme seç
python araclar/pratik_sayaci.py tekerleme --adet 3
python araclar/pratik_sayaci.py tekerleme --grup s-s --zorluk orta --adet 2
python araclar/pratik_sayaci.py tekerleme --tur geleneksel

# Mevcut ses gruplarını ve zorluk dağılımını listele
python araclar/pratik_sayaci.py gruplar

# Konuşma ritmi için görsel metronom (130 BPM, 30 sn)
python araclar/pratik_sayaci.py metronom --bpm 130 --sure 30

# Metin için hedef okuma süresi hesapla (varsayılan ~130 kelime/dk)
python araclar/pratik_sayaci.py okuma 05-hitabet-ve-okuma/ornek.md --hiz 130

# Günlük çalışma kaydı ekle ve özet görüntüle (kayitlar/pratik_gunlugu.csv)
python araclar/pratik_sayaci.py gunluk --sure 15 --puan 22 --grup s-s --not "Son hece netliği"
python araclar/pratik_sayaci.py gunluk --ozet

# Telaffuz sözlüğünde arama (TDK + IPA doğrulamalı)
python araclar/pratik_sayaci.py sozluk --ara alkol
python araclar/pratik_sayaci.py sozluk --kategori ince-l --rastgele --adet 5

# Metin diksiyon, ulama, 5+ heceli sözcük ve telaffuz tuzağı analizi
python araclar/pratik_sayaci.py analiz 05-hitabet-ve-okuma/ornek.md

# Yapılandırılmış egzersiz ve okuma metni / Vikikaynak kamu malı antoloji seçimi
python araclar/pratik_sayaci.py egzersiz --kategori nefes --adet 2
python araclar/pratik_sayaci.py metin --tur haber --isaretli
python araclar/pratik_sayaci.py metin --antoloji

# Çoktan seçmeli diksiyon sınavı (80 soru havuzu)
python araclar/pratik_sayaci.py sinav --adet 10
python araclar/pratik_sayaci.py sinav --kategori ince-l --adet 3 --onizleme

# Canlı kaynaklardan (TDK GTS, Wiktionary, Vikikaynak) veri güncelleme ve paketleme
python araclar/veri_cek.py
python araclar/pratik_sayaci.py disa-aktar

# Tüm 6 veri setini ve istatistikleri doğrula
python araclar/pratik_sayaci.py dogrula
python araclar/pratik_sayaci.py istatistik
python -m unittest discover -s testler -v
```

> Linux/macOS'ta `python` yerine `python3` kullanman gerekebilir. Windows'ta Türkçe karakterler bozuk görünürse terminalde `chcp 65001` çalıştır.

### Veri Şeması (`veri/tekerlemeler.json`)

```json
{
  "id": "ss-01",
  "grup": "s-s",
  "tur": "geleneksel",
  "zorluk": "kolay",
  "metin": "Şu köşe yaz köşesi, şu köşe kış köşesi, ortada su şişesi.",
  "odak": "Diş ıslığı (s) ile damak sürtünmelisi (ş) ayrımı",
  "yaygin_hata": "'Su şişesi' geçişinde 's' sesinin 'ş'ye kayması"
}
```

Kendi deneme kayıtlarını `.gitignore` içindeki `kayitlar/` klasöründe tutarak yanlışlıkla depoya göndermeyi önleyebilirsin.

---

## Ses Sağlığı ve Güvenlik Notları

- Boğazda yanma, kuruluk, gerginlik veya çene ekleminde ağrı oluşursa egzersizi durdurup dinlen.
- Fısıldayarak çalışmak genellikle ses tellerini gereksiz yorar; alçak ama normal tınıyla çalış.
- Ağza çakıl taşı koymak solunum ve diş güvenliği nedeniyle önerilmez; kalem çalışması yapılacaksa dişleri sıkmadan çok kısa (1–2 dk) uygulanmalı ve rahatsızlıkta bırakılmalıdır.
- Bu depo tedavi ya da tıbbi tanı amacı taşımaz; süren ses kısıklığı veya yutma güçlüğünde KBB uzmanına ya da dil ve konuşma terapistine başvur.

---

## Temel Kitaplık

Tam liste ve kategoriler için [`kaynaklar/tum-kaynaklar.md`](kaynaklar/tum-kaynaklar.md) dosyasına bakın. Başlıca başucu kitapları:

- Nüzhet Şenbay — *Söz ve Diksiyon Sanatı*
- Nüzhet Şenbay — *Alıştırmalı Diksiyon Sanatı*
- Suat Taşer — *Konuşma Eğitimi*
- Can Gürzap — *Konuşan İnsan*
- Emin Özdemir — *Güzel ve Etkili Konuşma Sanatı*
- Necip Üçok — *Genel Fonetik*

---

## Katkı ve Lisans

Katkılar özellikle şu alanlarda memnuniyetle karşılanır:

1. `veri/tekerlemeler.json` için yeni ses grubu kayıtları (geleneksel tekerleme veya özgün çalışma cümlesi olduğunu `tur` alanında belirterek).
2. `05-hitabet-ve-okuma/` altında telifsiz / kamu malı sesli okuma metinleri.
3. Yöresel sesletimden standart Türkçeye geçişe dair gözlem ve egzersiz notları.
4. `araclar/pratik_sayaci.py` için bağımlılıksız iyileştirmeler (ör. günlük takip kaydı veya CSV dışa aktarma).

Pull Request açmadan önce metinlerin telif durumunu kontrol edin ve `python araclar/pratik_sayaci.py dogrula` ile veri setinin geçerliliğini doğrulayın.

- **Kod ve betikler (`araclar/`):** MIT Lisansı
- **Eğitim metinleri ve veri setleri (`.md`, `.json`):** Creative Commons Atıf-AynıLisanslaPaylaş 4.0 Uluslararası (CC BY-SA 4.0)

Ayrıntılar için [`LICENSE`](LICENSE) dosyasına bakın.
