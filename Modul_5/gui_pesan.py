# Muhammad Yusuf Saputra - 202512046

import tkinter as tk
from tkinter import messagebox


class AplikasiPesan:
    def __init__(self, root):
        self.root = root
        self.root.title("Kirim Pesan")
        self.root.geometry("340x190")

        # 1. Label
        self.label = tk.Label(root, text="Tulis pesan singkat:", font=("Arial", 12))
        self.label.pack(pady=(18, 6))

        # 2. Entry
        self.entry = tk.Entry(root, width=32)
        self.entry.pack(pady=6)

        # 3. Button: tampilkan isi Entry dan hapus isi Entry
        frame = tk.Frame(root)
        frame.pack(pady=12)
        tk.Button(frame, text="Tampilkan", width=10, command=self.tampilkan).pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Hapus", width=10, command=self.hapus).pack(side=tk.LEFT, padx=5)

    def tampilkan(self):
        isi = self.entry.get().strip()
        if isi:
            messagebox.showinfo("Isi Entry", f"Pesan Anda:\n{isi}")
        else:
            messagebox.showwarning("Peringatan", "Entry masih kosong!")

    def hapus(self):
        self.entry.delete(0, tk.END)
        self.entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPesan(root)
    root.mainloop()
