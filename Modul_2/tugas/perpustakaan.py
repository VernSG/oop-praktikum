# Muhammad Yusuf Saputra - 202512046

class Buku:
    def __init__(self, kode_buku, judul, penulis, stok, lokasi_rak):
        self.kode_buku = kode_buku      # public
        self.judul = judul              # public
        self.penulis = penulis          # public
        self._stok = stok               # protected
        self.__lokasi_rak = lokasi_rak  # private

    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi):
        if not lokasi:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi

    def tambah_stok(self, jumlah=1):
        self._stok += jumlah

    def kurangi_stok(self, jumlah=1):
        if jumlah > self._stok:
            raise ValueError(f"stok '{self.judul}' habis")
        self._stok -= jumlah

    def info(self):
        return (f"[{self.kode_buku}] {self.judul} - {self.penulis} | "
                f"stok: {self._stok} | rak: {self.__lokasi_rak}")


class Peminjaman:
    def __init__(self, buku, tanggal_pinjam):
        self.buku = buku                  # association dengan objek Buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = "-"
        self.status = "Dipinjam"

    def info_peminjaman(self):
        return (f"{self.kode_buku} {self.buku.judul} | pinjam: {self.tanggal_pinjam} | "
                f"kembali: {self.tanggal_kembali} | {self.status}")


class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=3):
        self.id_anggota = id_anggota      # public
        self.nama = nama                  # public
        self._maks_pinjam = maks_pinjam   # protected
        self.__status_aktif = True        # private
        self.daftar_peminjaman = []       # aggregation

    def get_status(self):
        return "Aktif" if self.__status_aktif else "Nonaktif"

    def set_status(self, aktif):
        self.__status_aktif = bool(aktif)

    def sedang_dipinjam(self):
        return [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]

    def pinjam_buku(self, buku, tanggal):
        if not self.__status_aktif:
            raise ValueError(f"anggota {self.nama} tidak aktif")
        if len(self.sedang_dipinjam()) >= self._maks_pinjam:
            raise ValueError(f"{self.nama} sudah mencapai batas pinjam")
        buku.kurangi_stok()
        self.daftar_peminjaman.append(Peminjaman(buku, tanggal))

    def kembalikan_buku(self, kode_buku, tanggal):
        for p in self.sedang_dipinjam():
            if p.kode_buku == kode_buku:
                p.tanggal_kembali = tanggal
                p.status = "Dikembalikan"
                p.buku.tambah_stok()
                return
        raise ValueError(f"{self.nama} tidak sedang meminjam {kode_buku}")

    def info(self):
        return (f"{self.id_anggota} - {self.nama} | status: {self.get_status()} | "
                f"maks pinjam: {self._maks_pinjam} | sedang dipinjam: {len(self.sedang_dipinjam())}")


class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.koleksi = {}   # composition: objek Buku dibuat dan dimiliki perpustakaan

    def tambah_buku(self, kode_buku, judul, penulis, stok, lokasi_rak):
        self.koleksi[kode_buku] = Buku(kode_buku, judul, penulis, stok, lokasi_rak)
        return self.koleksi[kode_buku]

    def tampilkan_buku(self):
        for buku in self.koleksi.values():
            print(" ", buku.info())


def tampilkan_peminjaman(anggota):
    print(f"Peminjaman {anggota.nama}:")
    for p in anggota.daftar_peminjaman:
        print("  -", p.info_peminjaman())


if __name__ == "__main__":
    perpus = Perpustakaan("Perpustakaan STITEK")
    b1 = perpus.tambah_buku("B01", "Laskar Pelangi", "Andrea Hirata", 2, "Rak A-1")
    b2 = perpus.tambah_buku("B02", "Bumi Manusia", "Pramoedya A. Toer", 1, "Rak A-2")
    b3 = perpus.tambah_buku("B03", "Algoritma dan Pemrograman", "Rinaldi Munir", 3, "Rak C-4")

    a1 = Anggota("AG01", "Rizky Pratama")
    a2 = Anggota("AG02", "Nadia Putri", maks_pinjam=2)

    print(f"=== {perpus.nama}: Koleksi Awal ===")
    perpus.tampilkan_buku()

    a1.pinjam_buku(b1, "01-12-2026")
    a1.pinjam_buku(b3, "01-12-2026")
    a2.pinjam_buku(b2, "02-12-2026")
    print("\n=== Setelah Peminjaman ===")
    perpus.tampilkan_buku()
    try:
        a1.pinjam_buku(b2, "03-12-2026")
    except ValueError as e:
        print("Gagal pinjam:", e)

    a1.kembalikan_buku("B01", "05-12-2026")
    b3.set_lokasi_rak("Rak C-5")
    a2.set_status(False)
    try:
        a2.pinjam_buku(b1, "06-12-2026")
    except ValueError as e:
        print("Gagal pinjam:", e)

    print("\n=== Setelah Pengembalian ===")
    perpus.tampilkan_buku()
    print("\n=== Informasi Anggota ===")
    print(" ", a1.info())
    print(" ", a2.info())
    print()
    tampilkan_peminjaman(a1)
    tampilkan_peminjaman(a2)
