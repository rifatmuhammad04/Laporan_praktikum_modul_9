daftar = input().split(", ")
tambah = input()
dibeli = input()

daftar.append(tambah)

if dibeli in daftar:
    daftar.remove(dibeli)
else:
    print(dibeli, "tidak ada di daftar")

print("Daftar belanja :", daftar)
print("Jumlah barang :", len(daftar))