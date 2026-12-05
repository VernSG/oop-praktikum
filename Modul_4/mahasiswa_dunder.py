# Muhammad Yusuf Saputra - 202512046

class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __len__(self):
        return len(self.nama)

    def __eq__(self, other):
        return self.nilai == other.nilai

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor


m1 = Mahasiswa("Larasati", 86)
m2 = Mahasiswa("Gilang Ramadhan", 78)
m3 = Mahasiswa("Putu Ayu", 86)

print("=== Representasi String ===")
for m in (m1, m2, m3):
    print(m, f"(panjang nama: {len(m)})")

print("\n=== Perbandingan dengan == ===")
print("m1 == m3 :", m1 == m3)
print("m1 == m2 :", m1 == m2)

print("\n=== Operasi Matematika ===")
print("m1 + m2  :", m1 + m2)
print("m1 * 2   :", m1 * 2)

print("\n=== Urut Nilai dengan sorted() ===")
for m in sorted([m1, m2, m3], key=lambda x: x.nilai):
    print(" ", m)
