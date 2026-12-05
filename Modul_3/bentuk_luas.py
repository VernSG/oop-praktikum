# Muhammad Yusuf Saputra - 202512046

import math


class Bentuk:
    def luas(self):
        return 0


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * self.jari_jari ** 2


daftar_bentuk = [Bentuk(), Persegi(9), Lingkaran(3.5)]

for b in daftar_bentuk:
    print(f"Luas {type(b).__name__:<9}: {b.luas():.2f}")
