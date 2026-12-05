# Muhammad Yusuf Saputra - 202512046

class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def total_gaji(self):
        return self.gaji_pokok

    def info_gaji(self):
        return f"{self.nama:<16} gaji pokok Rp{self.gaji_pokok:,}"


class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def total_gaji(self):
        return self.gaji_pokok + self.tunjangan

    def info_gaji(self):
        return (f"{self.nama:<16} Manager    | pokok Rp{self.gaji_pokok:,} + "
                f"tunjangan Rp{self.tunjangan:,} = Rp{self.total_gaji():,}")


class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def total_gaji(self):
        return self.gaji_pokok + self.bonus

    def info_gaji(self):
        return (f"{self.nama:<16} Programmer | pokok Rp{self.gaji_pokok:,} + "
                f"bonus Rp{self.bonus:,} = Rp{self.total_gaji():,}")


class Departemen:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_karyawan = []   # composition: list of objects Karyawan

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Departemen {self.nama} ({len(self.daftar_karyawan)} karyawan) ===")
        for k in self.daftar_karyawan:
            print(k.info_gaji())   # polymorphism: method yang sama, hasil sesuai class
        total = sum(k.total_gaji() for k in self.daftar_karyawan)
        print(f"Total pengeluaran gaji: Rp{total:,}")


if __name__ == "__main__":
    m1 = Manager("Dewi Lestari", 12000000, 3500000)
    m2 = Manager("Andi Saputra", 11500000, 3000000)
    p1 = Programmer("Rahmat Hidayat", 9000000, 2000000)
    p2 = Programmer("Intan Permata", 8500000, 2750000)

    dept = Departemen("Teknologi Informasi")
    for k in (m1, m2, p1, p2):
        dept.tambah_karyawan(k)

    dept.tampilkan_karyawan()
