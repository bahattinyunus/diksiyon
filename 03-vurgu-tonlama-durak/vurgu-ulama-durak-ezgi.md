# Vurgu, Ulama, Durak ve Ezgi

## 1. Sözcük Vurgusu

Türkçede temel kural olarak vurgu **son hecededir**: *kitáp, okuldá, geleceklerdír, öğrenciyím*. Ancak çok sayıda önemli istisna vardır:

| İstisna Grubu | Kural Eğilimi | Örnekler (`´` = güçlü hece) |
| :--- | :--- | :--- |
| **Yer adları** | Genellikle ilk veya sondan önceki hece | *Ánkara, İstánbul, İzmír, Trábzon, Tórbalı* (≠ *torbalí* "torbası olan") |
| **Pekiştirme sıfatları** | İlk hece / pekiştirme ön eki | *kípkırmızı, sápasağlam, tértemiz, búmbuz* |
| **Zarf ve bağlaçlar** | Çoğunlukla ilk hece | *yálnız, şímdi, áncak, bélki, hátta, lákin* |
| **Olumsuzluk eki (`-ma/-me`)** | Olumsuzluktan hemen önceki hece | *gélme, okúmuyor, bilmíyoruz* |
| **Soru eki (`mı/mi`)** | Soru ekinden önceki hece | *gelír mi?, anladín mı?* |
| **`de / da` bağlacı** | Bağlaçtan önceki sözcük/hece | *sén de gel, búnu da al* |
| **Eş yazılışlı sözcükler** | Anlam ayrımına göre | *yázın* (mevsimde) ≠ *yazín* (siz yazın); *kázma* (alet) ≠ *kazmá* (eylem) |

---

## 2. Cümle Vurgusu

Türkçede dinleyicinin dikkatini çekmek istediğiniz yeni bilgi genellikle **yükleme en yakın** konuma taşınır ve tonlamayla belirginleştirilir:

- *Ali yarın **Ankara'ya** gidiyor.* → Nereye?
- *Ali Ankara'ya **yarın** gidiyor.* → Ne zaman?
- *Ankara'ya yarın **Ali** gidiyor.* → Kim?

**Alıştırma:** Aynı cümleyi üç farklı anlama gelecek şekilde seslendir ve kaydet. Dinlerken yalnızca vurgunun değişip değişmediğini kontrol et.

---

## 3. Ulama (Bağlama)

Ünsüzle biten bir sözcük, ünlüyle başlayan bir sözcüğe **arada noktalama veya anlam durağı yoksa** bağlanır:

- *benim evim* → `be-ni-me-vim`
- *bir adım önde* → `bi-ra-dı-mön-de`
- *akşam oldu* → `ak-şa-mol-du`
- *gelip oturduk* → `ge-li-po-tur-duk`

**Ne zaman ulama YAPILMAZ?**
- İki sözcük arasında noktalama (virgül, noktalı virgül, nokta) varsa: *Çocuk, elindeki kitabı kapattı.*
- Anlam bütünlüğü durak gerektiriyorsa.
- Şiirde veya vurguda özel kesme hedefleniyorsa.

**Alıştırma:** Aşağıdaki cümlelerde ulama yerlerini `‿` ile işaretle, sonra kaydederek oku:

> Akşam‿olunca bütün‿ev‿ışıklarını yaktık. // Kitap‿artık‿elimde, / ama vaktim yok. //

---

## 4. Durak İşaretleme Tekniği

Uzun metinleri sesli okumadan önce kurşun kalemle (veya Markdown kopyasında) şu işaretleri koy:

- `/` → Kısa durak (yaklaşık yarım saniye; virgül veya öbek sınırı)
- `//` → Uzun durak (yaklaşık 1–1,5 saniye; nokta, paragraf veya düşünce dönüşü)
- **`kalın`** → Cümlenin anahtar vurgulu sözcüğü
- `‿` → Ulama

**Örnek:**
> İyi bir konuşmacı / yalnızca doğru harfleri çıkaran kişi **değildir**. // Dinleyicisine düşünme payı **bırakan**, / nefesini **anlama göre** bölen / ve gereksiz sözleri **eleyen** kişidir. //

---

## 5. Kısaltmaların Doğru Söylenişi

TDK yazım kurallarına göre kısaltmalara getirilen ekler, kısaltmanın **son harfinin okunuşuna** uyar (*TDK'ye* → "te-de-ke-ye"):
- *TBMM'ye, TDK'nin, ODTÜ'de, TÜBİTAK'ın*
- `birlik` kelimesiyle biten kısaltmalarda söyleyişte yumuşama normaldir: *ÇUKOBİRLİK'e* → `ÇUKOBİRLİĞE`.

---

## 6. Tempo ve Ezgi Dengesi

- Tekdüze (*monoton*) okumayı kırmak için her cümlede **başlangıç–doruk–iniş** eğrisi oluştur.
- Bildirme cümlelerinin sonunda ses hafifçe aşağı iner; soru cümlelerinde anlam yüklenen sözcükte yükselir.
- Her cümleyi soru sorar gibi yukarıda bitirmek (*uptalk*) güven duygusunu zayıflatır.
- Anlaşılır bilgilendirici konuşma için genellikle **dakikada ~120–140 kelime** aralığı iyi bir başlangıç bandıdır. Ölçmek için:

```bash
python araclar/pratik_sayaci.py okuma 05-hitabet-ve-okuma/ornek.md --hiz 130
```

---

← [Tekerleme Ses Grupları](../02-tekerlemeler/ses-gruplari-rehberi.md) · İleri: [Konuşma Kusurları →](../04-konusma-kusurlari/hata-teshis-ve-duzeltme.md)
