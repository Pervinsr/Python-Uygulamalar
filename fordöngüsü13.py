# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 02:16:29 2020

@author: pervi
"""

# Bir metnin harflerini tek tek gezme
for harf in "Python":
    print(harf)

# Liste elemanlarını gezme
for meyve in ["Elma", "Armut", "Kiraz"]:
    print(meyve)

# range(2, 10) 2'den 9'a kadar gider, 10 dahil değildir.
# Metin bir sayıyla çarpılınca o kadar tekrarlanır.
for i in range(2, 10):
    print(i * "*")
