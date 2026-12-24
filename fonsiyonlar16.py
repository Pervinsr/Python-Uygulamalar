# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 12:41:55 2020

@author: pervi
"""

def faktoriyel_yazdir(sayi):
    """Faktöriyeli hesaplayıp ekrana yazar, değer döndürmez."""
    sonuc = 1
    for i in range(1, sayi + 1):
        sonuc *= i
    print(f"{sayi}! = {sonuc}")


if __name__ == "__main__":
    # Fonksiyon kullanıcıdan alınan değerle çağrılabilir...
    faktoriyel_yazdir(int(input("Sayı giriniz: ")))

    # ...ya da değer doğrudan verilebilir.
    for sayi in range(2, 6):
        faktoriyel_yazdir(sayi)
