# Muhammad Yusuf Saputra - 202512046

from abc import ABC, abstractmethod


class PoinTidakValidError(Exception):
    """Dilempar jika poin member bernilai negatif."""


class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError(f"poin {poin} tidak valid, poin tidak boleh negatif")
        self.poin = poin

    def akses(self):
        level = "Gold" if self.poin >= 1000 else "Silver" if self.poin >= 500 else "Bronze"
        return f"level {level}, boleh melihat katalog, memakai diskon, dan menukar poin"

    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        return self.poin + other.poin

    def __len__(self):
        return len(self.nama)


def input_poin(nama):
    while True:   # minta ulang sampai poin valid
        teks = input(f"Masukkan poin {nama}: ").strip()
        try:
            if teks == "":
                print("  Poin tidak boleh kosong, silakan isi angka.")
                continue
            return Member(nama, int(teks))
        except ValueError:
            print(f"  ValueError: '{teks}' bukan angka bulat.")
        except PoinTidakValidError as e:
            print("  PoinTidakValidError:", e)


if __name__ == "__main__":
    try:
        Pengguna("Tamu")
    except TypeError as e:
        print("Abstract class:", e)

    m1 = input_poin("Rina Marlina")
    m2 = input_poin("Joko Susilo")

    print()
    for m in (m1, m2):
        print(m)
        print("  Hak akses   :", m.akses())
        print("  Panjang nama:", len(m), "huruf")
    print("Jumlah poin (m1 + m2):", m1 + m2)
