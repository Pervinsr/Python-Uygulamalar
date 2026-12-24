# -*- coding: utf-8 -*-
"""
Created on Tue Mar 10 23:12:13 2020

@author: pervi
"""

def faktoriyel_while(sayi):
    """Faktöriyeli while döngüsüyle hesaplar."""
    sonuc = 1
    while sayi > 1:
        sonuc *= sayi
        sayi -= 1
    return sonuc


def faktoriyel_for(sayi):
    """Aynı hesabı for döngüsüyle yapar."""
    sonuc = 1
    for i in range(2, sayi + 1):
        sonuc *= i
    return sonuc


if __name__ == "__main__":
    sayi = int(input("Sayı giriniz: "))
    if sayi < 0:
        print("Negatif sayıların faktöriyeli tanımlı değildir.")
    else:
        print("while ile sonuç:", faktoriyel_while(sayi))
        print("for ile sonuç:", faktoriyel_for(sayi))
