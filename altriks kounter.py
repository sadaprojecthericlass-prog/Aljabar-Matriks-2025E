'''
-- Program Invers Matriks - Metode Kounter --

Nama Anggota Kelompok 7 :
Salum Nur Anisa Septriani (25031554046)
Bulan Syafitri (25031554048)
Syabina Suwardhana Poetri (25031554150)

Matriks A = [[1,2,3], [1,3,3], [1,2,4]]
'''

import numpy as np

def cetak_matriks(M, judul=""):
    if judul:
        print(f"\n{judul}")
    for baris in M:
        print("[ ", end="")
        for nilai in baris:
            print(f"{nilai:5.0f} ", end="")
        print("]")

# Fungsi untuk tampilkan matriks augmented dengan garis |
def cetak_augmented(M, judul=""):
    if judul:
        print(f"\n{judul}")
    n = 3  
    for baris in M:
        print("[ ", end="")
        for i, nilai in enumerate(baris):
            if i == n:  
                print("| ", end="")
            print(f"{nilai:5.0f} ", end="")
        print("]")

print("="*70)
print("INVERS MATRIKS 3X3 METODE KOUNTER - TRANSFORMASI BARIS ELEMENTER")
print("="*70)
input("Tekan ENTER untuk memulai...")


# Matriks A dari soal
A = np.array([
    [1.0, 2.0, 3.0],
    [1.0, 3.0, 3.0],
    [1.0, 2.0, 4.0]
])

cetak_matriks(A, "\nMatriks A:")
print("\nA Inversnya adalah?")
input("Tekan ENTER")

print("\nMulai perhitungannya yuk! ^^")
input("Tekan ENTER")

# Langkah 1: Bentuk [A|I]
I = np.eye(3)  # matriks identitas 3x3
M = np.hstack((A, I))  # gabungkan A dan I secara horizontal
cetak_augmented(M, "\nLangkah 1: Bentuk (A|In)")
input("Tekan ENTER...")

# Langkah 2: b2 - b1
M[1] = M[1] - M[0]  
cetak_augmented(M, "\nLangkah 2: b2 - b1")
input("Tekan ENTER...")

# Langkah 3: b3 - b1
M[2] = M[2] - M[0] 
cetak_augmented(M, "\nLangkah 3: b3 - b1")
input("Tekan ENTER...")

# Langkah 4: b1 - 3*b3
M[0] = M[0] - 3*M[2]  
cetak_augmented(M, "\nLangkah 4: b1 - 3*b3")
input("Tekan ENTER...")

# Langkah 5: b1 - 2*b2
M[0] = M[0] - 2*M[1]  
cetak_augmented(M, "\nLangkah 5: b1 - 2*b2")
input("Tekan ENTER...")

# Langkah 6: Bentuk (In|A^-1)
cetak_augmented(M, "\nLangkah 6: Bentuk (In|A^-1)")
print("\nBagian kiri sudah jadi identitas!")
print("Sehingga bagian kanan adalah invers A")
input("Tekan ENTER")

# Ambil bagian kanan sebagai A^-1
A_inv = M[:, 3:6]  

print("\n" + "="*70)
print("HASIL AKHIR")
print("="*70)
cetak_matriks(A_inv, "\nMaka, A^-1, adlah =")
input("Tekan ENTER")

# Langkah 7: Hitung 2 x A^-1
print("\n" + "="*70)
print("LANGKAH 7: Hitung 2 x A^-1")
print("="*70)
dua_kali_A_inv = 2 * A_inv  
cetak_matriks(dua_kali_A_inv, "\nJadi, 2 x A^-1 =")
print("\nWOW Hasilnya sama dengan perhitungan manual ✅")
input("Tekan ENTER")

# Langkah 8: Verifikasi A x A^-1 = I
print("\n" + "="*70)
print("LANGKAH 8: PEMBUKTIAN  A x A^-1 = Identitas")
print("="*70)
input("Tekan ENTER")

print("\nProses perkalian matriks A x A^-1:")
cetak_matriks(A, "\nMatriks A =")
cetak_matriks(A_inv, "\nMatriks A^-1 =")

print("\n--- Detail Perhitungan Perkalian Matriks ---")
print("\nRumus: C[i,j] = Σ(A[i,k] × B[k,j])")
print("\nSetiap elemen hasil dihitung dengan:")
input("Tekan ENTER")

# Hitung setiap elemen 
hasil = np.zeros((3, 3))
for i in range(3): 
    for j in range(3): 
        print(f"\nElemen baris {i+1}, kolom {j+1}:")
        print(f"  = ({A[i,0]:.0f})×({A_inv[0,j]:.0f}) + ({A[i,1]:.0f})×({A_inv[1,j]:.0f}) + ({A[i,2]:.0f})×({A_inv[2,j]:.0f})")
        
        # Hitung hasil
        nilai = A[i,0]*A_inv[0,j] + A[i,1]*A_inv[1,j] + A[i,2]*A_inv[2,j]
        hasil[i,j] = nilai
        
        print(f"  = {A[i,0]*A_inv[0,j]:.0f} + {A[i,1]*A_inv[1,j]:.0f} + {A[i,2]*A_inv[2,j]:.0f}")
        print(f"  = {nilai:.0f}")

cetak_matriks(hasil, "\nHasil Akhir A x A^-1 =")
input("Tekan ENTER")

# Cek apakah hasilnya matriks identitas
identitas = np.eye(3)
if np.allclose(hasil, identitas, atol=1e-10):  
    print("\nTERBUKTI! A x A^-1 = Matriks Identitas")
    print("  Artinya A^-1 adalah invers yang benar dari A ✅✅✅")
else:
    print("\n❌ ERROR! Ada kesalahan perhitungan")
input("Tekan Enter")

print("\n" + "="*70)
print("YEAYY PROGRAM SELESAI ^^")
print("\nTerima Kasih ✌︎㋡")
print("="*70)