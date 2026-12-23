# Kamu Malı Sesli Okuma Antolojisi (Vikikaynak)

Bu modül, **Türkçe Vikikaynak** üzerinden canlı olarak çekilen ve **1955 öncesi vefat etmiş** şair/yazarlara ait kamu malı eserlerin diksiyon çalışmalarında nasıl kullanılacağını açıklar. Tüm eserler ve doğrudan kaynak bağlantıları [`veri/kamu_mali_antoloji.json`](../veri/kamu_mali_antoloji.json) dosyasında tutulur.

```bash
# Antolojiden rastgele 1 eser getir
python araclar/pratik_sayaci.py metin --antoloji

# Sadece düz yazı eserlerinden getir
python araclar/pratik_sayaci.py metin --antoloji --tur duzyazi
```

## Dönem ve Yazarlara Göre Çalışma Odağı

| Yazar / Şair | Dönem | Tür | Diksiyon Odağı |
| :--- | :--- | :--- | :--- |
| **Yunus Emre** | 13.–14. yy | Şiir | Hece ölçüsü, yalın ünlüler ve yumuşak `ğ` uzaması |
| **Karacaoğlan** | 17. yy | Şiir | Koşma ezgisi, tekrarlarda şiddet değişimi |
| **Pir Sultan Abdal** | 16. yy | Şiir | Nefes desteği ve dize sonu akıcılığı |
| **Fuzûlî / Bâkî** | 16. yy | Şiir | Uzun ünlüler, ince `k/l` ve klasik ritim |
| **Dadaloğlu** | 19. yy | Şiir | Epik vurgu, güçlü rezonans ve ünsüz atakları |
| **Namık Kemal** | 19. yy | Şiir | Hitabet coşkusu ve keskin anlam durakları |
| **Tevfik Fikret** | 19.–20. yy | Şiir | Anjambman (dizeden dizeye anlam taşması) yönetimi |
| **Ömer Seyfettin** | 20. yy başı | Düz yazı | Anlatı temposu (~130 k/dk) ve diyalog geçişi |
| **Ziya Gökalp** | 20. yy başı | Şiir | Net hece vurgusu ve öğretici tonlama |
| **Ahmet Haşim** | 20. yy başı | Şiir | Müzikal ezgi, ağır tempo (~110 k/dk) ve yumuşak ünsüzler |
| **Mehmet Âkif Ersoy** | 20. yy başı | Şiir | Konuşma dili doğallığı ve uzun soluk planlaması |
| **Orhan Veli Kanık** | 20. yy (ö. 1950) | Şiir | Günlük konuşma ritmi ve ölçülü ironi |

## 3 Adımlı Klasik Metin Çalışma Yöntemi

1. **Anlamı öncele:** İlk okumayı sessiz yap; her dörtlük veya paragrafın ana duygusunu tek kelimeyle yaz.
2. **Durakları mekanikten kurtar:** Hece şiirinde her `4+4` veya `6+5` kesimini makine gibi bölme; anlamın aktığı yerde dizeyi bağla.
3. **Tempo ve kayıt:** Eserin `hedef_hiz` değerine göre kaydet (`110–130 k/dk`) ve `analiz` komutuyla `ğ`, `^` ve ulama noktalarını incele.

> *Telif notu:* Tüm eserler kamu malı kapsamındaki 1955 öncesi vefat etmiş yazarlardan ve Türkçe Vikikaynak'tan (`tr.wikisource.org`) derlenmiştir. Veri setini yeniden güncellemek için `python araclar/veri_cek.py --yalniz-antoloji` çalıştırılabilir.

---

← [Haber, Belgesel ve Şiir Metinleri](haber-ve-siir-metinleri.md) · İleri: [Mülakat ve Mikrofon Rehberi →](mulakat-ve-mikrofon-rehberi.md)
