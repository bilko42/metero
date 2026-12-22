# Zikirmatik — Bütün Maddeler

## Aktif toplu iş listesi

- **1.** "R rekoru görünecek (bir günde ulaşılan en yüksek sayı)"
- **2.** "Kalan borç satırında yalnızca kalan R miktarı görünecek"
- **3.** "Zikir sayfasında Bugün:3 yazısını +N'den sonraya koy" *(yapılacak)*
- **4.** "M açıkken sayfa yenilenince menü geri yüklenecek (Ö gibi sabit kalacak)"
- **5.** Özet renk kuralı: R ≥ 20 ve geçmişten iyi → direkt koyu yeşil; R > 20 → açık yeşil; artan veriler → koyu yeşil. Renkleri Ayarlar'dan kullanıcı seçecek, bunlar seçenek/öneri olarak sunulacak.
- **6.** Liste ekranının en üstündeki "📜 Bugün henüz zikir okumadın. Bir besmeleyle başla!" yazısı kaldırılacak.
- **7.** Genel zikir sayfasında zikrin başındaki tik ya da x de +N'nin sonuna koy. Zikir yapıldıysa +N'den sonra "Bugün: 5 ✅" yazılsın; yapılmadıysa +N'den sonra "❌" yazılsın.
- **8.** "+'yı sil onu E yap. Ama E butona benzesin. Farklı olduğu belli olsun." *(netleşti: +N yazısı silinecek, yerine buton görünümlü "E" gelecek — toplu ekleme yine ondan)*
- **9.** "Barları sınırları belli olacak. Max uzunluğa ulaştır."
- **10.** Ana ekrandaki Ayasofya biraz yukarı taşınacak: renkte/desende hiçbir değişiklik yapmadan Ayasofya–Aksa arası boşluk, Kabe–Aksa arası boşluk kadar yapılacak. Uygulanınca son hali onaya sunulacak.

## Tamamlananlar

### v4.94 (sw v61)
- Gmail ile Yedekle düzeltmesi: paylaşım sonrası çıkan uyarı yazısı kaldırıldı; paylaşım menüsü açılmazsa/hata verirse yedek dosyası otomatik indiriliyor (kullanıcı kendi iptal ederse inmez).

### v4.93 (sw v60)
1. Tek panel kuralı tüm programa uygulandı (menü/özet/ekle/ayarlar akordeonları: birini açınca diğeri kapanır; akordeonlar arasında da tek açık).
2. Günlük R rengi eşiğe bağlandı: R ≥ 20 yeşil, R < 20 kırmızı; bugün hedefi tuttuğunda "düştü" notu nötr renkte.

### v4.92 toplu iş (10 madde, sw v59)
1. Liste kartlarındaki R etiketi kaldırıldı.
2. Alt gezinme düğmelerinde tek panel açık (Ö açıkken M kapanır, tersi de).
3. Özet dönem blokları ince ayrıçla ayrıldı (tüm dönemlerde aynı).
4. Son yedek bugün alındıysa özette hiç görünmüyor.
5. Ayarlarda çift başlık kaldırıldı, tek grupta belirgin ayraçlı satırlar.
6. Tema+ses göz kırpma bölümünde aynı yerde.
7. Turlar ve Liste görünümü ayarlarda artık çalışıyor (eski turOpen/lfOpen bayrağı ayOpen'a bağlandı, göz kırpma aç/kapa düğmesi eklendi).
8. Yenile sonrasında özet açıksa geri yükleniyor (state.ozOn).
9. Menüden Ekle sekmesi kaldırıldı (alttaki Z+ kısayolu duruyor).
10. Sayaç ekranına ve özete .hr sınır ayracı.

### v4.91 toplu iş (10+1 madde, sw v58)
1. R etiketi özette beyaz.
2. Renk denetimi.
3. Her silme işleminde "X silindi" uyarısı (OK ile kapanır).
4. Save yaz-geri-oku doğrulaması.
5. Geri tuşunda siyah ekran yerine çıkış çubuğu (Önceki ekran/Kapat).
6. R<20 başarısız gün + son 30 gün başarılı/başarısız sayımı.
7. Okunmayan zikir/borç listesi (başlangıç tarihi Ayarlar'da).
8. Özet altında son yedek satırı + tek tık Gmail.
9. Kalan borç/Kalan R özeti.
10. Ayarlar sekmesi (menü ayarları accordion, kapalı başlar).
11. Menü sekmeleri zikirler gibi sürüklenerek sıralanır.
