import copy
import html
import json
import os
import subprocess
import tempfile
import tkinter as tk
from datetime import datetime, timedelta
from pathlib import Path
from tkinter import filedialog, messagebox

import pyautogui  # kurulum: py -m pip install pyautogui

THUNDERBIRD = r"C:\Program Files\Mozilla Thunderbird\thunderbird.exe"
KAYIT = Path(__file__).with_name("liste.json")

mailler = []        # her eleman: adres, konu, metin, ekler
secili = None       # listede seçili mailin sırası
zamanlayici = None
calisiyor = False


# ---------- Liste ----------
def bos_mail():
    return {"adres": "", "konu": "", "metin": "", "ekler": []}


def formu_kaydet():
    """Ekrandaki yazıları seçili maile yazar."""
    if secili is None:
        return
    m = mailler[secili]
    m["adres"] = adres_kutu.get().strip()
    m["konu"] = konu_kutu.get().strip()
    m["metin"] = metin_kutu.get("1.0", "end").strip()


def listeyi_yenile():
    liste.delete(0, "end")
    for i, m in enumerate(mailler):
        liste.insert("end", f"{i + 1}. {m['konu'] or '(konu yok)'} - {m['adres']}")
    if secili is not None:
        liste.selection_set(secili)


def goster(sira):
    global secili
    secili = sira
    m = mailler[sira]
    adres_kutu.delete(0, "end")
    adres_kutu.insert(0, m["adres"])
    konu_kutu.delete(0, "end")
    konu_kutu.insert(0, m["konu"])
    metin_kutu.delete("1.0", "end")
    metin_kutu.insert("1.0", m["metin"])
    ekleri_goster()
    listeyi_yenile()


def listeden_sec(olay):
    if liste.curselection():
        yeni = liste.curselection()[0]
        formu_kaydet()
        goster(yeni)


def yeni_ekle():
    formu_kaydet()
    mailler.append(bos_mail())
    goster(len(mailler) - 1)


def sil():
    global secili
    mailler.pop(secili)
    if not mailler:
        mailler.append(bos_mail())
    sira = min(secili, len(mailler) - 1)
    secili = None
    goster(sira)


# ---------- Ekler ----------
def ekleri_goster():
    ek_listesi.delete(0, "end")
    for e in mailler[secili]["ekler"]:
        ek_listesi.insert("end", os.path.basename(e))


def ek_ekle():
    dosyalar = filedialog.askopenfilenames()
    mailler[secili]["ekler"].extend(dosyalar)
    ekleri_goster()


def ek_sil():
    if ek_listesi.curselection():
        mailler[secili]["ekler"].pop(ek_listesi.curselection()[0])
        ekleri_goster()


# ---------- Ayarları saklama ----------
def diske_yaz():
    formu_kaydet()
    veri = {"mailler": mailler, "dakika": dakika_kutu.get(), "tekrar": tekrar_kutu.get()}
    KAYIT.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")


def kapat():
    diske_yaz()
    pencere.destroy()


# ---------- Gönderme ----------
def bekle(ms, is_):
    global zamanlayici
    zamanlayici = pencere.after(ms, is_)


def mail_hazirla(gorev, sira, tur):
    m = gorev["mailler"][sira]
    yol = os.path.join(tempfile.gettempdir(), "mailbot_mesaj.html")
    with open(yol, "w", encoding="utf-8") as f:
        metin = html.escape(m["metin"]).replace("\n", "<br>")
        f.write(f'<meta charset="utf-8">{metin}')

    komut = f"to='{m['adres']}',subject='{m['konu']}',format=1,message='{yol}'"
    if m["ekler"]:
        ekler = ",".join(Path(e).as_uri() for e in m["ekler"])
        komut += f",attachment='{ekler}'"

    durum.set(f"Hazırlanıyor: {sira + 1}. mail")
    subprocess.Popen([THUNDERBIRD, "-compose", komut])
    # Ekler yüklensin diye 10 saniye bekliyoruz
    bekle(10000, lambda: tusa_bas(gorev, sira, tur))


def tusa_bas(gorev, sira, tur):
    aktif = pyautogui.getActiveWindow()
    if aktif is None or gorev["mailler"][sira]["konu"] not in aktif.title:
        durdur("Yazma penceresi önde değildi, mail gönderilmedi.")
        return
    pyautogui.hotkey("ctrl", "enter")
    bekle(8000, lambda: kontrol_et(gorev, sira, tur))


