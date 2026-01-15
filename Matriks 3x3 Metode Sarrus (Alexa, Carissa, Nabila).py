#MENCARI DETERMINANT MATRIKS 3X3 MENGGUNAKAN METODE SARRUS
# Carissa Regina P.Y (149)
# Alexa Azzahra P. (024)
# Nabila Putri M. (172)

A = [
    [-2, 4, -5], #BARIS 1 | Python 0
    [1, 2, -7], #BARIS 2  | Python 1
    [-1, 4, -8] #BARIS 3  | Python 2
]

a, b, c = A[0]
d, e, f = A[1]
g, h, i = A[2]

# a, b, c | a, b
# d, e, f | d, e
# g, h, i | g, h

DA1 = a * e * i
DA2 = b * f * g
DA3 = c * d * h

DB1 = g * e * c
DB2 = h * f * a
DB3 = i * d * b

Det_A = (DA1 + DA2 + DA3) - (DB1 + DB2 + DB3)

print(A[0])
print(A[1])
print(A[2])
print('\nDet(A) =', Det_A)