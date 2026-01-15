P = (1, -2, 3)      # Titik awal
Q = (4, 1, 5)       # Titik navigasi
R = (2, 3, -1)      # Titik akhir

def vector(A, B):
    return (B[0] - A[0], B[1] - A[1], B[2] - A[2])

# a. Vektor p (P → Q)
p = vector(P, Q)

# b. Vektor q (Q → R)
q = vector(Q, R)

# c. Vektor r (P → R)
r = vector(P, R)


print(f"a. Vektor p (P -> Q) = {p}")

print(f"b. Vektor q (Q -> R) = {q}")

print(f"c. Vektor r (P -> R) = {r}\n")