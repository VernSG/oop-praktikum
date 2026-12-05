# Muhammad Yusuf Saputra - 202512046

class Nilai:
    def __init__(self, kode_mk, skor):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []   # aggregation

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    def rata_rata(self):
        if not self.daftar_nilai:
            return 0
        return round(sum(n.skor for n in self.daftar_nilai) / len(self.daftar_nilai), 2)


class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []   # aggregation

    def tambah_matakuliah(self, mk):
        self.daftar_matakuliah.append(mk)


class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []   # composition

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi, semua_mahasiswa):
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 40)


if __name__ == "__main__":
    uni = Universitas("STITEK Bontang")
    prodi_ti = uni.buat_program("Teknik Informatika")
    prodi_ti.tambah_matakuliah(MataKuliah("TI101", "Pemrograman Dasar"))
    prodi_ti.tambah_matakuliah(MataKuliah("TI102", "Struktur Data"))

    # a. dua program studi baru, b. masing-masing dua mata kuliah
    prodi_tk = uni.buat_program("Teknik Kimia")
    prodi_tk.tambah_matakuliah(MataKuliah("TK201", "Kimia Dasar"))
    prodi_tk.tambah_matakuliah(MataKuliah("TK202", "Termodinamika"))
    prodi_tin = uni.buat_program("Teknik Industri")
    prodi_tin.tambah_matakuliah(MataKuliah("TIN301", "Ergonomi"))
    prodi_tin.tambah_matakuliah(MataKuliah("TIN302", "Riset Operasi"))

    # c. tiga mahasiswa beserta nilainya
    m1 = Mahasiswa("25001", "Rizky")
    m2 = Mahasiswa("25002", "Nadia")
    m3 = Mahasiswa("25003", "Fikri")
    m1.tambah_nilai(Nilai("TI101", 88))
    m1.tambah_nilai(Nilai("TI102", 81))
    m1.tambah_nilai(Nilai("TIN301", 76))
    m2.tambah_nilai(Nilai("TK201", 92))
    m2.tambah_nilai(Nilai("TK202", 85))
    m3.tambah_nilai(Nilai("TIN301", 70))
    m3.tambah_nilai(Nilai("TIN302", 79))
    m3.tambah_nilai(Nilai("TI101", 83))

    # d. mata kuliah setiap program studi
    print(f"=== Mata Kuliah per Program Studi {uni.nama} ===")
    for p in uni.programs:
        print(f"{p.nama}: " + ", ".join(f"{mk.kode} {mk.nama}" for mk in p.daftar_matakuliah))

    # e. daftar nilai dan f. rata-rata setiap mahasiswa
    print("\n=== Nilai dan Rata-rata Mahasiswa ===")
    for m in (m1, m2, m3):
        nilai = ", ".join(f"{n.kode_mk}={n.skor}" for n in m.daftar_nilai)
        print(f"{m.nim} {m.nama}: {nilai} | rata-rata {m.rata_rata()}")

    # g. report_program untuk setiap program studi
    print()
    for p in uni.programs:
        report_program(p, [m1, m2, m3])
