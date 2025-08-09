import tkinter as tk
from tkinter import messagebox
import re

screen = tk.Tk()
screen.title("Roma Rakamı Converter")
screen.minsize(250,250)
screen.configure(bg="#f0f0f0")

frame = tk.Frame(screen, bg="#f0f0f0")
frame.pack(pady=20)

label = tk.Label(frame, text="Roma rakamı giriniz:", font=("Arial", 12), bg="#f0f0f0")
label.grid(row=0, column=0, padx=5)

entry = tk.Entry(frame, font=("Arial", 12))
entry.grid(row=0, column=1, padx=5)

result_label = tk.Label(screen, text="", font=("Arial", 12), fg="green", bg="#f0f0f0")

roman_figure = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}

valid_roman_pattern = re.compile(
    r"^M{0,5}(CM|CD|D?C{0,3})"
    r"(XC|XL|L?X{0,3})"
    r"(IX|IV|V?I{0,3})$"
)

def converter():
    roman = entry.get().upper().strip()


    if not roman:
        messagebox.showinfo("hata" , "Boş değer girme")
        return


    if any(ch not in roman_figure for ch in roman):
        messagebox.showwarning("hata","Roman rakamlarında olmıyan bir değer girdin ")
        return


    if not valid_roman_pattern.match(roman):
        messagebox.showwarning("hata","Böyle bir sayı yada rakam yok kontrol et")
        return

    total = 0
    for i in range(len(roman)):
        if i + 1 < len(roman) and roman_figure[roman[i]] < roman_figure[roman[i + 1]]:
            total -= roman_figure[roman[i]]
        else:
           total += roman_figure[roman[i]]
           result_label.config(text=f"Sayı : {total}")
           result_label.pack()

    if total > 5000:
        messagebox.showwarning("hata","Maks 5000'e kadar olan sayıları çevirir")
        return

    result_label.config(text=f"Sonuç: {total}", fg="green")

button = tk.Button(screen, text="Convert", command=converter, font=("Arial", 12), bg="#d9d9d9")
button.pack(pady=5)

screen.mainloop()
