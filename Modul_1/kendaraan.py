# Muhammad Yusuf Saputra - 202512046

class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merk, warna, tahun):
        # Instance attributes
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"{self.merk} warna {self.warna} ({self.tahun})"


# Instansiasi object
kendaraan1 = Kendaraan("Suzuki Ertiga", "Putih", 2021)
kendaraan2 = Kendaraan("Yamaha NMAX", "Biru Doff", 2024)

# Akses instance attribute (berbeda untuk setiap object)
print("=== Instance Attribute ===")
print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())

# Akses class attribute (bisa melalui class maupun object, nilainya sama)
print("\n=== Class Attribute ===")
print(f"Via Class: {Kendaraan.bahan_bakar}")
print(f"Via kendaraan1: {kendaraan1.bahan_bakar}")
print(f"Via kendaraan2: {kendaraan2.bahan_bakar}")

# Mengubah class attribute melalui class akan memengaruhi semua object
Kendaraan.bahan_bakar = "Pertamax"
print("\n=== Setelah Class Attribute Diubah ===")
print(f"Via kendaraan1: {kendaraan1.bahan_bakar}")
print(f"Via kendaraan2: {kendaraan2.bahan_bakar}")