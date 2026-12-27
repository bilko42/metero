# Zikirmatik — Bütün Maddeler

## Çalışma kuralları (kalıcı)

- **Madde 10'a dolmadan hiçbir madde uygulanmaz.** Kullanıcı "madde 1 / madde x" yazdığında YALNIZCA bu listeye kaydedilir; uygulama ancak kullanıcı "toplu yap" dediğinde başlar.
- Onay almadan hiçbir şey silinmez veya kaydedilmez (commit/push dâhil).
- **Kullanıcı "kaldır" demedikçe asla hiçbir şey kaldırılmaz** — madde, kod, özellik, kayıt, uyarı… hiçbiri.
- Yeni madde geldiğinde anlaşılmayan yer varsa o madde için tek soru sorulur, toplu sorulmaz.
- **Kullanıcı "yepyeni bir özellik / menü / oyun vs. ekle" dediğinde bu ASLA onaysız Zikirmatik'in içine eklenmez.** Kullanıcı büyük olasılıkla ayrı/yeni bir program istiyordur; önce kullanıcıya sorulur, onayı olmadan Zikirmatik'e kod eklenmez. (Kaynak: Eleme Çarkı oyunu Zikirmatik'e eklenip sonra kullanıcı isteğiyle silindi.)

## Aktif toplu iş listesi

- **1.** R'nin düşüşü günlük hesapta gri görünüyor — GRİ KALKACAK. Kural: TÜM düşüşler kırmızı, TÜM artışlar yeşil ya da koyu yeşil görünecek (R ≥ 20 eşiği ne olursa olsun; rOran/rVal'deki "başarılı günde düşüş gri" durumu kaldırılacak). R için yeşil/koyu yeşil kuralı v4.93'te konmuştu, buna dönülecek.

## Tamamlananlar

### v5.07 (sw v74) — Acil düzeltme: açılış çökmesi + düğme kilidi
- v5.06'da bakım sırasında bakAsk (yedek hatırlatıcısı) fonksiyonu yanlışlıkla silinmişti; uygulama açılışta "bakAsk is not defined" ile çöküyor, ekran bomboş kalıyordu. Fonksiyon geri getirildi (jsdom simülasyonuyla doğrulandı: açılış + sekme geçişleri çalışıyor).
- Dokunma kilidi düzeltildi: sürükleme kesilirse justDragged kalıcı true kalıp tüm düğmeleri kilitliyordu; artık en fazla 400 ms kilitli kalır.
- Hata teşhis çubuğu: bir JavaScript hatası olursa ekranın altında kırmızı çubukla mesajı gösterir (bundan sonra hatalar görüntüyle bildirilebilir).

### v5.06 (sw v73) — Otomatik Gmail yedeği + veri koruması (madde 2)
- Yedek akışı yeniden sıralandı: **önce Gmail** — adres bir kez sorulup cihazda saklanır, e-posta uygulamasında taslak hazır açılır (Gönder demek yeterli); metin sığmazsa paylaşım menüsü, o da olmazsa indirme (son çare).
- "Gmail ile Yedekle" ve açılış hatırlatıcısı aynı otomatik yolu kullanır (madde 2 çözüldü).
- **Veri kaybına karşı koruma:** her başarılı kayıtta durumun tam aynası IndexedDB'ye yazılır (state_mirror); depo bir gün boşalırsa/bozulursa açılışta aynadan otomatik geri yüklenir; bozuk kayıt silinmeden önce _qarantine anahtarına kopyalanır.
- Madde 1 aktif listede beklemeye devam ediyor.

### v5.05 (sw v72) — Telegram bot ile yedek gönderme (madde 3)
- Yedek ekranına "🤖 Telegram Bot ile Gönder" kartı eklendi: Bot token + Chat ID giriş kutuları (yalnız cihazda saklanır, repoya yazılmaz), "🤖 Bot ile Gönder" ve "🔍 Chat ID'yi Bul" düğmeleri.
- Chat ID otomatik bulunur: uygulama getUpdates'e bakıp en güncel sohbet kimliğini bulur ve kaydeder — kullanıcı tarayıcı uğraşısı yaşamaz; tek gereken BotFather'dan alınan token.
- "Bot ile Gönder": json yedeği Telegram Bot API'sine (sendDocument) dosya olarak yollanır; dosya kullanıcının bot sohbetine düşer, oradan Kayıtlı Mesajlar'a iletilebilir. Başarılı gönderim "yedek alındı" sayılır.
- İnternet yoksa / token reddedilirse / chat bulunamazsa açık Türkçe uyarı; indirme yoluna dokunulmadı (son çare olarak duruyor).
- Kullanıcının botu: @ZikirYedekBot (token + chat ID kullanıcıda kayıtlı).

### v5.04 (sw v71) — Eleme Çarkı oyunu kaldırıldı
- Kullanıcı isteği üzerine ("oyunu sil") Eleme Çarkı tamamen çıkarıldı: M menü girdisi, oyun ekranı, kurulum listesi ve tüm oyun kodu silindi; index.html'de oyuna ait hiçbir iz kalmadı.
- v5.03'teki oyun kaydı geçmiş olarak aşağıda korunuyor; zikir verileri hiç etkilenmedi.

