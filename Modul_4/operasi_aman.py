# Muhammad Yusuf Saputra - 202512046

def baca_angka(label):
    teks = input(f"Masukkan {label}: ").strip()
    if teks == "":
        raise ValueError(f"{label} masih kosong, ketik angka lalu tekan Enter")
    angka = float(teks)
    if angka < 0:
        raise ValueError(f"{label} bernilai {angka:g}, hanya angka positif yang diperbolehkan")
    return angka


def operasi():
    print("=== Operasi Matematika Aman ===  1. Pembagian  2. Perkalian")
    pilihan = input("Masukkan pilihan (1/2): ").strip()
    try:
        if pilihan not in ("1", "2"):
            raise ValueError("pilihan operasi tidak valid, gunakan 1 atau 2")
        a = baca_angka("angka pertama")
        b = baca_angka("angka kedua")
        hasil = a / b if pilihan == "1" else a * b
    except ZeroDivisionError:
        print("Error: penyebut tidak boleh nol pada operasi pembagian!")
    except ValueError as ve:
        print("Input salah:", ve)
    else:
        simbol = "/" if pilihan == "1" else "x"
        print(f"Hasil operasi: {a:g} {simbol} {b:g} = {hasil:g}")
    finally:
        print("Selesai memproses input.")


if __name__ == "__main__":
    operasi()
