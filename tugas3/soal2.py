# Program menghitung rata-rata nilai 5 mahasiswa

total_nilai = 0

# Meminta input nilai 5 mahasiswa
for i in range(1, 6):
    nilai = float(input(f"Masukkan nilai mahasiswa ke-{i}: "))
    total_nilai += nilai

# Menghitung rata-rata
rata_rata = total_nilai / 5

# Menampilkan hasil
print(f"\nRata-rata nilai: {rata_rata:.2f}")

# Mengecek apakah lulus atau tidak
if rata_rata >= 60:
    print("Lulus")
else:
    print("Tidak Lulus")
