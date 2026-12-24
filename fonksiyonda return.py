# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 16:19:55 2020

@author: pervi
"""

def kok_bul(a, b, c):
    """ax^2 + bx + c = 0 denkleminin gerçek köklerini döndürür."""
    if a == 0:
        return "a sıfır olamaz, denklem ikinci dereceden değil"

    delta = b * b - 4 * a * c
    if delta < 0:
        return "Gerçek kök bulunamadı"

    # Payda (2 * a) parantez içinde olmalı. Parantezsiz yazılırsa Python önce
    # 2'ye böler, sonra a ile çarpar ve sonuç yanlış çıkar.
    x1 = (-b - delta ** 0.5) / (2 * a)
    x2 = (-b + delta ** 0.5) / (2 * a)
    return x1, x2


if __name__ == "__main__":
    a = int(input("a: "))
    b = int(input("b: "))
    c = int(input("c: "))
    print(kok_bul(a, b, c))
