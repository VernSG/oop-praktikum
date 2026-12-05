# Muhammad Yusuf Saputra - 202512046

class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    def get_semester(self):
        return self._semester

    def set_semester(self, semester):
        if not 1 <= semester <= 14:
            raise ValueError("Semester harus 1 sampai 14.")
        self._semester = semester

    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk):
        if not 0.0 <= ipk <= 4.0:
            raise ValueError("IPK harus 0.00 sampai 4.00.")
        self.__ipk = ipk

    def tampilkan(self):
        print(f"NIM: {self.nim} | Nama: {self.nama} | "
              f"Semester: {self.get_semester()} | IPK: {self.get_ipk():.2f}")


mhs1 = Mahasiswa("202512031", "Aulia Rahman", 3, 3.48)
mhs2 = Mahasiswa("202512044", "Bagas Wicaksono", 3, 2.97)

print("=== Data Awal ===")
mhs1.tampilkan()
mhs2.tampilkan()

mhs1.set_semester(4)
mhs1.set_ipk(3.61)
mhs2.set_semester(5)
mhs2.set_ipk(3.15)

print("\n=== Setelah Semester dan IPK Diganti ===")
mhs1.tampilkan()
mhs2.tampilkan()

print("\n=== Uji Akses dari Luar Class ===")
print("Public    mhs1.nama      :", mhs1.nama)
print("Protected mhs1._semester :", mhs1._semester)
try:
    print(mhs1.__ipk)
except AttributeError as e:
    print("Private   mhs1.__ipk     : AttributeError ->", e)
print("Name mangling            :", mhs1._Mahasiswa__ipk)
try:
    mhs2.set_ipk(4.5)
except ValueError as e:
    print("Setter menolak IPK 4.5   :", e)
