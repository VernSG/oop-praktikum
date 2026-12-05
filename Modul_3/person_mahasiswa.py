# Muhammad Yusuf Saputra - 202512046

class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"{self.nama}, {self.umur} tahun"


class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)   # atribut nama dan umur diisi oleh Person
        self.nim = nim

    def info(self):
        return f"[{self.nim}] {super().info()} - mahasiswa STITEK"


orang = Person("Hendra Gunawan", 45)
mhs1 = Mahasiswa("Salsabila Azzahra", 19, "202512052")
mhs2 = Mahasiswa("Yoga Prasetyo", 20, "202512060")

for obj in (orang, mhs1, mhs2):
    print(f"{type(obj).__name__:<10}: {obj.info()}")

print("\nmhs1 turunan Person?", isinstance(mhs1, Person))
print("orang turunan Mahasiswa?", isinstance(orang, Mahasiswa))
