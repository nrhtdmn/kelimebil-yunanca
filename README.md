# KelimeBil · Yunanca

Türkçe konuşanlar için DEHB dostu Yunanca kelime öğrenme uygulaması. Tek bir `index.html` dosyasından oluşur, sunucu gerektirmez.

## Öğrenme akışı
1. **Flashcard:** Kelime, okunuşu, anlamı, örnek cümle ve eş/zıt anlamlar
2. **Çoktan seçmeli:** 4 şık; yanlış şıklar aynı türden seçilir
3. **Yazma testi:** Türkçe anlamı yazarsın (Ayarlar'dan katı ya da esnek mod)

Bir deste bitince kelimeleri aralıklı tekrar programına alınır: 1 → 2 → 4 → 7 → 14 → 30 gün.

## Ek modlar
- **🎯 Cümle Tamamla:** Örnek cümledeki boşluğa doğru Yunanca kelimeyi seçersin.
- **🧩 İnatçı:** 3 kez yanlış yaptığın kelimeler toplanır.
- **🔁 Desteler:** Tamamladığın desteleri tekrar çalışırsın.

## Gramer (`gramer.json`)
**📐 Gramer** sekmesinde A1'den C2'ye 38 ünite ve 126 konu var. Açıklamalar Türkçe. Her konuda şunlar bulunur:
- Kısa açıklama ve çekim tabloları
- Sesli dinlenebilen örnek cümleler (okunuş + Türkçe)
- 💡 ipucu ve ⚠️ sık yapılan hata kutuları
- Yayınlandıysa 🎬 video dersi. Liste `https://www.yunancaokulu.com/video-dersler/youtube.json` dosyasından okunur; yeni video için bu depoda değişiklik gerekmez.
- 2–4 soruluk mini test

Testte en az %60 doğru yapınca konu tamamlanmış sayılır. "Devam et" düğmesi ilk bitmemiş konuyu açar ve arama kutusu bütün konu içeriğinde arar. Gramer ilerlemesi de kelime ilerlemesiyle birlikte, her profil için ayrı kaydedilir.

| Seviye | Üniteler | Konu |
|---|---|---|
| A1 | Ses ve yazı, isim ve artikeller, fiile giriş, zamirler, sıfat ve sayılar, basit cümle | 26 |
| A2 | Haller, geçmiş zaman, gelecek ve dilek kipi, emir, zayıf zamirler, karşılaştırma ve zarflar, -ομαι fiilleri | 24 |
| B1 | Bileşik zamanlar, koşul cümleleri, ilgi cümleleri, bağlaçlar, ortaçlar, belirsiz/dönüşlü zamirler, ileri çekim, dolaylı anlatım | 25 |
| B2 | Edilgen çatı, kipler ve kiplik, ileri edatlar, kelime türetme, metin ve söylem, koşul bağlaçları, artikel kullanımı | 22 |
| C1 | Resmî isim ve fiil biçimleri, ileri ortaçlar, resmî üslup, cümle öğeleri, zaman ve kip incelikleri, yazım kuralları | 17 |
| C2 | Eski Yunancanın mirası, Katharevousa ve dil sorunu, üslup ve söz sanatı, ince anlam farkları, ağızlar ve çok vurgulu yazım | 12 |

İçerik `araclar/gramer/a1.md` … `c2.md` dosyalarında yazılır ve şu komutla derlenir:

```powershell
python araclar/gramer.py gramer.json
```

Dosya biçimi `araclar/gramer.py` dosyasının başında anlatılıyor. Betik her konuda özet, en az 2 örnek ve en az 2 soru olup olmadığını; her sorunun tek doğru şıkkı olup olmadığını; okunuşlarda Yunan harfi kalıp kalmadığını denetler.

## Kelime listesi (`kelimeler.json`)
A1'den C2'ye kadar 333 deste × 15 = 4995 kelime. Her kelimenin örnek cümlesi ve Türkçe çevirisi var.

| Seviye | Deste | Kelime |
|---|---|---|
| A1 | 40 | 600 |
| A2 | 53 | 795 |
| B1 | 67 | 1005 |
| B2 | 73 | 1095 |
| C1 | 60 | 900 |
| C2 | 40 | 600 |

İsimler artikeliyle birlikte verilir (`η θάλασσα`, `ο δρόμος`, `το σπίτι`). Böylece kelimenin cinsiyeti de öğrenilir.

Her kelimenin alanları:

| Alan | Açıklama |
|---|---|
| `word` | Yunanca kelime (isimlerde artikelle birlikte) |
| `phonetic` | Latin harfleriyle okunuşu, vurgulu hece işaretli |
| `meaning` | Türkçe anlam; virgülle ayrılan her anlam doğru cevap sayılır |
| `pos` | Tür: `i.` isim, `f.` fiil, `s.` sıfat, `zf.` zarf, `zm.` zamir, `ed.` edat, `bağ.` bağlaç, `ünl.` ünlem |
| `example`, `exampleTr` | Örnek cümle ve Türkçesi. Cümle kelimeyi **aynen** içermelidir; Cümle Tamamla modu buna dayanır. |
| `syn`, `ant` | İsteğe bağlı eş ve zıt anlamlar |

Uygulama kelimeleri ilk açılışta `kelimeler.json` dosyasından yükler. Sonraki açılışlarda dosyada yeni kelime varsa altta bir uyarı çıkar. **Güncelle** dersen yeni kelimeler eklenir ve öğrendiğin kelimelerin ilerlemesi (tekrar adımı, sonraki tekrar tarihi, yanlış sayısı, notlar) korunur. Tamamladığın desteler tamamlanmış kalır, kendi eklediğin kelimeler silinmez. Aynı işlem Ayarlar → Veri → Kelime listesini güncelle ile de yapılabilir. Güncellemeden önceki durum yedeklenir; Ayarlar → Kelime Dosyaları → **Son toplu değişikliği geri al** ile dönülebilir.

## Profiller, kayıt ve tema
- **Sunucu yok.** Bütün veriler yalnız bu cihazda, tarayıcının IndexedDB deposunda (`kelimebil_gr`) durur. Tarayıcı verisini silersen ilerleme de gider; ara sıra Ayarlar → Veri → **Dışa aktar** ile JSON yedeği al.
- **Profiller.** Sağ üstteki profil düğmesinden yeni profil eklenir, ad ve simge değiştirilir, silinir. Her profilin kelimeleri, desteleri, gramer ilerlemesi ve istatistikleri ayrıdır. Birden fazla profil varsa uygulama açılışta "Kim çalışıyor?" diye sorar. İlk profil eski kayıt anahtarını (`gr_kelime_v1`) kullanır; önceki sürümün localStorage verisi ilk açılışta otomatik taşınır.
- **Uygulamayı yükle.** Ayarlar'ın en üstündeki **Yükle** düğmesi, tarayıcı destekliyorsa (Chrome, Edge, Android) yükleme penceresini açar; desteklemiyorsa (iPhone Safari, Mac Safari) adım adım ne yapılacağını gösterir. `sw.js` uygulamanın internetsiz de açılmasını sağlar. Yükleme yalnız web adresinden (https veya localhost) açıldığında çalışır, dosyaya çift tıklayınca çalışmaz.
- **Tema.** Üstteki 🌙/☀️ düğmesi koyu ve açık tema arasında geçer. Ayarlar → Görünüm'de "Cihaza göre" de seçilebilir.

## Excel / CSV'den kelime yükleme
Kelimeler sekmesinde **⬆ Yükle** (ya da Ayarlar → Kelime Dosyaları → Yükle):
1. **Excel örneği** veya **CSV örneği** indir. Sütunlar: `kelime`, `okunuş`, `anlam`, `tür`, `örnek`, `örnek_tr`, `eş`, `zıt`, `not`, `deste`, `seviye`. Yalnız `kelime` ve `anlam` zorunlu; eş ve zıt anlamlar `;` ile ayrılır. Başlık satırı yoksa sütunlar bu sırayla okunur.
2. Dosyayı seç (.xlsx, .csv, .tsv, .txt). CSV'de `;`, `,` veya sekme ayracı kendiliğinden tanınır. Eski .xls okunmaz; Excel'de .xlsx olarak kaydet.
3. Önizlemede kaç kelimenin yeni, kaçının zaten listede olduğu görünür.
   - **Listeye ekle** (varsayılan): yalnız yeni kelimeler eklenir, var olan kelimeler ve ilerlemeleri olduğu gibi kalır. İstersen var olan kelimelerin bilgileri dosyadakiyle güncellenir; ilerlemeleri yine korunur.
   - **⚠️ Mevcut listeyi sil, yalnız bu dosyayı kullan**: kırmızı seçenek, ayrıca onay ister. Bu profildeki kelimeler ve kelime ilerlemesi silinir; gramer ilerlemesi ve ayarlar kalır. Bundan sonra yerleşik listenin güncelleme uyarısı gösterilmez.

`deste` sütunu kelimeleri adlandırılmış destelere toplar (boşsa "Yüklenen kelimeler"); deste boyutu dolunca "Ad 2", "Ad 3" diye bölünür. Yeni desteler varsayılan olarak şu an çalışılan destenin hemen ardına girer. Her toplu işlemden (yükleme, liste güncelleme, JSON içe aktarma, sıfırlama) önce durum yedeklenir ve Ayarlar'daki **Son toplu değişikliği geri al** ile geri dönülebilir. **Kelimelerimi Excel olarak indir** bütün listeyi aynı biçimde dışa aktarır; düzenleyip yeniden yükleyebilirsin.

## Notlar
- **Sesli telaffuz** tarayıcının Yunanca sesini kullanır. Windows'ta Yunanca ses yoksa Ayarlar → Saat ve dil → Konuşma bölümünden "Ελληνικά" sesini ekleyebilirsin. Chrome ve Android'de genelde hazır gelir.

## Kelime listesini genişletmek
İlk 20 deste `araclar/kelime-listesi.py` içinde, geri kalanlar `araclar/veri/<seviye>_<nn>.txt` dosyalarında (ör. `b2_03.txt`). Dosya adının ön eki destenin seviyesini belirler. Biçim:

```
## Deste adı
kelime | okunuş | anlam | tür | örnek cümle | örnek çevirisi | eş;anlamlar | zıt;anlamlar
```

Yeni bir dosya ekleyip ya da var olana deste yazıp şu komutu çalıştır:

```powershell
python araclar/kelime-listesi.py kelimeler.json
```

Betik her destenin 15 kelime olduğunu, örnek cümlenin kelimeyi içerdiğini, tekrar eden kelime olmadığını, okunuşta Yunan harfi kalmadığını ve vurgunun işaretlendiğini denetler.
