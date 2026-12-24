# -*- coding: utf-8 -*-
"""
Created on Fri Mar 27 14:39:01 2020

@author: pervi
"""

def karsilastir(a, b):
    """İki sayıyı karşılaştırıp sonucu metin olarak döndürür."""
    # Koşullar sırayla denenir, ilk doğru olan çalışır.
    if b > a:
        return "b, a'dan büyük"
    elif a == b:
        return "a ve b eşit"
    else:
        return "a, b'den büyük"


if __name__ == "__main__":
    for a, b in [(33, 200), (33, 33), (200, 33)]:
        print(f"a={a}, b={b}: {karsilastir(a, b)}")
