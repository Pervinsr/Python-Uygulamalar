# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 03:06:01 2020

@author: pervi
"""

# Geçerli bir sayı girilene kadar sormaya devam eder.
while True:
    sayi = int(input("Negatif olmayan bir sayı giriniz: "))
    if sayi < 0:
        print("Negatif bir değer girdiniz.")
        continue

    # sayi 0 ise döngü hiç çalışmaz ve sonuç 1 kalır (0! = 1).
    faktoriyel = 1
    for i in range(1, sayi + 1):
        faktoriyel *= i
    print("Faktöriyel:", faktoriyel)
    break
