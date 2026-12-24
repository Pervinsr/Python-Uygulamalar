# -*- coding: utf-8 -*-
"""
Created on Thu Apr 30 19:05:13 2020

@author: pervi
"""

def topla(n):
    """1'den n'e kadar olan sayıları özyineleme ile toplar."""
    # Durma koşulu: bu olmazsa fonksiyon kendini sonsuza kadar çağırır.
    if n <= 0:
        return 0
    return n + topla(n - 1)


if __name__ == "__main__":
    print("1'den 5'e kadar olan sayıların toplamı:", topla(5))
