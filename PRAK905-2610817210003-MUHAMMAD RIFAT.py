n = int(input())
stok = {}

for i in range(n):
    barang, jumlah = input().split()
    stok[barang] = int(jumlah)

m = int(input())

for i in range(m):
    barang, jumlah = input().split()
    jumlah = int(jumlah)

    if barang not in stok:
        print("Barang", barang, "tidak ada")
    elif stok[barang] < jumlah:
        print("Stok", barang, "tidak cukup")
    else:
        stok[barang] -= jumlah
        print(f"Terjual {barang} {jumlah}, sisa {stok[barang]}")

print("Stok akhir :", stok)