def kontrol_et(gorev, sira, tur):
    konu = gorev["mailler"][sira]["konu"]
    if any(konu in b and "Thunderbird" in b for b in pyautogui.getAllTitles()):
        durdur("Yazma penceresi kapanmadı, Thunderbird'ü kontrol et.")
        return

    # Sıradaki maili belirle
    sira += 1
    if sira == len(gorev["mailler"]):
        if gorev["tekrar"] and tur == gorev["tekrar"]:
            durdur("Bitti.")
            return
        sira, tur = 0, tur + 1

    # HER mailden sonra ayarlanan süre kadar bekle
    zaman = datetime.now() + timedelta(minutes=gorev["dakika"])
    durum.set(f"Gönderildi. Sıradaki: {sira + 1}. mail, saat {zaman:%H:%M:%S}")
    bekle(gorev["dakika"] * 60000, lambda: mail_hazirla(gorev, sira, tur))


def baslat():
    global calisiyor
    if calisiyor:
        return
    formu_kaydet()
    listeyi_yenile()
    try:
        dakika = int(dakika_kutu.get())
        tekrar = int(tekrar_kutu.get())
    except ValueError:
        messagebox.showerror("Hata", "Dakika ve tekrar sayı olmalı.")
        return
    if dakika < 1 or tekrar < 0:
        messagebox.showerror("Hata", "Dakika en az 1, tekrar en az 0 olmalı.")
        return
    if not os.path.exists(THUNDERBIRD):
        messagebox.showerror("Hata", "Thunderbird bulunamadı.")
        return

    for i, m in enumerate(mailler):
        if not m["adres"] or not m["konu"]:
            messagebox.showerror("Hata", f"{i + 1}. mailde adres veya konu boş.")
            return
        if not all(os.path.exists(e) for e in m["ekler"]):
            messagebox.showerror("Hata", f"{i + 1}. mailin eklerinden biri bulunamadı.")
            return

    diske_yaz()
    gorev = {"mailler": copy.deepcopy(mailler), "dakika": dakika, "tekrar": tekrar}
    for m in gorev["mailler"]:
        m["konu"] = m["konu"].replace("'", "’")  # tek tırnak komutu bozar
    calisiyor = True
    mail_hazirla(gorev, 0, 1)


def durdur(mesaj="Durduruldu."):
    global calisiyor, zamanlayici
    if zamanlayici:
        pencere.after_cancel(zamanlayici)
        zamanlayici = None
    calisiyor = False
    durum.set(mesaj)


# ---------- Arayüz ----------
pencere = tk.Tk()
pencere.title("Mailbot")

sol = tk.Frame(pencere)
sol.pack(side="left", fill="y", padx=10, pady=10)
sag = tk.Frame(pencere)
sag.pack(side="left", padx=10, pady=10)

tk.Label(sol, text="Mail listesi").pack()
liste = tk.Listbox(sol, width=40, height=20, exportselection=False)
liste.pack()
liste.bind("<<ListboxSelect>>", listeden_sec)
tk.Button(sol, text="+ Yeni mail", command=yeni_ekle).pack(fill="x")
tk.Button(sol, text="Seçili maili sil", command=sil).pack(fill="x")


def etiket(yazi):
    tk.Label(sag, text=yazi).pack(anchor="w")


etiket("Kime")
adres_kutu = tk.Entry(sag, width=60)
adres_kutu.pack()
etiket("Konu")
konu_kutu = tk.Entry(sag, width=60)
konu_kutu.pack()
etiket("Metin")
metin_kutu = tk.Text(sag, width=45, height=8)
metin_kutu.pack()

etiket("Bu mailin ekleri")
ek_listesi = tk.Listbox(sag, width=60, height=3, exportselection=False)
ek_listesi.pack()
tk.Button(sag, text="Ek ekle", command=ek_ekle).pack()
tk.Button(sag, text="Seçili eki sil", command=ek_sil).pack()

etiket("İki mail arası kaç dakika")
dakika_kutu = tk.Entry(sag, width=10)
dakika_kutu.pack(anchor="w")
etiket("Liste kaç kez dönsün (0 = durdurana kadar)")
tekrar_kutu = tk.Entry(sag, width=10)
tekrar_kutu.pack(anchor="w")

tk.Button(sag, text="BAŞLAT", command=baslat).pack(pady=(10, 2))
tk.Button(sag, text="DURDUR", command=durdur).pack()
durum = tk.StringVar(value="Hazır.")
tk.Label(sag, textvariable=durum, wraplength=350).pack()

# Önceki listeyi yükle
veri = {"mailler": [], "dakika": "10", "tekrar": "1"}
if KAYIT.exists():
    veri = json.loads(KAYIT.read_text(encoding="utf-8"))
mailler.extend(veri["mailler"] or [bos_mail()])
dakika_kutu.insert(0, veri["dakika"])
tekrar_kutu.insert(0, veri["tekrar"])
goster(0)

pencere.protocol("WM_DELETE_WINDOW", kapat)
pencere.mainloop()
