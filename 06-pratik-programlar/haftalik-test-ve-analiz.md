# Haftalık Test ve Metin Analizi Protokolü

Diksiyon gelişimini tahmine değil, **ölçülebilir haftalık verilere** dayandırmak için bu kısa protokolü her hafta sonu (toplam 20 dakika) uygula.

## Haftalık 4 Adımlı Ölçüm

1. **Sınav (5 dk):** 15 soruluk rastgele bir diksiyon sınavı çöz ve yanlış yaptığın kategoriyi not et:
   ```bash
   python araclar/pratik_sayaci.py sinav --adet 15
   ```
   *(Aynı testi [Web Çalışma Stüdyosu](../uygulama/index.html) **Diksiyon Sınavı** sekmesinde de çözebilirsin.)*

2. **Telaffuz Tekrarı (5 dk):** Zayıf çıktığın kategoriden 5 sözcüğü yüksek sesle kaydet:
   ```bash
   python araclar/pratik_sayaci.py sozluk --kategori ince-l --rastgele --adet 5
   ```

3. **Metin Analizi ve Kayıt (7 dk):** Haftanın okuma metnini önce analiz et, ardından hedef sürede kaydet:
   ```bash
   python araclar/pratik_sayaci.py analiz 05-hitabet-ve-okuma/ornek.md
   python araclar/pratik_sayaci.py metin --tur haber --isaretli
   ```

4. **Rubrik ve Günlük Kaydı (3 dk):** [`degerlendirme-rubrigi.md`](degerlendirme-rubrigi.md) üzerinden 6 ölçütü puanla ve tek düzeltme notuyla günlüğe yaz:
   ```bash
   python araclar/pratik_sayaci.py gunluk --sure 20 --puan 24 --grup ince-l --not "Kontrolü ve protokolü ince l"
   python araclar/pratik_sayaci.py gunluk --ozet
   ```

## Haftalık Takip Tablosu

| Hafta | Sınav (/15) | En Zayıf Kategori | Rubrik (/30) | Konuşma Hızı (k/dk) | Dolgu Ses (/dk) | Odak Hedefi |
| :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |

---

← [Öz Değerlendirme Rubriği](degerlendirme-rubrigi.md) · İleri: [Tüm Kaynaklar →](../kaynaklar/tum-kaynaklar.md)
