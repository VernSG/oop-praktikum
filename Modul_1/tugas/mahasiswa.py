# Muhammad Yusuf Saputra - 202512046

class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor & instance attributes
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self):
        return (
            f"Halo, saya {self.nama} (NIM: {self.nim}) dari jurusan {self.jurusan}, "
            f"{self.universitas}. IPK saat ini: {self.ipk:.2f}"
        )

    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            return f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk:.2f}"
        return "IPK tidak valid (harus antara 0.00 - 4.00)"

    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        return "Tidak Lulus"


# Instansiasi 3 object mahasiswa dengan data berbeda
mhs1 = Mahasiswa("Andi Pratama", "2023001", "Teknik Informatika", 3.75)
mhs2 = Mahasiswa("Bunga Lestari", "2023002", "Sistem Informasi", 3.15)
mhs3 = Mahasiswa("Candra Wijaya", "2023003", "Teknik Elektro")  # ipk default 0.0

daftar_mahasiswa = [mhs1, mhs2, mhs3]

# Demonstrasi perkenalan_diri() dan predikat_kelulusan()
print("=== Data Awal Mahasiswa ===")
for mhs in daftar_mahasiswa:
    print(mhs.perkenalan_diri())
    print(f"Predikat Kelulusan: {mhs.predikat_kelulusan()}\n")

# Demonstrasi update_ipk() dan perubahan predikat_kelulusan()
print("=== Setelah Update IPK ===")
print(mhs2.update_ipk(3.60))
print(f"Predikat baru {mhs2.nama}: {mhs2.predikat_kelulusan()}")
print(mhs3.update_ipk(2.75))
print(f"Predikat baru {mhs3.nama}: {mhs3.predikat_kelulusan()}")
print(f"\nUniversitas (Class Attribute): {Mahasiswa.universitas}")
