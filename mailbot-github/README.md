# Mailbot

Thunderbird üzerinden, hazırladığınız mail listesini belirlediğiniz aralıklarla gönderen basit bir Windows uygulaması. Python ve Tkinter ile yazıldı.

## Özellikler
- Liste halinde mailler: her birinin alıcısı, konusu, metni ve ekleri ayrı
- İki mail arasındaki süreyi dakika olarak ayarlama
- Listeyi belirli sayıda veya durdurana kadar tekrarlama
- Listenin otomatik kaydedilmesi (`liste.json`)
- İmza Thunderbird hesap ayarlarından gelir

## Gereksinimler
- Windows
- Python 3
- Mail hesabı ekli Mozilla Thunderbird

## Hızlı başlangıç
```
py -m pip install -r requirements.txt
py mailbot_liste.py
```

Ayrıntılı kurulum, hatalar ve uyarılar: [KULLANIM.md](KULLANIM.md)

## Önemli
Uygulama Thunderbird penceresinde `Ctrl + Enter` tuşuna basarak gönderir. Gönderim sırasında klavye ve fareye dokunmayın. Yalnızca mail almayı kabul etmiş kişilere gönderim yapın.
