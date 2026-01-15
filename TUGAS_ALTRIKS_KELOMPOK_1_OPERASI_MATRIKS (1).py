# Nama Anggota Kelompok 1:
# 1. Fitria Suci Aliya Wijayanti (25031554071)
# 2. Salsabilla Novita Rahma (25031554081)
# 3. Fasha Anandhikta Yanuara (25031554040)

# ======================================
# PROGRAM DETERMINAN MATRIKS 2x2 dan 3x3
# ======================================

# Determinan Matriks 2x2
def det_2x2(m):
    a, b = m[0]
    c, d = m[1]

    print("\nLangkah Perhitungan 2x2:")
    print("|a b| = ad - bc")
    print("|c d|")
    print(f"= ({a}×{d}) - ({b}×{c})")

    detA = a*d - b*c

    return detA

# Determinan Matriks 3x3 menggunakan Metode Sarrus
def det_3x3_sarrus(m):
    a = m

    utama = (
        a[0][0]*a[1][1]*a[2][2] +
        a[0][1]*a[1][2]*a[2][0] +
        a[0][2]*a[1][0]*a[2][1]
    )

    sekunder = (
        a[0][2]*a[1][1]*a[2][0] +
        a[0][0]*a[1][2]*a[2][1] +
        a[0][1]*a[1][0]*a[2][2]
    )

    print("\nLangkah Perhitungan Sarrus:")
    print("==Jumlah diagonal utama==")
    print(f"{a[0][0]}×{a[1][1]}×{a[2][2]} + "
          f"{a[0][1]}×{a[1][2]}×{a[2][0]} + "
          f"{a[0][2]}×{a[1][0]}×{a[2][1]} = {utama}")

    print("==Jumlah diagonal sekunder==")
    print(f"{a[0][2]}×{a[1][1]}×{a[2][0]} + "
          f"{a[0][0]}×{a[1][2]}×{a[2][1]} + "
          f"{a[0][1]}×{a[1][0]}×{a[2][2]} = {sekunder}")

    detA = utama - sekunder
    
    print("\ndet(A) = jumlah diagonal utama - jumlah diagonal sekunder")
    print(f"det(A) = {detA}")

    return detA

# Determinan Matriks 3x3 menggunakan Metode Kofaktor
def det_3x3_kofaktor(m):
    a = m

    print("\nLangkah Perhitungan Kofaktor (Ekspansi Baris Pertama):")
    print("det(A) = a11·C11 + a12·C12 + a13·C13\n")

    # Minor
    M11 = a[1][1]*a[2][2] - a[1][2]*a[2][1]
    M12 = a[1][0]*a[2][2] - a[1][2]*a[2][0]
    M13 = a[1][0]*a[2][1] - a[1][1]*a[2][0]

    print("Hitung minor:")
    print(f"M11 = ({a[1][1]}×{a[2][2]}) − ({a[1][2]}×{a[2][1]}) = {M11}")
    print(f"M12 = ({a[1][0]}×{a[2][2]}) − ({a[1][2]}×{a[2][0]}) = {M12}")
    print(f"M13 = ({a[1][0]}×{a[2][1]}) − ({a[1][1]}×{a[2][0]}) = {M13}\n")

    print("Tentukan kofaktor:")
    print(f"C11 =  (+) M11 = {M11}")
    print(f"C12 =  (−) M12 = {-M12}")
    print(f"C13 =  (+) M13 = {M13}\n")

    C11 =  M11
    C12 = -M12
    C13 =  M13

    detA = a[0][0]*C11 + a[0][1]*C12 + a[0][2]*C13

    print("Substitusi ke rumus determinan:")
    print(f"det(A) = {a[0][0]}×{C11} + {a[0][1]}×{C12} + {a[0][2]}×{C13}")
    print(f"det(A) = {detA}")

    return detA

# PROGRAM UTAMA
while True:
    print("\nPROGRAM DETERMINAN MATRIKS")
    print("1. Determinan 2x2")
    print("2. Determinan 3x3 (Sarrus)")
    print("3. Determinan 3x3 (Kofaktor)")
    print("0. Keluar")

    pilihan = int(input("Pilih metode (0/1/2/3): "))

    if pilihan == 0:
        print("Program selesai.")
        break

    elif pilihan == 1:
        m = [
            list(map(int, input("Baris 1: ").split())),
            list(map(int, input("Baris 2: ").split()))
        ]
        hasil = det_2x2(m)

    elif pilihan == 2:
        m = [
            list(map(int, input("Baris 1: ").split())),
            list(map(int, input("Baris 2: ").split())),
            list(map(int, input("Baris 3: ").split()))
        ]
        hasil = det_3x3_sarrus(m)

    elif pilihan == 3:
        m = [
            list(map(int, input("Baris 1: ").split())),
            list(map(int, input("Baris 2: ").split())),
            list(map(int, input("Baris 3: ").split()))
        ]
        hasil = det_3x3_kofaktor(m)

    else:
        print("Pilihan tidak valid.")
        continue

    print("\nDeterminan =", hasil)