### v5.03 (sw v70) — Eleme Çarkı oyunu
- M menüsüne "🎡 Eleme Çarkı" eklendi (tek panel kuralına uygun: açılınca Ö, M ve diğer paneller kapanır).
- Topların içinde ne olacağına kullanıcı karar verir: her satıra bir isim (futbol kulüpleri, ülkeler, sanatçılar…; 2–16 satır, virgülle yazmak da olur). Liste kayıtlı kalır, tekrar yazmak gerekmez.
- Reel'deki birebir mantık: koyu zemin, pembe ışıtlı halka, halkada tek boşluk; toplar farklı hız ve yönlerde döner; ortada büyük 3→2→1 sayacı, sayaç bitince boşluğa en yakın top boşluğa düşerek elenir ("… ELENDİ" kırmızı); tek top kalınca "SONA KALAN" + kazanın adı + konfeti + titreme.
- "⏹ Bitir" listeye döner, "🔁 Yeniden" aynı listeyle tekrar oynar; oyun zikir verilerine dokunmaz, başka sekmeye geçince animasyon durur.

### v5.02 (sw v69) — GKN Özet kıyaslarına dahil
- GKN artık Özet'in tüm dönem kıyaslarında R'nin yanında gösteriliyor: "GKN: 1 / GKN: 37 / GKN: 0" biçiminde (Bugün-Dün, Bu hafta-Geçen hafta, Bu ay-Geçen ay, Bu yıl-Geçen yıl).
- Artışlar yeşil, düşüşler kırmızı (R ile aynı renk kuralı); önceki dönem varsa yüzde kıyas da yazılıyor ("GKN %X arttı/düştü").
- Hafta/ay/yıl değerleri günlük GKN'lerin dönem toplamı; eski kayıtlardan geriye dönük hesaplanıyor.
- Eski tek "GKN: n GKN" satırı kaldırıldı; "⚠ Son 6 günde hiç GKN gerçekleşmedi" uyarısı korunuyor.

### v5.01 (sw v68) — GKN kutusu
- Sayaç ekranındaki GKN seçim satırı sadeleştirildi: yalnız "GKN" yazar, yanında onay kutusu; işaretli zikirler GKN hesabına dâhil, işaretsizler dâhil değil.

### v5.00 (sw v67) — yazım düzeltmesi
- Özet'teki R rekoru satırında tarihden önce bozuk görünen "u2014", gerçek "—" çizgisiyle düzeltildi (v4.99'da yanlış yazılmıştı).
- Aynı türden 9 eski bozuk yazım da düzeltildi: silme kutusu "🗑 Silindi", "sayısından 1 silindi" (2 yer), "tüm kayıtları silindi".

### v4.99 toplu iş (10 madde, sw v66)
1. R rekorunun yanına tarihi eklendi (ör. "🏆 R rekoru: 5.432 — 21.12.2025").
2. Tek panel kuralı tümleşik: Ö, M, Ekle paneli, Ayarlar akordeonları ve yazı boyutu seçicisi (fsOpen) — biri açılınca diğerleri kapanır; fsOpen kapanma listesine alındı.
3. Karttaki "Bugün: N ✅/❌" tek bölünmez birim olarak satır sonunda (nowrap, sağa dayalı); sayı ile işaret artık ayrı satıra düşmüyor.
4. İlk giriş yedek hatırlatıcısı Gmail'e yönlendiriyor ("Gmail ile kendinize gönderin"); Yedek zamanı kartının düğmesi "📧 Gmail ile Yedekle" oldu.
5. İndirme artık "yedek alındı" işareti koymuyor (yalnız Gmail paylaşımı ve Kopyala işaretliyor) — özetteki "⚠ Son yedek" uyarısı bu sayede yeniden görünecek; indirme yalnız son çare, uyarı metni bunu açıkça söylüyor.
6. − ile azaltınca tüm bağlı yerler anında güncelleniyor (minusOne artık tam render yapıyor: Bugün sayısı, kartlar, özetteki R).
7. Kayıp incelemesi: save/load/normState/Ekle/geri yükleme zinciri denetlendi, kodda veri kaybettiren hata bulunamadı. Kök neden büyük olasılıkla kod dışı (askıda kalmış ikinci kopya / tarayıcı düzeyi). Önlem: uygulama öne gelince (visibilitychange/pageshow) depolamadaki değişiklik kontrol edilip yeniden yükleniyor. Kesin teşhis v4.99'daki kayıt teşhis satırıyla yapılacak.
8. GKN: Zikir başına "GKN hesabına dahil" seçim kutusu (sayaç ekranında, hd/tt'nin altında; mevcut zikirlerde varsayılan dâhil). GKN = dâhil zikirlerin o günkü en az sayısı (min). Özet'te "GKN: n GKN" gösterilir ("Serisi" yok); renk skalası 0 koyu kırmızı, 1 açık kırmızı, 2-4 dereceli yeşil, 5+ koyu yeşil (Ayarlar'daki renk sistemine bağlı). Son 6 günde hiç GKN yoksa Özet'te belirgin kırmızı uyarı. Geçmiş günler de aynı fonksiyonla hesaplanır (geriye dönük).
9. Sessiz kayıt hatası görünür: her başarısız save'de uyarı + "🔁 Tekrar Dene" çubuğu (başarılı olunca kalkar); Ayarlar'ın en üstünde "Son kayıt: tarih saat · boyut · başarılı/başarısız" teşhis satırı.
10. Genel kural uygulandı: değişiklikler tüm bağlı yerlere anında yansıyor (madde 6, 8); GKN geçmişe dönük hesaplanıyor; "yedek alındı" işareti yalnız gerçek yedekte (madde 5).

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
