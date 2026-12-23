# Haber, Belgesel ve Şiir Okuma Metinleri

Bu antoloji, farklı metin türlerinde **tempo, durak, vurgu ve ezgi** geçişlerini çalışmak için hazırlandı. Metinlerde yer alan işaretler:

- `/` → Kısa anlam durağı (~0,5 sn)
- `//` → Uzun durak / düşünce geçişi (~1–1,5 sn)
- `‿` → Ulama
- **`kalın`** → Cümlenin çekirdek vurgusu

---

## 1. Haber Bülteni Metinleri (Özgün)

### Metin A — Bilim ve Teknoloji (Hedef: ~135 kelime/dk)

> Açık kaynaklı yapay zekâ ve dil teknolojileri alanında çalışan araştırmacılar, / Türkçe konuşma tanıma sistemlerinde **sesletim çeşitliliğini** ölçen yeni bir veri kümesi yayımladı. // Çalışmada, / farklı bölgelerden katılımcıların okuduğu binlerce cümle / hem standart söyleyiş hem de doğal konuşma hızı açısından **karşılaştırıldı**. // Uzmanlar, / açık erişimli dil verilerinin artmasının / eğitim ve erişilebilirlik araçlarını doğrudan **güçlendireceğini** vurguluyor. //

**Çalışma notu:** `araştırmacılar`, `çeşitliliğini`, `karşılaştırıldı`, `güçlendireceğini` gibi uzun sözcüklerde son heceleri düşürmeden, nesnel bir tonla oku.

### Metin B — Kültür ve Şehir (Hedef: ~130 kelime/dk)

> Kent kütüphanelerinde başlatılan **sesli okuma atölyeleri**, / her yaştan katılımcıyı hafta sonları bir araya getiriyor. // Katılımcılar, / klasik eserlerden seçilen bölümleri / nefes, durak ve vurgu kurallarına dikkat ederek **topluluk önünde** okuyor. // Atölye yürütücüleri, / düzenli sesli okumanın yalnızca diksiyonu değil, / dinleme ve **anlama becerisini** de geliştirdiğini belirtiyor. //

---

## 2. Belgesel / Anlatı Metni (Hedef: ~115–125 kelime/dk)

Belgesel anlatımında haber diline göre biraz daha **sıcak tını**, daha **geniş duraklar** ve betimleyici sözcüklerde yumuşak renk değişimleri kullanılır.

> Anadolu'nun iç yaylalarında / rüzgâr yalnızca toprağı değil, / insanların **sesini** de biçimlendirir. // Geniş ufuklara karşı konuşan çobanlar, / dağ yankılarını dinleyen ozanlar / ve akşam‿sohbetlerinde masal anlatan yaşlılar, / sözü yalnızca bir bilgi aracı olarak değil, / **canlı bir emanet** olarak taşımıştır. // Bugün mikrofonların ve ekranların çağında / değişen tek şey araçlardır; / dinleyicinin aradığı ise hâlâ aynı: / **samimi, duru ve anlaşılır** bir ses. //

---

## 3. Kamu Malı Klasik Türk Şiiri Seçkisi

### A. Yunus Emre — Söz Üzerine (Hece Ölçüsü, 8'li)

> Keleci bilen kişinin /
> Yüzünü **ağ** ede bir söz. //
> Sözü pişirip diyenin /
> İşini **sağ** ede bir söz. //
>
> Söz ola kese **savaşı**, /
> Söz ola bitire **başı**, /
> Söz ola ağulu **aşı**, /
> Bal ile **yağ** ede bir söz. //

**Çalışma notu:** `ağ`, `sağ`, `yağ` sözcüklerindeki `ğ` sesini gırtlaktan sertleştirmeden uzun `aa` (`aa`, `saa`, `yaa`) biçiminde söyle.

### B. Karacaoğlan — Koşma (Hece Ölçüsü, 11'li)

> İncecikten bir **kar** yağar, /
> Tozar Elif, / **Elif** diye. //
> Deli gönül **abdal** olmuş, /
> Gezer Elif, / **Elif** diye. //
>
> Elif'in uğru **nakışlı**, /
> Yavru balaban **bakışlı**, /
> Yayla çiçeği **kokuşlu**, /
> Kokar Elif, / **Elif** diye. //

**Çalışma notu:** Tekrarlanan *"Elif, Elif diye"* dizelerinde her tekrar aynı şiddette okunmamalı; ikinci *"Elif"* biraz daha yumuşak ve içten tonlanmalıdır.

### C. Pir Sultan Abdal — Nefes (Hece Ölçüsü, 8'li)

> Gelin canlar **bir** olalım, /
> Münkire kılıç **çalalım**, /
> Hüseyn'in kanın **alalım**, /
> Tevekkeltü **teâlallah**. //

*(Not: Dize içi durakları `4 + 4` mekanik bölmesine zorlamadan, anlam bütünlüğüne göre akıcı biçimde oku.)*

---

## 4. Kendi Metnini Hazırlama ve Süre Ölçme

1. Beğendiğin 150–250 kelimelik bir paragrafı yeni bir `.txt` veya `.md` dosyasına kaydet.
2. Önce sessiz okuyup `/`, `//` ve **`kalın`** vurguları ekle.
3. Hedef süreyi hesapla:

```bash
python araclar/pratik_sayaci.py okuma 05-hitabet-ve-okuma/ornek.md --hiz 130
```

4. Kronometre açarak kaydet ve gerçek sürenle hedef süreyi karşılaştır.

---

← [Sunum ve İkna Akışı](sunum-ve-ikna-akisi.md) · İleri: [Günlük 15 Dakika Rutini →](../06-pratik-programlar/gunluk-15-dakika.md)
