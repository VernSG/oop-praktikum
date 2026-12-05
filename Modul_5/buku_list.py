# Muhammad Yusuf Saputra - 202512046

class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - {self.penulis} ({self.tahun})"


rak_buku = [
    Buku("Laut Bercerita", "Leila S. Chudori", 2017),
    Buku("Pulang", "Tere Liye", 2015),
    Buku("Cantik Itu Luka", "Eka Kurniawan", 2002),
    Buku("Rindu", "Tere Liye", 2014),
    Buku("Ronggeng Dukuh Paruk", "Ahmad Tohari", 1982),
]


def cari_berdasarkan_penulis(daftar, penulis):
    return [b for b in daftar if penulis.lower() in b.penulis.lower()]


print("=== Seluruh Buku ===")
for i, buku in enumerate(rak_buku, start=1):
    print(f"{i}. {buku.info()}")

for kata in ("tere liye", "Chudori", "Pramoedya"):
    hasil = cari_berdasarkan_penulis(rak_buku, kata)
    print(f"\nCari penulis '{kata}': {len(hasil)} buku")
    for buku in hasil:
        print("  -", buku.info())
    if not hasil:
        print("  (tidak ada buku dari penulis tersebut)")
