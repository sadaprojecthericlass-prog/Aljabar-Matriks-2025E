# Matriks Eliminasi Gauss-Jordan.py kelompok 4
#Anggota kelompok:
#Jovan Rio Fernando(25031554017)
#Revaldo Meisya Nadin Rifai (25031554064)
#Parama Zaidan Harandi (25031554157)

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import numpy as np


class GaussJordanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔢 Eliminasi Gauss-Jordan 3×3")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#f5f7fa")

        # === Header ===
        header = tk.Label(
            root,
            text="Penyelesaian SPL 3×3 dengan Eliminasi Gauss-Jordan",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=12
        )
        header.pack(fill="x")

        # === Input Frame ===
        input_frame = tk.LabelFrame(root, text="Masukkan Koefisien & Konstanta", font=(
            "Arial", 12), padx=15, pady=10, bg="#ffffff")
        input_frame.pack(pady=15, padx=20, fill="x")

        # Label kolom
        cols = ["x", "y", "z", "konstanta"]
        for j, col in enumerate(cols):
            tk.Label(input_frame, text=col, font=("Arial", 11, "bold"),
                     bg="#ffffff").grid(row=0, column=j+1, padx=8)

        self.entries = []
        for i in range(3):  # 3 baris
            tk.Label(input_frame, text=f"Baris {i+1}:", font=(
                "Arial", 11), bg="#ffffff").grid(row=i+1, column=0, padx=5, pady=5)
            row_entries = []
            for j in range(4):  # 4 kolom (x, y, z, b)
                ent = tk.Entry(input_frame, width=10, font=(
                    "Courier", 12), justify="center", relief="solid", borderwidth=1)
                ent.grid(row=i+1, column=j+1, padx=6, pady=5)
                row_entries.append(ent)
            self.entries.append(row_entries)

        # Tombol Hitung & Reset
        btn_frame = tk.Frame(root, bg="#f5f7fa")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="🚀 Hitung", command=self.calculate, bg="#27ae60",
                  fg="white", font=("Arial", 11, "bold"), width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="↺ Reset", command=self.reset, bg="#e74c3c", fg="white", font=(
            "Arial", 11, "bold"), width=12).pack(side="left", padx=5)

        # === Output Frame ===
        output_frame = tk.LabelFrame(root, text="Hasil & Langkah Penyelesaian", font=(
            "Arial", 12), padx=15, pady=10, bg="#ffffff")
        output_frame.pack(pady=10, padx=20, fill="both", expand=True)

        # Area teks scrollable
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            width=80,
            height=20,
            font=("Courier", 10),
            wrap=tk.WORD,
            bg="#fdfdfd",
            relief="sunken",
            borderwidth=1
        )
        self.output_text.pack(fill="both", expand=True)

        # Solusi singkat
        self.sol_label = tk.Label(
            root,
            text="Solusi: —",
            font=("Arial", 13, "bold"),
            fg="#2980b9",
            bg="#f5f7fa",
            pady=8
        )
        self.sol_label.pack()

        self.reset()

    def get_matrix(self):
        """Ambil input dari entry → return np.array 3x4 atau None jika error"""
        mat = np.zeros((3, 4), dtype=float)
        try:
            for i in range(3):
                for j in range(4):
                    val = self.entries[i][j].get().strip()
                    if val == "":
                        raise ValueError(f"Baris {i+1}, Kolom {j+1} kosong!")
                    mat[i, j] = float(val)
            return mat
        except ValueError as e:
            messagebox.showerror(
                "❌ Input Error", f"Input tidak valid!\n{e}\nPastikan semua kotak diisi dengan angka.")
            return None

    def print_to_output(self, text):
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)

    def format_row(self, row):
        return "[" + "  ".join(f"{x:8.4g}" for x in row) + "]"

    def calculate(self):
        self.output_text.delete(1.0, tk.END)
        self.sol_label.config(text="Solusi: —")

        A_orig = self.get_matrix()
        if A_orig is None:
            return

        self.print_to_output("=== Matriks Augmented Awal ===")
        for i in range(3):
            self.print_to_output(self.format_row(A_orig[i]))

        A = A_orig.copy()
        steps = []

        # --- Langkah 1: Kolom 0 ---
        self.print_to_output("\n🔹 Langkah 1: Pivot kolom 1 (x)")
        # Tukar jika pivot nol
        if abs(A[0, 0]) < 1e-10:
            swapped = False
            for r in range(1, 3):
                if abs(A[r, 0]) > 1e-10:
                    A[[0, r]] = A[[r, 0]]
                    self.print_to_output(f"→ Tukar baris 1 ↔ baris {r+1}")
                    self.print_to_output(
                        "\n".join(self.format_row(A[i]) for i in range(3)))
                    swapped = True
                    break
            if not swapped:
                self.print_to_output(
                    "⚠️ Kolom pertama semua nol — sistem singular.")

        if abs(A[0, 0]) > 1e-10:
            A[0] = A[0] / A[0, 0]
            self.print_to_output(f"→ Baris 1 dibagi {A[0, 0]:.4g}")
            self.print_to_output(self.format_row(A[0]))

        for r in range(1, 3):
            factor = A[r, 0]
            if abs(factor) > 1e-10:
                A[r] = A[r] - factor * A[0]
                self.print_to_output(
                    f"→ Baris {r+1} = Baris {r+1} - ({factor:.4g}) × Baris 1")
                self.print_to_output(self.format_row(A[r]))

        # --- Langkah 2: Kolom 1 ---
        self.print_to_output("\n🔹 Langkah 2: Pivot kolom 2 (y)")
        if abs(A[1, 1]) < 1e-10:
            if abs(A[2, 1]) > 1e-10:
                A[[1, 2]] = A[[2, 1]]
                self.print_to_output("→ Tukar baris 2 ↔ baris 3")
                self.print_to_output(
                    "\n".join(self.format_row(A[i]) for i in range(3)))

        if abs(A[1, 1]) > 1e-10:
            A[1] = A[1] / A[1, 1]
            self.print_to_output(f"→ Baris 2 dibagi {A[1, 1]:.4g}")
            self.print_to_output(self.format_row(A[1]))

        for r in [0, 2]:
            factor = A[r, 1]
            if abs(factor) > 1e-10:
                A[r] = A[r] - factor * A[1]
                self.print_to_output(
                    f"→ Baris {r+1} = Baris {r+1} - ({factor:.4g}) × Baris 2")
                self.print_to_output(self.format_row(A[r]))

        # --- Langkah 3: Kolom 2 ---
        self.print_to_output("\n🔹 Langkah 3: Pivot kolom 3 (z)")
        if abs(A[2, 2]) < 1e-10:
            self.print_to_output(
                "⚠️ Pivot ketiga nol — periksa konsistensi...")
        else:
            A[2] = A[2] / A[2, 2]
            self.print_to_output(f"→ Baris 3 dibagi {A[2, 2]:.4g}")
            self.print_to_output(self.format_row(A[2]))

            for r in [0, 1]:
                factor = A[r, 2]
                if abs(factor) > 1e-10:
                    A[r] = A[r] - factor * A[2]
                    self.print_to_output(
                        f"→ Baris {r+1} = Baris {r+1} - ({factor:.4g}) × Baris 3")
                    self.print_to_output(self.format_row(A[r]))

        # === Hasil Akhir ===
        self.print_to_output("\n" + "="*50)
        self.print_to_output("✅ Matriks Hasil (Bentuk RREF):")
        for i in range(3):
            self.print_to_output(self.format_row(A[i]))

        # Analisis solusi
        inconsistent = False
        infinite = False
        for i in range(3):
            if np.allclose(A[i, :3], 0) and not np.isclose(A[i, 3], 0):
                inconsistent = True
            elif np.allclose(A[i, :3], 0) and np.isclose(A[i, 3], 0):
                infinite = True

        if inconsistent:
            sol_text = "❌ TIDAK ADA SOLUSI (sistem tidak konsisten)"
            self.sol_label.config(text=sol_text, fg="#e74c3c")
        elif infinite:
            sol_text = "♾️ TAK HINGGA SOLUSI (sistem dependen)"
            self.sol_label.config(text=sol_text, fg="#f39c12")
        else:
            x, y, z = A[0, 3], A[1, 3], A[2, 3]
            sol_text = f"x = {x:.6g},   y = {y:.6g},   z = {z:.6g}"
            self.sol_label.config(text=f"✅ Solusi: {sol_text}", fg="#27ae60")

    def reset(self):
        for i in range(3):
            for j in range(4):
                self.entries[i][j].delete(0, tk.END)
                # Isi contoh default (opsional)
                example = [[2, 1, -1, 8],
                           [-3, -1, 2, -11],
                           [-2, 1, 2, -3]]
                self.entries[i][j].insert(0, str(example[i][j]))
        self.output_text.delete(1.0, tk.END)
        self.sol_label.config(text="Solusi: —", fg="#2980b9")


# Jalankan GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = GaussJordanApp(root)
    root.mainloop()
