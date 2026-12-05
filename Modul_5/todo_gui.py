# Muhammad Yusuf Saputra - 202512046

import tkinter as tk
from tkinter import ttk, messagebox


class Tugas:
    def __init__(self, judul, tenggat):
        self.judul = judul
        self.tenggat = tenggat
        self.selesai = False

    def status(self):
        return "Selesai" if self.selesai else "Belum"


class AplikasiTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("540x360")
        self.daftar_tugas = []   # list of objects Tugas

        form = tk.Frame(root, padx=10, pady=8)
        form.pack()
        tk.Label(form, text="Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(form, width=36)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=3)
        tk.Label(form, text="Tenggat:").grid(row=1, column=0, sticky=tk.W)
        self.entry_tenggat = tk.Entry(form, width=36)
        self.entry_tenggat.grid(row=1, column=1, padx=5, pady=3)

        tombol = tk.Frame(root)
        tombol.pack()
        for teks, aksi in (("Tambah", self.tambah), ("Edit", self.edit),
                           ("Tandai Selesai", self.tandai_selesai), ("Hapus", self.hapus)):
            tk.Button(tombol, text=teks, width=11, command=aksi).pack(side=tk.LEFT, padx=3)

        self.tree = ttk.Treeview(root, columns=("judul", "tenggat", "status"), show="headings", height=8)
        for kolom, judul, lebar in (("judul", "Tugas", 280), ("tenggat", "Tenggat", 110),
                                    ("status", "Status", 90)):
            self.tree.heading(kolom, text=judul)
            self.tree.column(kolom, width=lebar)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form)

    def tampilkan(self):
        self.tree.delete(*self.tree.get_children())
        for i, t in enumerate(self.daftar_tugas):
            self.tree.insert("", tk.END, iid=str(i), values=(t.judul, t.tenggat, t.status()))

    def baca_form(self):
        judul = self.entry_judul.get().strip()
        tenggat = self.entry_tenggat.get().strip()
        if not judul or not tenggat:
            messagebox.showwarning("Peringatan", "Tugas dan tenggat wajib diisi!")
            return None
        return judul, tenggat

    def terpilih(self):
        pilih = self.tree.selection()
        if not pilih:
            messagebox.showwarning("Peringatan", "Pilih tugas pada tabel terlebih dahulu!")
            return None
        return self.daftar_tugas[int(pilih[0])]

    def isi_form(self, event=None):
        pilih = self.tree.selection()
        if pilih:
            t = self.daftar_tugas[int(pilih[0])]
            self.kosongkan()
            self.entry_judul.insert(0, t.judul)
            self.entry_tenggat.insert(0, t.tenggat)

    def kosongkan(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_tenggat.delete(0, tk.END)

    def tambah(self):
        data = self.baca_form()
        if data:
            self.daftar_tugas.append(Tugas(*data))
            self.tampilkan()
            self.kosongkan()

    def edit(self):
        t = self.terpilih()
        data = self.baca_form() if t else None
        if data:
            t.judul, t.tenggat = data
            self.tampilkan()

    def tandai_selesai(self):
        t = self.terpilih()
        if t:
            t.selesai = True
            self.tampilkan()

    def hapus(self):
        t = self.terpilih()
        if t:
            self.daftar_tugas.remove(t)
            self.tampilkan()
            self.kosongkan()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodo(root)
    root.mainloop()
