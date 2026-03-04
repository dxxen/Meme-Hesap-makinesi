import customtkinter as ctk
import pygame
from PIL import Image

pygame.mixer.init()
ses_tik = pygame.mixer.Sound("tik.mp3")
ses_sihir = pygame.mixer.Sound("sihir.mp3")
ses_hata = pygame.mixer.Sound("hata.mp3")

pencere = ctk.CTk()
pencere.title("maymunla hesap kitap")
pencere.geometry("500x550")
pencere.configure(fg_color="light pink")

pencere.grid_columnconfigure(0, weight=1)
pencere.grid_columnconfigure(1, weight=1)
pencere.grid_columnconfigure(2, weight=1)
pencere.grid_columnconfigure(3, weight=1)

hata_durumu = False
kare_sirasi = 0
basari_durumu = False
basari_kare_sirasi = 0

def tikla(deger):
    ekran.insert(ctk.END, deger)
    ses_tik.play()

def hesapla():
    global hata_durumu, basari_durumu
    try:
        islem = ekran.get()
        sonuc = eval(islem)
        ekran.delete(0, ctk.END)
        ekran.insert(0, str(sonuc))

        hata_durumu = False
        basari_durumu = True
        basari_gif_oynat()
        ses_sihir.play()
    except (SyntaxError, ZeroDivisionError):
        basari_durumu = False
        hata_durumu = True
        ekran.delete(0, ctk.END)
        ekran.insert(0, "HATALI İŞLEM")
        ses_hata.play()
        gif_oynat()

def temizle():
    global hata_durumu, basari_durumu
    hata_durumu = False
    basari_durumu = False
    ekran.delete(0, ctk.END)
    kafa_etiketi.configure(image=kafa_resmi)

def gif_oynat():
    global kare_sirasi, hata_durumu
    if hata_durumu:
        kafa_etiketi.configure(image=gif_kareleri[kare_sirasi])
        kare_sirasi = (kare_sirasi + 1) % len(gif_kareleri)
        pencere.after(50, gif_oynat)

def basari_gif_oynat():
    global basari_kare_sirasi, basari_durumu
    if basari_durumu:
        kafa_etiketi.configure(image=basari_gif_kareleri[basari_kare_sirasi])
        basari_kare_sirasi = (basari_kare_sirasi + 1) % len(basari_gif_kareleri)
        pencere.after(50, basari_gif_oynat)

def buton_yap(metin, satir, sutun, renk="#e77f7f", komut=None):
    if komut is None:
        komut = lambda: tikla(metin)

    btn = ctk.CTkButton(
        border_width=3,
        border_color="gray25",
        master=pencere,
        text=metin,
        width=90,
        height=70,
        corner_radius=20,
        fg_color=renk,
        text_color="black",
        font=("Verdana", 25, "bold"),
        command=komut
    )
    btn.grid(row=satir, column=sutun, padx=5, pady=5)

def klavye_sesi(olay):
    if olay.char in "0123456789+-*/.":
        ses_tik.play()

ekran = ctk.CTkEntry(pencere, font=("Verdana", 45), border_width=3, corner_radius=15, height=100, width=200)
ekran.grid(row=0, column=1, columnspan=3, pady=(10, 20), sticky="ew", padx=(0, 20))

buton_yap("7", 1, 0)
buton_yap("8", 1, 1)
buton_yap("9", 1, 2)
buton_yap("/", 1, 3, renk="#8e6dae")

buton_yap("4", 2, 0)
buton_yap("5", 2, 1)
buton_yap("6", 2, 2)
buton_yap("*", 2, 3, renk="#8e6dae")

buton_yap("1", 3, 0)
buton_yap("2", 3, 1)
buton_yap("3", 3, 2)
buton_yap("-", 3, 3, renk="#8e6dae")

buton_yap("0", 4, 0)
buton_yap(".", 4, 1, renk="#8e6dae")
buton_yap("=", 4, 2, renk="#8e6dae", komut=hesapla)
buton_yap("+", 4, 3, renk="#8e6dae")

buton_temizle = ctk.CTkButton(
    pencere, border_width=3, border_color="gray25", text="C", corner_radius=15, fg_color="#98ea85", text_color="black",
    height=60, font=("Arial", 35, "bold"), command=temizle
)
buton_temizle.grid(row=5, column=0, columnspan=4, padx=15, pady=10, sticky="ew")

kafa_resmi = ctk.CTkImage(light_image=Image.open("dusunme2.png"), size=(120, 120))

gif_dosyasi = Image.open("dil.gif")
gif_kareleri = []
try:
    while True:
        kare = ctk.CTkImage(light_image=gif_dosyasi.copy().convert("RGBA"), size=(120, 120))
        gif_kareleri.append(kare)
        gif_dosyasi.seek(len(gif_kareleri))
except EOFError:
    pass

basari_gif_dosyasi = Image.open("dusunme.gif")
basari_gif_kareleri = []
try:
    while True:
        kare = ctk.CTkImage(light_image=basari_gif_dosyasi.copy().convert("RGBA"), size=(120, 120))
        basari_gif_kareleri.append(kare)
        basari_gif_dosyasi.seek(len(basari_gif_kareleri))
except EOFError:
    pass

kafa_etiketi = ctk.CTkLabel(pencere, image=kafa_resmi, text="")
kafa_etiketi.place(x=0, y=0)
kafa_etiketi.lift()

ekran.focus()

ekran.bind('<Key>', klavye_sesi)
pencere.bind('<Return>', lambda olay: hesapla())
pencere.bind('<Escape>', lambda olay: temizle())

pencere.mainloop()