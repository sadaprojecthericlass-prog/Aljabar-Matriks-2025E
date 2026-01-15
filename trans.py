#Materi : Transpose Matriks dan Sifat-sifatnya
#Kelompok 2:
# Ibnu A. Zahran Latua | 25031554053
# Farid Aufa Rafiki | 25031554088
# Rafli Akbar Maulana | 25031554256


# #matriks transpose dan sifat-sifatnya
def transpose(M):
    return [[M[j][i] for j in range(len(M))]
            for i in range(len(M[0]))]

def tambah(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def kali_skalar(k, A):
    return [[k * A[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def kali_matriks(A, B):
    hasil = [[0 for _ in range(len(B[0]))]
             for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                hasil[i][j] += A[i][k] * B[k][j]
    return hasil

# #matriks contoh 3x3
A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
B = [
    [1, 4, 3],
    [3, 1, 3],
    [0, 6, 1]
]

k = 2

print("PILIH SIFAT MATRIKS TRANSPOSE")
print("1. (Aᵀ)ᵀ = A")
print("2. (A + B)ᵀ = Aᵀ + Bᵀ")
print("3. (kA)ᵀ = kAᵀ")
print("4. (AB)ᵀ = BᵀAᵀ")

sifat = int(input("Masukkan pilihan sifat (1-4): "))

print("\nHasil Transpose:")

if sifat == 1:
    hasil = transpose(transpose(A))

elif sifat == 2:
    hasil = transpose(tambah(A, B))

elif sifat == 3:
    hasil = transpose(kali_skalar(k, A))

elif sifat == 4:
    hasil = transpose(kali_matriks(A, B))

else:
    print("Pilihan tidak valid")
    exit()

for baris in hasil:
    print(baris)
