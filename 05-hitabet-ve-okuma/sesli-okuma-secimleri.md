# Sesli Okuma Seçimleri ve Hitabet Pratiği

Bu modül, nefes, artikülasyon ve vurgu becerilerini gerçek konuşma türlerine aktarmak için hazırlandı. Her metinde **amaç**, **durak işaretlemesi** (`/` kısa durak, `//` uzun durak, `‿` ulama, **`kalın`** anahtar vurgu) ve **kayıt sonrası kontrol noktaları** yer alır.

---

## 1. Haber Dili (Nesnel, Dengeli, Net)

Haber metinlerinde aşırı duygu yüklemesi yapılmaz; temel hedef bilgiyi doğru durak, net ek telaffuzu ve dengeli tempo (~130–140 kelime/dk) ile aktarmaktır.

> **Alıştırma Metni (Özgün)**
>
> Meteoroloji Genel Müdürlüğü, / hafta sonu itibarıyla / kuzey ve iç kesimlerde / hava sıcaklıklarının **mevsim normallerinin altına** düşeceğini bildirdi. // Yapılan değerlendirmelere göre / özellikle sabah‿erken saatlerde / yüksek kesimlerde **sis ve buzlanma** bekleniyor. // Yetkililer, / şehirlerarası yollara çıkacak sürücülerin / hız sınırlarına uymalarını / ve kış lastiği kontrolünü **ihmal etmemelerini** istedi. //

**Kontrol noktaları:**
- `düşeceğini`, `bekleniyor`, `etmemelerini` sözcüklerindeki son heceler yutuldu mu?
- `sabah‿erken` geçişinde ulama doğal kuruldu mu?
- Virgüllerde (`/`) yarım saniye, noktalarda (`//`) tam nefes/anlam durağı verildi mi?

---

## 2. Edebî Düz Yazı (Betimleme ve Ezgi Çeşitliliği)

Edebî metinlerde hız, cümlenin duygusuna göre hafifçe esner. Virgüllerle sıralanan ayrıntılarda ses düzleşmemeli, her ögeye kendi rengi verilmelidir.

> **Alıştırma Metni (Özgün)**
>
> Sabahın ilk ışıkları / taş avlunun duvarlarına vurduğunda / sokak henüz **uyanamamıştı**. // Uzaktan gelen bir fırın kokusu, / pencere pervazına konan güvercinlerin **kanat sesi** / ve çaydanlıktan yükselen ince buhar / güne yavaşça biçim veriyordu. // İnsan böylesi anlarda / acele etmenin değil, / **durup dinlemenin** değerini hatırlıyor. //

**Kontrol noktaları:**
- Sıralı ögelerde (*fırın kokusu, kanat sesi, ince buhar*) her biri aynı tonda mı okundu, yoksa hafif yükseliş-iniş kuruldu mu?
- Son cümlede tempo hafifçe yavaşlatılıp anlam derinleştirildi mi?

---

## 3. Şiir ve Ritim (Kamu Malı Klasik Metin)

Şiir okurken vezin/ölçüye mekanik biçimde vurgu yapmak (*ta-ta-TAAA*) doğallığı bozar. Anlam akışını bozmadan dize sonlarında ölçülü bir nefes aralığı bırakılır.

> **Yunus Emre (Kamu Malı)**
>
> İlim / ilim bilmektir, /
> İlim / **kendin** bilmektir. //
> Sen kendini bilmezsin, /
> Ya nice **okumaktır**? //
>
> Okumaktan murat ne? /
> Kişi **Hakk'ı** bilmektir. //
> Çün okudun bilmezsin, /
> Ha bir kuru **emektir**. //

**Kontrol noktaları:**
- Soru dizelerinde (*Ya nice okumaktır?*, *Okumaktan murat ne?*) soru ezgisi abartısız kuruldu mu?
- `bilmektir` ve `okumaktır` sonlarındaki `-tir` eki temiz çıkarıldı mı?

---

## 4. Doğaçlama Sunum ve İkna Akışı

Hazırlıksız konuşmalarda dolgu seslerin (`eee, şey, yani`) en büyük nedeni zihnin **yapısız** kalmasıdır. Aşağıdaki iki çerçeve (Stanford GSB / Matt Abrahams yaklaşımıyla uyumlu) 60–90 saniyelik net bir akış kurmanı sağlar:

### Şablon A: Problem → Çözüm → Fayda
1. **Problem (15–20 sn):** Karşılaşılan somut sorunu tek cümlede tanımla.
2. **Çözüm (30–40 sn):** Önerdiğin yaklaşımı 2–3 net adımla açıkla.
3. **Fayda (15–20 sn):** Bu çözümün dinleyiciye ne kazandıracağını vurgula.

### Şablon B: Ne? → Neden Önemli? → Şimdi Ne?
1. **Ne? (20 sn):** Konu, karar veya bulgu nedir?
2. **Neden Önemli? (30 sn):** Dinleyici bunu neden umursamalı?
3. **Şimdi Ne? (20 sn):** Bir sonraki somut adım ne olmalı?

### 2 Dakikalık Sunum Kontrol Listesi
- İlk 10 saniyede dik duruş, göz teması ve kontrollü bir nefesle başla.
- Her ana fikir arasında 1 saniyelik sessiz durak bırak.
- Cümle sonlarını aşağı indir; soru sormuyorsan sesini yukarıda asılı bırakma.
- Kapanışta "evet, bu kadardı" yerine ana mesajı tek net cümleyle toparla.

---

## 5. Başlangıç ve Final Ölçüm Metni

Haftalık ilerlemeni ölçmek için [`ornek.md`](ornek.md) dosyasını kullan ve hedef süreyi hesapla:

```bash
python araclar/pratik_sayaci.py okuma 05-hitabet-ve-okuma/ornek.md --hiz 130
```

---

← [Konuşma Kusurları](../04-konusma-kusurlari/hata-teshis-ve-duzeltme.md) · İleri: [Günlük 15 Dakika Rutini →](../06-pratik-programlar/gunluk-15-dakika.md)
