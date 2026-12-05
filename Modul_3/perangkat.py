# Muhammad Yusuf Saputra - 202512046

class Laptop:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Laptop {self.merk}: BIOS dicek, sistem operasi dimuat"


class Smartphone:
    def __init__(self, merk):
        self.merk = merk

    def nyalakan(self):
        return f"Smartphone {self.merk}: logo muncul, layar kunci ditampilkan"


def tes_nyala(obj):
    print(obj.nyalakan())


# Laptop dan Smartphone tidak punya superclass yang sama,
# tetapi keduanya bisa dipakai karena sama-sama punya method nyalakan()
for perangkat in (Laptop("Lenovo ThinkPad"), Smartphone("Samsung Galaxy A55")):
    tes_nyala(perangkat)
