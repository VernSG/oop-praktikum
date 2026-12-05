# Muhammad Yusuf Saputra - 202512046

import tkinter as tk
from tkinter import ttk, messagebox

JURUSAN = ("Teknik Informatika", "Teknik Kimia", "Teknik Industri")


class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return f"{self.nim} | {self.nama} | {self.jurusan} | IPK {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        if not 0.0 <= ipk_baru <= 4.0:
            raise ValueError("IPK harus di antara 0.00 dan 4.00")
        self.ipk = ipk_baru


class DataMahasiswa:
    def __init__(self):
        self.data = {}   # dictionary: NIM -> objek Mahasiswa

    def tambah(self, mhs):
        if mhs.nim in self.data:
            raise ValueError(f"NIM {mhs.nim} sudah terdaftar")
        self.data[mhs.nim] = mhs

    def hapus(self, nim):
        return self.data.pop(nim)

    def cari(self, kata):
        kata = kata.lower()
        return [m for m in self.data.values() if kata in m.nim or kata in m.nama.lower()]

    def semua(self, jurusan="Semua"):
        return [m for m in self.data.values() if jurusan == "Semua" or m.jurusan == jurusan]

    def rata_rata(self):
        return sum(m.ipk for m in self.data.values()) / len(self.data) if self.data else 0.0

    def tertinggi(self):
        return max(self.data.values(), key=lambda m: m.ipk, default=None)

    def ekspor(self, nama_file):
        with open(nama_file, "w", encoding="utf-8") as f:
            for m in self.data.values():
                f.write(m.info() + "\n")
        return len(self.data)


class AplikasiMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("700x520")
        self.koleksi = DataMahasiswa()

        # frame input data mahasiswa
        form = tk.LabelFrame(root, text="Data Mahasiswa", padx=10, pady=6)
        form.pack(fill=tk.X, padx=10, pady=(10, 4))
        tk.Label(form, text="NIM").grid(row=0, column=0, sticky=tk.W)
        self.entry_nim = tk.Entry(form, width=22)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=2)
        tk.Label(form, text="Nama").grid(row=1, column=0, sticky=tk.W)
        self.entry_nama = tk.Entry(form, width=22)
        self.entry_nama.grid(row=1, column=1, padx=5, pady=2)
        tk.Label(form, text="Jurusan").grid(row=0, column=2, sticky=tk.W, padx=(15, 0))
        self.combo_jurusan = ttk.Combobox(form, values=JURUSAN, state="readonly", width=20)
        self.combo_jurusan.grid(row=0, column=3, padx=5, pady=2)
        tk.Label(form, text="IPK").grid(row=1, column=2, sticky=tk.W, padx=(15, 0))
        self.entry_ipk = tk.Entry(form, width=22)
        self.entry_ipk.grid(row=1, column=3, padx=5, pady=2)

        # tombol CRUD
        tombol = tk.Frame(root)
        tombol.pack(pady=4)
        for teks, aksi in (("Tambah", self.tambah), ("Update IPK", self.update),
                           ("Hapus", self.hapus), ("Bersihkan", self.kosongkan)):
            tk.Button(tombol, text=teks, width=11, command=aksi).pack(side=tk.LEFT, padx=4)

        # pencarian dan filter
        cari = tk.Frame(root)
        cari.pack(fill=tk.X, padx=10, pady=4)
        tk.Label(cari, text="Cari NIM/Nama").pack(side=tk.LEFT)
        self.entry_cari = tk.Entry(cari, width=18)
        self.entry_cari.pack(side=tk.LEFT, padx=5)
        tk.Button(cari, text="Cari", command=self.cari).pack(side=tk.LEFT)
        tk.Label(cari, text="Filter jurusan").pack(side=tk.LEFT, padx=(20, 5))
        self.combo_filter = ttk.Combobox(cari, values=("Semua",) + JURUSAN, state="readonly", width=18)
        self.combo_filter.set("Semua")
        self.combo_filter.pack(side=tk.LEFT)
        self.combo_filter.bind("<<ComboboxSelected>>", lambda e: self.tampilkan())

        # treeview daftar mahasiswa
        kolom = (("nim", "NIM", 110), ("nama", "Nama", 200), ("jurusan", "Jurusan", 170), ("ipk", "IPK", 70))
        self.tree = ttk.Treeview(root, columns=[k[0] for k in kolom], show="headings", height=9)
        for kode, judul, lebar in kolom:
            self.tree.heading(kode, text=judul)
            self.tree.column(kode, width=lebar)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=4)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form)

        # fitur tambahan
        bawah = tk.Frame(root)
        bawah.pack(pady=4)
        for teks, aksi in (("Rata-rata IPK", self.rata_rata), ("IPK Tertinggi", self.tertinggi),
                           ("Ekspor ke TXT", self.ekspor)):
            tk.Button(bawah, text=teks, width=13, command=aksi).pack(side=tk.LEFT, padx=4)
        self.status = tk.Label(root, text="Belum ada data.", anchor=tk.W, fg="navy")
        self.status.pack(fill=tk.X, padx=10, pady=(2, 8))

    def baca_form(self):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get()
        if not nim.isdigit() or len(nim) != 9:
            raise ValueError("NIM harus 9 digit angka")
        if not nama:
            raise ValueError("Nama tidak boleh kosong")
        if not jurusan:
            raise ValueError("Pilih jurusan terlebih dahulu")
        try:
            ipk = float(self.entry_ipk.get().replace(",", "."))
        except ValueError:
            raise ValueError("IPK harus berupa angka, contoh 3.25")
        mhs = Mahasiswa(nim, nama, jurusan, 0.0)
        mhs.update_ipk(ipk)
        return mhs

    def tambah(self):
        try:
            mhs = self.baca_form()
            self.koleksi.tambah(mhs)
        except ValueError as e:
            messagebox.showerror("Input tidak valid", str(e))
            return
        self.tampilkan(f"Ditambahkan: {mhs.info()}")
        self.kosongkan()

    def update(self):
        nim = self.entry_nim.get().strip()
        if nim not in self.koleksi.data:
            messagebox.showerror("Update gagal", "NIM tidak ditemukan")
            return
        try:
            self.koleksi.data[nim].update_ipk(float(self.entry_ipk.get().replace(",", ".")))
        except ValueError as e:
            messagebox.showerror("Update gagal", str(e))
            return
        self.tampilkan(f"IPK diperbarui: {self.koleksi.data[nim].info()}")

    def hapus(self):
        nim = self.entry_nim.get().strip()
        if nim not in self.koleksi.data:
            messagebox.showerror("Hapus gagal", "NIM tidak ditemukan")
            return
        mhs = self.koleksi.hapus(nim)
        self.tampilkan(f"Dihapus: {mhs.nama} ({mhs.nim})")
        self.kosongkan()

    def cari(self):
        kata = self.entry_cari.get().strip()
        hasil = self.koleksi.cari(kata) if kata else self.koleksi.semua()
        self.isi_tabel(hasil)
        self.status.config(text=f"Hasil pencarian '{kata}': {len(hasil)} mahasiswa")

    def tampilkan(self, pesan=None):
        data = self.koleksi.semua(self.combo_filter.get())
        self.isi_tabel(data)
        self.status.config(text=pesan or f"Filter {self.combo_filter.get()}: {len(data)} mahasiswa")

    def isi_tabel(self, daftar):
        self.tree.delete(*self.tree.get_children())
        for m in daftar:
            self.tree.insert("", tk.END, iid=m.nim, values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))

    def isi_form(self, event=None):
        pilih = self.tree.selection()
        if pilih:
            m = self.koleksi.data[pilih[0]]
            self.kosongkan()
            self.entry_nim.insert(0, m.nim)
            self.entry_nama.insert(0, m.nama)
            self.combo_jurusan.set(m.jurusan)
            self.entry_ipk.insert(0, f"{m.ipk:.2f}")

    def kosongkan(self):
        for entry in (self.entry_nim, self.entry_nama, self.entry_ipk):
            entry.delete(0, tk.END)
        self.combo_jurusan.set("")

    def rata_rata(self):
        self.status.config(text=f"Rata-rata IPK {len(self.koleksi.data)} mahasiswa: "
                                f"{self.koleksi.rata_rata():.2f}")

    def tertinggi(self):
        m = self.koleksi.tertinggi()
        self.status.config(text=f"IPK tertinggi: {m.info()}" if m else "Belum ada data.")

    def ekspor(self):
        jumlah = self.koleksi.ekspor("data_mahasiswa.txt")
        messagebox.showinfo("Ekspor selesai", f"{jumlah} data mahasiswa disimpan ke data_mahasiswa.txt")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMahasiswa(root)
    root.mainloop()
