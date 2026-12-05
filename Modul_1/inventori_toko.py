# Muhammad Yusuf Saputra - 202512046

class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama_barang, jumlah):
        if jumlah <= 0:
            return "Jumlah barang yang ditambahkan harus positif."
        self.inventori[nama_barang] = self.inventori.get(nama_barang, 0) + jumlah
        return f"Berhasil menambah {jumlah} {nama_barang}. Stok sekarang: {self.inventori[nama_barang]}"

    def hapus_barang(self, nama_barang, jumlah):
        if nama_barang not in self.inventori:
            return f"Barang '{nama_barang}' tidak ditemukan di inventori."
        if jumlah <= 0:
            return "Jumlah barang yang dikurangi harus positif."
        if jumlah > self.inventori[nama_barang]:
            return f"Stok {nama_barang} tidak mencukupi (tersedia: {self.inventori[nama_barang]})."

        self.inventori[nama_barang] -= jumlah
        sisa = self.inventori[nama_barang]
        if sisa == 0:
            del self.inventori[nama_barang]
            return f"Berhasil mengurangi {jumlah} {nama_barang}. Stok habis dan dihapus dari inventori."
        return f"Berhasil mengurangi {jumlah} {nama_barang}. Sisa stok: {sisa}"

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong."
        daftar = "\n".join(f"- {barang}: {stok}" for barang, stok in self.inventori.items())
        return f"Daftar Inventori:\n{daftar}"


# Demonstrasi semua method
manajer = ManajerInventori()

print(manajer.tambah_barang("Kertas HVS (rim)", 40))
print(manajer.tambah_barang("Pulpen", 120))
print(manajer.tambah_barang("Kertas HVS (rim)", 15))
print()
print(manajer.lihat_inventori())
print()
print(manajer.hapus_barang("Pulpen", 45))
print(manajer.hapus_barang("Kertas HVS (rim)", 70))
print()
print(manajer.lihat_inventori())
print()
print(manajer.hapus_barang("Spidol", 3))
print(manajer.hapus_barang("Kertas HVS (rim)", 55))
print()
print(manajer.lihat_inventori())
