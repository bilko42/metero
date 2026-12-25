# Zikirmatik — Bütün Maddeler

## Çalışma kuralları (kalıcı)

- **Madde 10'a dolmadan hiçbir madde uygulanmaz.** Kullanıcı "madde 1 / madde x" yazdığında YALNIZCA bu listeye kaydedilir; uygulama ancak kullanıcı "toplu yap" dediğinde başlar.
- Onay almadan hiçbir şey silinmez veya kaydedilmez (commit/push dâhil).
- **Kullanıcı "kaldır" demedikçe asla hiçbir şey kaldırılmaz** — madde, kod, özellik, kayıt, uyarı… hiçbiri.
- Yeni madde geldiğinde anlaşılmayan yer varsa o madde için tek soru sorulur, toplu sorulmaz.

## Aktif toplu iş listesi

- **1.** R rekorunun tarihi yanına yazılacak (ör. "🏆 R rekoru: 5.432 — 21.12.2025").
- **2.** Tek panel kuralı (genel): Ö açıksa Ö, M açıksa M, göz kırpma ayarı açıksa göz kırpma — **ne açıksa sadece o açık kalmalı; başka bir şey açılınca sadece o açılmalı** (diğer her şey kapanır).
- **3.** Liste kartında "Bugün:2 ✅"deki ✅ (ya da onun yerine konan ❌) aşağı satıra kaymış — tek satırda yazılsın, işaret satırın sonuna eklensin.
- **4.** İlk girişte (yedek hatırlatıcısı) "yedek indir" diyor — Gmail'e göndersin (indirme yerine paylaş/Gmail yolu).
- **5.** Özetteki "yedek yapılmadı" uyarısını (⚠ Son yedek satırını) tekrar ekle.
- **6.** Zikirler sayfasında − ile azaltınca zikir sayısı azalıyor ama Bugün okunan zikir sayısı (kartta, hem dışında hem içinde) azalmıyor — aynı kalıyor. **Ek:** Özetteki R de aynı kalmıyor/azalmıyor. Kural: bir değişim oluşursa ona bağlı TÜM yerlerde (özet, menüler, kartlar — her ekran) değişim anında yansımalı.
- **7.** Eklenen zikirler yine kayboluyor gibi — **dikkatli inceleme isteniyor:** kaydetme/geri yükleme zinciri baştan sona denetlenecek (save yaz-geri-oku, normState, Ekle ekranından ekleme akışı, sayfa yenileme/app geçişi, servis çalışanı önbelleği, yedek/geri yükleme). Kök neden netleştirilmeden geçici çözüm yapılmayacak.
- **8.** **GKN:** Seçili zikirlerin HER BİRİ o gün en az n adet yapılırsa n GKN'dir (1 GKN için seçili zikirlerin hepsi en az 1 olmalı; 2 olursa 2 GKN, 10 olursa 10 GKN). Özet'te gösterilir, "Serisi" ifadesi kullanılmaz (örn. "0 GKN", "1 GKN", "5 GKN"). Renk skalası: bugün 0 ise koyu kırmızı, 1 ise açık kırmızı, günler arttıkça derece derece koyu yeşile, 5 gün ve üzeri koyu yeşil. 6 gün ve üzeri sürede GKN gerçekleşmezse Özet'te belirgin uyarı çıksın.
- **9.** **Sessiz kayıt hatasının görünür yapılması:** save() başarısız olursa uyarı oturum başına bir kez değil, HER seferinde bildirilecek; kayıt yazılamazsa ekranda "kaydedilemedi — tekrar dene" çubuğu gösterilecek ve uygulama kapatılmadan yeniden deneme yapılabilecek. **Ek (onaylı):** Ayarlar'da tek satırlık teşhis bilgisi: "Son kayıt: 21.12.2025 14:32 · 1.8 MB · başarılı" (başarısızsa kırmızı "başarısız" yazar). (Kullanıcı notu: kırmızı uyarı hiç çıkmıyor; ekleme ekranda görünüyor, sonra hiçbir iz kalmadan uçuyor.)
- **10.** **Genel kural:** İstenen değişiklikler, ilgili verinin bulunduğu TÜM yerlerde çalışmalı (ekran fark etmez: özet, kartlar, menüler, sayaç…). Değişiklikler geçmişe dönük olsa bile eldeki veri varsa işlenmeli (eski kayıtlar da kurala göre hesaplanmalı/gösterilmeli).

## Tamamlananlar

### v4.95 toplu iş (10 madde, sw v62)
1. R rekoru Özet kartının en alt satırında belirgin (bir günde ulaşılan en yüksek R).
2. Kalan borç satırında yalnızca kalan R miktarı.
3. Liste kartında "Bugün:N" yazısı E düğmesinin sonrasına taşındı.
4. M açıkken sayfa yenilenince menü geri yükleniyor (state.mOn).
5. Renk kuralı 4 durumlu (eşik + trend) ve renkler Ayarlar > Renkler'den seçiliyor (koyu yeşil / açık yeşil / turuncu / kırmızı, varsayılana dön dahil).
6. "Bugün henüz zikir okumadın" uyarısı kaldırıldı.
7. Kart başındaki tik/x kaldırıldı; E'den sonrasına "Bugün: N ✅" (yapıldıysa) / "❌" (yapılmadıysa).
8. +N yerine buton görünümlü "E".
9. İlerleme barlarında sınır (kenarlık) ve tam genişlik.
10. Ayasofya 117 birim yukarı; Ayasofya–Aksa boşluğu Kabe–Aksa boşluğuna eşitlendi (renk/desen değişmedi).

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
