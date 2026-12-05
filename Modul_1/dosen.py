# Muhammad Yusuf Saputra - 202512046

class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}."


# Pembuatan 2 object dosen
dosen1 = Dosen("Dr. Ahmad Fauzi", "0012038501")
dosen2 = Dosen("Siti Rahmawati, M.Kom", "0025079002")

# Pemanggilan method
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Basis Data"))