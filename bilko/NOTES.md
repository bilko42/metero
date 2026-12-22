# Zikirmatik — Bütün Maddeler

## Aktif toplu iş listesi

- **1. Rekor:** Özette rekor görünecek — bir günde ulaşılan en yüksek sayı (en yüksek günlük R). *yapılacak*
- **2. Kalan borç satırı:** Yalnızca kalan R miktarı görünecek (zikir adedi kalkacak). *yapılacak*
- **3. Tek panel kuralı:** M (Menü) açıkken başka bir düğmeye dokununca yalnızca dokunulan açılacak, menü dâhil diğer her şey kapanacak. *✅ yapıldı (v4.93, tüm programa uygulandı)*
- **4. Menü hatırlanacak:** M açıkken sayfa yenilenince menü geri yüklenecek (Ö/özet gibi sabit kalacak). *yapılacak*
- **5. Özet renk kuralı + renk seçimi:**
  - R ≥ 20 ve artan → koyu yeşil
  - R ≥ 20, artmıyor → açık yeşil
  - R < 20 ve artan → turuncu
  - R < 20, artmıyor/düşen → kırmızı
  - Renkler koda sabitlenmeyecek: Ayarlar'da kullanıcı seçecek; yukarıdakiler önerilen seçenekler, seçim kalıcı saklanır. *yapılacak*
- **6. Üst uyarı kaldırılacak:** Liste ekranının en üstündeki "📜 Bugün henüz zikir okumadın. Bir besmeleyle başla!" kutusu tamamen kaldırılacak (bugün hiç zikir okunmamışsa görünüyor). *yapılacak*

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
