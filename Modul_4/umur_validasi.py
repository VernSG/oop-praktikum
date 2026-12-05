# Muhammad Yusuf Saputra - 202512046

class UmurTidakValidError(Exception):
    """Kesalahan dasar untuk umur yang tidak masuk akal."""


class UmurTerlaluMudaError(UmurTidakValidError):
    """Dilempar jika umur di bawah 5 tahun."""


class UmurTerlaluTuaError(UmurTidakValidError):
    """Dilempar jika umur di atas 100 tahun."""


class AkunTidakDiizinkanError(Exception):
    """Dilempar jika umur belum 18 tahun saat mendaftar akun."""


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError(f"Umur {umur} terlalu muda, minimal 5 tahun.")
    if umur > 100:
        raise UmurTerlaluTuaError(f"Umur {umur} terlalu tua, maksimal 100 tahun.")
    return umur


def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError(f"Umur {umur} belum boleh membuat akun (minimal 18).")
    return f"Akun berhasil dibuat untuk pengguna berumur {umur} tahun."


def minta_umur():
    while True:   # ulangi sampai input valid
        try:
            return set_umur(int(input("Masukkan umur: ")))
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except UmurTidakValidError as e:
            print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    umur = minta_umur()
    print("Umur berhasil disimpan:", umur)
    try:
        print(daftar_akun(umur))
    except AkunTidakDiizinkanError as e:
        print(f"{type(e).__name__}: {e}")
