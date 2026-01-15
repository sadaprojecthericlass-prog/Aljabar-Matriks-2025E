# Nama Anggota Kelompok 11:
# 1. Sabrina Auliya Arindhita (25031554096)
# 2. Aginda Naufal Adil       (25031554245)      
# 3. Lathifa Arinda Febriani  (25031554209)

# Fungsi FPB (Euclid) utk menyederhanakan pecahan
def fpb(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

# Input matriks
def input_matrix():
    print("Masukkan elemen matriks 3x3:")
    M = []
    for i in range(3):
        row = list(map(int, input(f"Baris {i+1} (pisahkan dengan spasi): ").split()))
        M.append(row)
    return M

# Tampilkan matriks
def print_matrix(M):
    for row in M:
        print(row)

# Determinan
def determinant(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    return (a*(e*i - f*h)
            - b*(d*i - f*g)
            + c*(d*h - e*g))

#Matriks kofaktor
def cofactor_matrix(M):
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]

    return [
        [(e*i - f*h), -(d*i - f*g),  (d*h - e*g)],
        [-(b*i - c*h), (a*i - c*g), -(a*h - b*g)],
        [(b*f - c*e), -(a*f - c*d),  (a*e - b*d)]
    ]

# Transpose (Adjoin)
def transpose(M):
    return [[M[j][i] for j in range(3)] for i in range(3)]

# Format pecahan a/b yang disederhanakan
def simplify_fraction(num, den):
    if den < 0:
        num = -num
        den = -den

    hasil = fpb(num, den)
    num //= hasil
    den //= hasil

    if den == 1:
        return str(num)
    return f"{num}/{den}"

# Mencari invers
def inverse_matrix(M):
    det = determinant(M)
    if det == 0:
        return None, det

    cof = cofactor_matrix(M)
    adj = transpose(cof)

    inv = []
    for i in range(3):
        row = []
        for j in range(3):
            row.append(simplify_fraction(adj[i][j], det))
        inv.append(row)

    return inv, det

# Program utama
def main():
    A = input_matrix()
    print("\nMatriks A:")
    print_matrix(A)

    inv, det = inverse_matrix(A)

    print(f"\nDeterminan = {det}")

    if inv is None:
        print("Matriks tidak memiliki invers (determinan = 0).")
    else:
        print("\nInvers Matriks (format a/b):")
        for row in inv:
            print(row)

# Jalankan program
main()