# Fungsi input matriks
def input_matriks(baris, kolom):
    matriks = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            nilai = int(input(f"Masukkan elemen [{i}][{j}]: "))
            row.append(nilai)
        matriks.append(row)
    return matriks

# Fungsi tampil matriks
def tampil(m):
    for row in m:
        print(row)

# Penjumlahan matriks
def tambah(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        hasil.append(row)
    return hasil

# Pengurangan matriks
def kurang(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        hasil.append(row)
    return hasil

# Perkalian matriks
def kali(A, B):
    hasil = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        hasil.append(row)
    return hasil

# ====== MAIN PROGRAM ======
print("=== Input Matriks A ===")
baris = int(input("Jumlah baris: "))
kolom = int(input("Jumlah kolom: "))
A = input_matriks(baris, kolom)

print("\n=== Input Matriks B ===")
B = input_matriks(baris, kolom)

print("\nMatriks A:")
tampil(A)

print("Matriks B:")
tampil(B)

# Penjumlahan
print("\nHasil Penjumlahan:")
tampil(tambah(A, B))

# Pengurangan
print("\nHasil Pengurangan:")
tampil(kurang(A, B))

# Perkalian (cek syarat dulu)
if len(A[0]) == len(B):
    print("\nHasil Perkalian:")
    tampil(kali(A, B))
else:
    print("\nPerkalian tidak bisa (kolom A ≠ baris B)")