# -*- coding: utf-8 -*-
"""
Created on Fri Apr 17 13:46:06 2020

@author: pervi
"""

import pandas as pd

veri = [1, 7, 3, 7, 9, 10]

# Index verilmezse pandas 0'dan başlayan sıra numarası kullanır.
print(pd.Series(veri))

# Kendi etiketlerimizi verebiliriz. Etiket sayısı veri sayısına eşit olmalı.
sehirler = ["İstanbul", "Ankara", "İzmir", "Yalova", "Adana", "Diyarbakır"]
seri = pd.Series(data=veri, index=sehirler)
print(seri)
print("Ankara:", seri["Ankara"])

# 6 veri için 7 etiket verilirse ValueError oluşur.
try:
    pd.Series(data=veri, index=sehirler + ["Bursa"])
except ValueError as hata:
    print("Hata:", hata)
