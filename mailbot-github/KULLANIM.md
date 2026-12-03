# Kullanım Kılavuzu

## 1. Kurulum
1. [python.org/downloads](https://www.python.org/downloads/) adresinden Python kurun. **Add python.exe to PATH** kutusunu işaretleyin.
2. [Thunderbird](https://www.thunderbird.net/) kurun ve mail hesabınızı ekleyin.
3. Thunderbird'de kendinize bir mail yazıp **Ctrl + Enter** ile gönderin. Onay penceresi çıkarsa bir daha sorulmamasını sağlayın. Tekrar deneyip sormadan gönderdiğini görün.
4. GitHub sayfasında **Code > Download ZIP** ile projeyi indirip klasöre çıkarın.
5. Klasörün adres çubuğuna `cmd` yazıp Enter'a basın, sonra:
```
py -m pip install -r requirements.txt
```

## 2. Çalıştırma
```
py mailbot_liste.py
```

## 3. Kullanım
1. **Kime, Konu, Metin** alanlarını doldurun. Adres ve konu zorunludur.
2. **Ek ekle** ile o maile ait dosyaları seçin. **Seçili eki sil** ile kaldırın.
3. **+ Yeni mail** ile listeye mail ekleyin, **Seçili maili sil** ile çıkarın.
4. **İki mail arası kaç dakika:** her mailden sonra beklenecek süre (1 saat = 60).
5. **Liste kaç kez dönsün:** 1 tek sefer, 0 durdurana kadar.
6. **BAŞLAT** deyin. İlk mail hemen hazırlanır, sonrakinin saati altta yazar.
7. **DURDUR** ile durdurun. Yeniden başlatınca 1. mailden başlar.

Çalışırken yaptığınız değişiklikler, durdurup yeniden başlatana kadar gönderime yansımaz.

## 4. İlk test
Alıcıya kendi adresinizi yazın, küçük bir ek ekleyin, tekrar sayısı 1 olsun. Gelen mailde metni, imzayı ve eki kontrol edin. Süreyi denemek için iki mail ekleyip aralığı 1 dakika yapın.

## 5. Olası hatalar

| Hata veya sorun | Çözüm |
|---|---|
| `Python was not found` | `python` yerine `py` kullanın. Olmazsa Python'u PATH kutusu işaretli kurun veya Ayarlar'da "Uygulama yürütme diğer adları" bölümünden `python.exe` ve `python3.exe` seçeneklerini kapatın. |
| `No module named 'pyautogui'` | `py -m pip install -r requirements.txt` |
| `can't open file` | `cmd` penceresini dosyaların olduğu klasörde açın. |
| "Thunderbird bulunamadı" | `mailbot_liste.py` içindeki `THUNDERBIRD` satırına `thunderbird.exe` dosyasının yolunu yazın. |
| "Yazma penceresi önde değildi" | Gönderim sırasında başka pencereye geçmeyin. Thunderbird geç açılıyorsa koddaki `10000` değerini `20000` yapın. |
| "Yazma penceresi kapanmadı" | Açık kalan pencerede adres hatası veya uyarı olup olmadığına bakın. İnternet ve hesap ayarlarını kontrol edin. Maili elle gönderdiyseniz listeyi baştan başlatmanın onu tekrar göndereceğini unutmayın. |
| "Gönderildi" yazıyor ama mail gitmemiş | Giden kutusunu kontrol edin. Ctrl + Enter onay penceresi açık kalmış olabilir (Kurulum, 3. adım). |
| Ek eksik gitmiş | Büyük ekler için `10000` değerini artırın. Sağlayıcınızın ek boyutu sınırını kontrol edin. |
| "Ekleri bulunamadı" uyarısı | Dosya taşınmış veya silinmiş. Eki silip yeniden ekleyin. |
| Uygulama hiç açılmıyor, `JSONDecodeError` | `liste.json` bozulmuş. Dosyayı silin (kayıtlı liste de silinir). |

## 6. Uyarılar
- Gönderim sırasında (mail başına yaklaşık 20 saniye) **klavye ve fareye dokunmayın**.
- Bilgisayar açık olmalı, uykuya geçmemeli ve ekran kilitlenmemelidir.
- Oyun oynarken kullanmayın: pencere odağı oyundan alır veya mail gönderilmez.
- "Gönderildi" yazısı teslim garantisi değildir. Gönderilen kutusunu ara sıra kontrol edin.
- Uygulama kapanırsa veya bilgisayar yeniden başlarsa gönderim kendiliğinden devam etmez.
- "Kime" alanına virgülle birden fazla adres yazarsanız alıcılar birbirlerini görür. Ayrı gitmesi için ayrı mail ekleyin.
- Konudaki düz tek tırnak (') kıvrık tırnağa (’) çevrilir.
- İzinsiz toplu mail göndermeyin. Hesabınız spam sayılıp kapatılabilir. Ticari iletilerde yasal onay yükümlülüklerine (Türkiye'de İYS ve KVKK) uyun.
- `liste.json` mail adreslerinizi ve metinlerinizi içerir. **GitHub'a yüklemeyin, başkasıyla paylaşmayın.**
