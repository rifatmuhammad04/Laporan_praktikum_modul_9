nilai = [int(x) for x in input().split()]
nilai.sort()

print("Nilai urut :", nilai)
print("Tertinggi :", max(nilai))
print("Terendah :", min(nilai))
print(f"Rata-rata : {sum(nilai) / len(nilai):.2f}")