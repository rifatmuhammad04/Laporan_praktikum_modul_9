n = int(input())
stok = {}

for i in range(n):
    barang, jumlah = input().split()
    stok[barang] = int(jumlah)

m = int(input())
hasil = []

for i in range(m):
    barang, jumlah = input().split()
    jumlah = int(jumlah)

    if barang not in stok:
        hasil.append(f"Barang {barang} tidak ada")
    elif stok[barang] < jumlah:
        hasil.append(f"Stok {barang} tidak cukup")
    else:
        stok[barang] -= jumlah
        hasil.append(f"Terjual {barang} {jumlah}, sisa {stok[barang]}")

for h in hasil:
    print(h)

print("Stok akhir :", stok)
