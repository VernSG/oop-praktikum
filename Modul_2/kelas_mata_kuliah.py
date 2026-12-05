# Muhammad Yusuf Saputra - 202512046

class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama


# 2 mata kuliah dan 3 mahasiswa
mk_basis_data = MataKuliah("IF203", "Basis Data")
mk_jaringan = MataKuliah("IF205", "Jaringan Komputer")

m1 = Mahasiswa("202512011", "Rizky Pratama")
m2 = Mahasiswa("202512018", "Nadia Putri")
m3 = Mahasiswa("202512027", "Fikri Ramadhan")

mk_basis_data.tambah_mahasiswa(m1)
mk_basis_data.tambah_mahasiswa(m2)
mk_basis_data.tambah_mahasiswa(m3)
mk_jaringan.tambah_mahasiswa(m2)
mk_jaringan.tambah_mahasiswa(m3)

# menampilkan daftar dan jumlah mahasiswa
for mk in (mk_basis_data, mk_jaringan):
    print(f"{mk.kode} - {mk.nama}")
    print("  Mahasiswa :", ", ".join(mk.daftar_mahasiswa()))
    print("  Jumlah    :", mk.jumlah_mahasiswa(), "mahasiswa")
