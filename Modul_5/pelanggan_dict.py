# Muhammad Yusuf Saputra - 202512046

class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.id_pelanggan} | {self.nama:<15} | {self.email}"


data_pelanggan = {}   # key: id_pelanggan, value: objek Pelanggan


def tambah_pelanggan(pelanggan):
    if pelanggan.id_pelanggan in data_pelanggan:
        print(f"Gagal: ID {pelanggan.id_pelanggan} sudah terdaftar.")
        return
    data_pelanggan[pelanggan.id_pelanggan] = pelanggan
    print(f"Ditambahkan: {pelanggan.nama}")


def hapus_pelanggan(id_pelanggan):
    pelanggan = data_pelanggan.pop(id_pelanggan, None)
    print(f"Dihapus: {pelanggan.nama}" if pelanggan else f"Gagal: ID {id_pelanggan} tidak ada.")


def cari_pelanggan(id_pelanggan):
    return data_pelanggan.get(id_pelanggan)


def tampilkan_semua():
    print(f"--- Daftar Pelanggan ({len(data_pelanggan)}) ---")
    for pelanggan in data_pelanggan.values():
        print(pelanggan.info())


tambah_pelanggan(Pelanggan("C01", "Mega Wulandari", "mega.w@mail.com"))
tambah_pelanggan(Pelanggan("C02", "Teguh Santoso", "teguh.s@mail.com"))
tambah_pelanggan(Pelanggan("C03", "Fajar Nugroho", "fajar.n@mail.com"))
tambah_pelanggan(Pelanggan("C02", "Teguh Santoso", "teguh.s@mail.com"))
tampilkan_semua()

for id_cari in ("C03", "C09"):
    hasil = cari_pelanggan(id_cari)
    print(f"\nCari {id_cari}:", hasil.info() if hasil else "tidak ditemukan")

print()
hapus_pelanggan("C01")
hapus_pelanggan("C07")
tampilkan_semua()
