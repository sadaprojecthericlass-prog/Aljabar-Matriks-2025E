def matriks_3x3(name):
    print(f"Masukkan 3 angka setiap baris untuk matriks {name} (format: 1 2 3):")
    matrix = [] # untuk menampung baris matriks
    for i in range(3):
        row = list(map(int, input(f"Baris {i+1}: ").split())) 
        if len(row) != 3:
            print("Baris harus berisi 3 angka. Silahkan ulangin mengisi baris ini.")
            return matriks_3x3(name) 
        matrix.append(row) # Menambahkan baris > matriks
    return matrix 

def kali_matriks(A, B):
    AB = [[0 for _ in range(3)] for _ in range(3)] 
    for i in range(3): # A
        for j in range(3): # B
            AB[i][j] = (A[i][0]*B[0][j] + A[i][1]*B[1][j] + A[i][2]*B[2][j])
    return AB

# nama matriksnya ketika user input
A = matriks_3x3("A")
B = matriks_3x3("B")

# Perhitungan perkaliannya
AB = kali_matriks(A, B)
print("\nHasil dari perkalian matriks AB:")
for row in AB:
    print(row)


# Nama Anggota Kelompok:
# 1. Desminica Maharani Siregar       NIM: 25031554190
# 2. Nela Elvareta Destya Maharani    NIM: 25031554056
# 3. Ummul Lutfiah                    NIM: 25031554167