n = int(input())
stok = {}

for i in range(n):
    barang, jumlah = input().split()
    stok[barang] = int(jumlah)

cari = input()

for barang in stok:
    print(barang, ":", stok[barang])

if cari in stok:
    print("Stok", cari, "saat ini :", stok[cari])
else:
    print("Barang", cari, "tidak ada di gudang")
