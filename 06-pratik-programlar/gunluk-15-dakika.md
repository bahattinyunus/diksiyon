# Günlük 15 Dakikalık Diksiyon Rutini

Amaç hız değil, ses netliği ve alışkanlık sürekliliğidir.

| Süre | Aşama | Uygulama |
| :--- | :--- | :--- |
| **0–3 dk** | Diyafram nefesi | Omuzlar sabit; burundan 4 sn al, 4 sn tut, kontrollü `sss` ile 8 sn ver (5–6 tur). |
| **3–6 dk** | Gevşeme ve ısınma | Çene bırakma, dudak titretme (`brrr`), dil ucuyla üst-alt damak ve diş çevresi tarama. |
| **6–10 dk** | Artikülasyon ve tekerleme | `pratik_sayaci.py tekerleme --adet 3` ile 3 kayıt seç. 3 geçiş kuralıyla oku (yavaş → doğal → kayıt). |
| **10–14 dk** | Sesli okuma + kayıt | Yaklaşık 150–200 kelimelik bir paragrafı önce sessiz gözden geçir (durak ve vurguları işaretle), ardından kaydederek oku. |
| **14–15 dk** | Dinleme ve tek not | Kaydı tek sefer dinle. En belirgin **tek bir** düzeltme noktasını günlüğe yaz. |

## Hızlı Komutlar

```bash
# 1. Diyafram nefesi
python araclar/pratik_sayaci.py nefes --al 4 --tut 4 --ver 8 --tur 5

# 2. Günün tekerlemeleri
python araclar/pratik_sayaci.py tekerleme --adet 3

# 3. Okuma süresi kontrolü
python araclar/pratik_sayaci.py okuma 05-hitabet-ve-okuma/ornek.md --hiz 130
```

## Hızlı Kontrol Soruları

- Cümleyi nefessiz kaldığım yerde mi, yoksa anlamın bittiği yerde mi böldüm?
- Son eklerde (`-yor`, `-acak`, `-miştir`, `-ları`) hece yuttum mu?
- Hızlandıkça sesim tekdüzeleşti mi?
- `ğ`, açık/kapalı `e` ve ince `l` sesleri doğal ve temiz çıktı mı?

---

İleri: [30 Günlük Plan →](30-gunluk-plan.md) · [Değerlendirme Rubriği →](degerlendirme-rubrigi.md)
