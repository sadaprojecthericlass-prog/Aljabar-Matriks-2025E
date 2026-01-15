class main:
    def __init__(self):
        self.row = 0
        self.col = 0
        self.scal = 0 
        self.matrix = [] 

    def creatematrix(self):
        self.row = int(input("Masukkan jumlah baris: ")) 
        self.col = int(input("Masukkan Jumlah Kolom: ")) 
        self.scal = int(input("Masukkan skalar: ")) 

        for i in range(self.row): 
            baris = []
            print(f"Masukkan baris {i+1} ({self.col} angka, pisah spasi): ", end="")  
            baris_input = input().strip().split() 
            for j in range(self.col): #3
                value = int(baris_input[j])
                baris.append(value)
            self.matrix.append(baris)
        return self.matrix
    
    def matrixscal(self): 
        for i in range(self.row): 
            for j in range(self.col): 
                self.matrix[i][j] *= self.scal 
        return self.matrix

matrix = main()
hasil = matrix.creatematrix()

print("Matrix awal:")
for i in hasil:
    print(i)

hasil_skal = matrix.matrixscal()
print(f"\nHasil matrix x {matrix.scal}:")
for i in hasil_skal:
    print(i)

# Mochammad Fawwaz Muslih | 25031554126
# Faris RIky Pratama | 2031554176
# Muhammad Alvian Alpha Romeo | 2031554080