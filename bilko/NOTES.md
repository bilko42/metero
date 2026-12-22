# Zikirmatik — Yapılacaklar (toplu iş listesi)

## 5. Özet renk kuralı + renk seçimi (vakti gelince yapılacak)

Değerler durumlarına göre renklenecek:

- **R ≥ 20 ve artan** → koyu yeşil
- **R ≥ 20, artmıyor** → açık yeşil
- **R < 20 ve artan** → turuncu (ara durum: henüz başarısız ama iyileşiyor)
- **R < 20, artmıyor/düşen** → kırmızı

Renkler kodda sabit olmayacak: **Ayarlar'da kullanıcı seçecek.** Yukarıdaki renkler varsayılan/öneri olarak seçenek listesinde sunulur (her durum için birkaç alternatif renk + seçim Ayarlar'da kalıcı saklanır).

## 6. Üst uyarı kaldırılacak

Liste ekranının en üstündeki **"📜 Bugün henüz zikir okumadın. Bir besmeleyle başla!"** kutusu tamamen kaldırılacak (bugün hiç zikir okunmamışsa görünen o yazı; kodda `todayAll()===0` uyarısı).
