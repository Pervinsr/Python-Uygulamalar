# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 19:05:56 2020

@author: pervi
"""

def ucgen_turu(a, b, c):
    """Kenar uzunluklarına göre üçgenin türünü döndürür."""
    # Üçgen eşitsizliği: iki kenarın toplamı üçüncü kenardan büyük olmalı.
    if a + b <= c or a + c <= b or b + c <= a:
        return "Üçgen belirtmiyor"
    if a == b == c:
        return "Eşkenar üçgen"
    # Hangi iki kenarın eşit olduğu fark etmez.
    if a == b or a == c or b == c:
        return "İkizkenar üçgen"
    return "Çeşitkenar üçgen"


def dortgen_turu(a, b, c, d):
    """Sırayla verilen kenarlara göre dörtgenin olası türünü döndürür."""
    # Yalnızca kenar uzunluğu açıları göstermez. Bu yüzden kare ile eşkenar
    # dörtgen veya dikdörtgen ile paralelkenar birbirinden ayırt edilemez.
    if a == b == c == d:
        return "Kare veya eşkenar dörtgen"
    if a == c and b == d:
        return "Dikdörtgen veya paralelkenar"
    return "Diğer dörtgen"


def kenarlari_al(isimler):
    return [int(input(f"{isim}: ")) for isim in isimler]


if __name__ == "__main__":
    while True:
        kenar_sayisi = int(input("Kenar sayısı (3 veya 4, çıkış için 0): "))
        if kenar_sayisi == 0:
            break
        if kenar_sayisi == 3:
            print(ucgen_turu(*kenarlari_al("abc")))
        elif kenar_sayisi == 4:
            print(dortgen_turu(*kenarlari_al("abcd")))
        else:
            print("Lütfen tekrar deneyiniz.")
