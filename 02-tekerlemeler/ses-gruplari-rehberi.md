# Tekerleme Ses Grupları Rehberi

Tekerlemeler hız yarışı değil, **kas hafızası** ve **temiz geçiş** çalışmasıdır. Tüm **160 kayıt** (16 ses grubu, 3 zorluk düzeyi) [`veri/tekerlemeler.json`](../veri/tekerlemeler.json) dosyasında grup, tür, odak ve yaygın hata bilgisiyle tutulur.

```bash
# Tüm grupları ve kayıt sayılarını gör
python araclar/pratik_sayaci.py gruplar

# Bir gruptan rastgele 2 kayıt getir
python araclar/pratik_sayaci.py tekerleme --grup ince-k-g --adet 2
```

## 3 Geçiş Kuralı

1. **Yavaş ve abartılı:** Her heceyi eşit netlikte ve abartılı dudak-çene hareketiyle oku.
2. **Orta ve doğal:** Abartıyı bırak, olağan konuşma hızında ritim bozmadan tekrarla.
3. **Kayıt ve kontrol:** Üçüncü geçişi kaydet; hızlandığında hangi sesin düştüğünü işaretle.

> Hız yalnızca üç geçişte de hiçbir hece düşmediğinde artırılır. Hızlandığında bir ses kayboluyorsa bir önceki hıza geri dön.

## 16 Ses Grubu (Her Grupta 10 Kayıt)

| Grup | Sesler | Çıkış Yeri | Odak | Örnek |
| :--- | :--- | :--- | :--- | :--- |
| `b-p-m` | b, p, m | Çift dudak | Dudak patlamalıları ve genizsi `m` | *Bir berber bir berbere...* |
| `f-v` | f, v | Diş–dudak | Hava sızıntısını sınırlama | *Fırtınalı vakitlerde verimli fikirler...* |
| `d-t` | d, t, n | Dil ucu–diş yuvası | Dil ucu atakları | *Dal tartar kartal kalkar...* |
| `s-s` | s, ş, z | Diş yuvası / ön damak | `s` ve `ş` ayrımı | *Şu köşe yaz köşesi...* |
| `c-c` | c, ç, j | Ön damak | `ç` netliği ve ince `k` | *Çatalca'da topal çoban...* |
| `j-z` | j, z | Ön damak / diş yuvası | Ötümlü sürtünmeliler (`j`/`z`) | *Jale, garajın yakınındaki...* |
| `n-m-y` | n, m, y | Geniz / ön damak | Geniz rezonansı ve yarı ünlü `y` | *Yeni yılın yağmurlu günlerinde...* |
| `k-g-r` | k, g, r | Art damak / dil ucu | Art damak patlamalıları ve `r` | *Kırk kırık küp...* |
| `ince-k-g` | ince k, g, `^` | Ön damak | Düzeltme işareti ve incelme | *Kâğıt üzerindeki hikâye...* |
| `r` | r | Dil ucu | Hece sonu `r` ve abartısız titreşim | *Ressam Recep...* |
| `l` | l (kalın/ince) | Diş yuvası / ön damak | TDK standart ince/kalın `l` | *Protokolü kabul edilen kontrol...* |
| `yumusak-g` | ğ | — | Ünlü uzaması ve `y` geçişi | *Yağmur yağarken dağa değil...* |
| `h` | h | Gırtlak | `h` sesini düşürmeme | *Üç tunç tas has hoş haşhaş.* |
| `unlu` | 8 ünlü | — | Çene açıklığı ve dudak yuvarlaklığı | *Ördek, ürkek, örtük...* |
| `uzun` | Çok heceli sözcükler | — | Ek zincirlerinde hece yutmama | *Çekoslovakyalılaştıramadıklarımızdan mısınız?* |
| `ulama-durak` | Ulama ve durak | — | Virgül durağı ve doğal bağlama | *Dün akşam evin önünde...* |

## Önerilen Çalışma Sırası

```mermaid
flowchart LR
    A["unlu"] --> B["b-p-m / f-v"]
    B --> C["d-t / l / r / n-m-y"]
    C --> D["s-s / c-c / j-z"]
    D --> E["k-g-r / ince-k-g / h"]
    E --> F["yumusak-g"]
    F --> G["uzun / ulama-durak"]
```

Ünlülerle başlamak çeneyi ve dudakları ısıtır; dudak sesleri en görünür ve kontrol edilebilir olanlardır; dil ucu, damak ve gırtlak sesleri giderek daha arka ve görünmez bölgelere ilerler. `ğ`, uzun sözcükler ve ulama/durak geçişleri tüm sistem ısındıktan sonra çalışılır.

## Kendi Tekerlemeni Yazma

1. Hedef sesi seç (ör. `ş`).
2. O sesi 3 farklı konumda içeren sözcükler bul: başta (*şişe*), ortada (*köşe*), sonda (*kış*).
3. Bir karşıt ses ekle (ör. `s`) ve sözcükleri yan yana getir (*su şişesi*).
4. Anlamlı ve kısa bir cümle kur; ritim için tekrar kullan.
5. `veri/tekerlemeler.json` dosyasına `"tur": "calisma-cumlesi"` ile ekle ve Pull Request aç.

---

← [TDK Telaffuz Rehberi](../01-artikulasyon/telaffuz-ve-tdk-rehberi.md) · İleri: [Vurgu, Ulama, Durak →](../03-vurgu-tonlama-durak/vurgu-ulama-durak-ezgi.md)
