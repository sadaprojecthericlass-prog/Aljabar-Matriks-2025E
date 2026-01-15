#Nama anggota:
#Aulia Mayza Widianto (131)
#Dalilah Putri Rahma (239)
#Maydian Ratu Valencia (121)

def trace_3x3(matrix):
    #memastikan ukurannyq
    if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
        raise ValueError("Matriks harus 3x3.")
    
    return matrix[0][0] + matrix[1][1] + matrix[2][2]

#membuat matriks dri inpuy user
matrix = []
print("Masukkan elemen matriks 3x3:")
for i in range(3):
    row = []
    for j in range(3):
        val = int(input(f"Elemen baris {i+1}, kolom {j+1}: "))
        row.append(val)
    matrix.append(row)
print("\n".join(str(i) for i in matrix))
print("Trace:", trace_3x3(matrix))