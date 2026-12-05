# Muhammad Yusuf Saputra - 202512046

class Penulis:
    def __init__(self, nama):
        self.nama = nama


class Buku:
    def __init__(self, judul, tahun, nama_penulis):
        self.judul = judul
        self.tahun = tahun
        self.penulis = Penulis(nama_penulis)   # composition: Penulis dibuat di dalam Buku

    def info(self):
        return f"'{self.judul}' ({self.tahun}) karya {self.penulis.nama}"


buku1 = Buku("Negeri 5 Menara", 2009, "Ahmad Fuadi")
buku2 = Buku("Dilan 1990", 2014, "Pidi Baiq")

for buku in (buku1, buku2):
    print(buku.info())

# mengakses data penulis melalui objek buku
print("\nPenulis buku pertama :", buku1.penulis.nama)
print("Tipe atribut penulis :", type(buku1.penulis).__name__)
