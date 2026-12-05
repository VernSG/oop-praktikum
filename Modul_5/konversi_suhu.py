# Muhammad Yusuf Saputra - 202512046

import tkinter as tk


class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("360x210")

        tk.Label(root, text="Celsius ke Fahrenheit", font=("Arial", 14, "bold")).pack(pady=(16, 8))

        frame = tk.Frame(root)
        frame.pack()
        tk.Label(frame, text="Suhu (°C):").grid(row=0, column=0, padx=5)
        self.entry_celsius = tk.Entry(frame, width=15, justify=tk.RIGHT)
        self.entry_celsius.grid(row=0, column=1, padx=5)

        tk.Button(root, text="Konversi", width=12, command=self.konversi).pack(pady=12)
        self.label_hasil = tk.Label(root, text="Hasil: -", font=("Arial", 12))
        self.label_hasil.pack()

    def konversi(self):
        teks = self.entry_celsius.get().strip().replace(",", ".")
        # validasi input: tidak kosong, berupa angka, dan tidak di bawah nol mutlak
        if teks == "":
            self.tampilkan("Masukkan suhu terlebih dahulu.", "red")
            return
        try:
            celsius = float(teks)
        except ValueError:
            self.tampilkan(f"'{teks}' bukan angka.", "red")
            return
        if celsius < -273.15:
            self.tampilkan("Suhu di bawah nol mutlak (-273.15 °C).", "red")
            return
        fahrenheit = celsius * 9 / 5 + 32
        self.tampilkan(f"{celsius:g} °C = {fahrenheit:.2f} °F", "dark green")

    def tampilkan(self, pesan, warna):
        self.label_hasil.config(text=pesan, fg=warna)


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()
