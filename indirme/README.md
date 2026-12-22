# Metero Video & Foto İndirici

YouTube, Instagram ve Facebook linklerinden video veya fotoğraf indiren yerel web uygulaması.

## Kurulum

Depo kökünden:

```bash
cd indirme
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
```

Ardından tarayıcıda `http://127.0.0.1:8765` adresini açın.

## Kullanım

1. Video veya fotoğraf linkini kopyalayın.
2. Sayfaya yapıştırın.
3. **Video İndir** veya **Foto İndir** düğmesine basın.

Video indirme YouTube, Instagram ve Facebook için desteklenir. Foto indirme Instagram ve Facebook için desteklenir. Görüntüye doğrudan tıklama için tarayıcı eklentisi gerekir; bu uygulama linki kopyalayıp yapıştırma yöntemini kullanır.

Sunucu yalnızca `127.0.0.1` adresine bağlanır; diğer cihazlardan erişilemez.

## Test

Depo kökünden:

```bash
python3 -m unittest discover -s indirme -p 'test_*.py'
```

Yalnızca sahip olduğunuz veya indirme izni verilen içerikleri indirin.
