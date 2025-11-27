nama = input("Masukan nama: ")
usia = int(input("Masukkan umur: "))
jenis_kelamin = input("Masukkan jenis kelamin (P/L): ")

print("\nTingkat Aktivitas Fisik:")
print("1. Sedentari (jarang olahraga)")
print("2. Ringan (1-3x/minggu)")
print("3. Sedang (3-5x/minggu)")
print("4. Berat (6-7x/minggu)")
print("5. Atlet (latihan intensif)")

# Boleh dikosongkan (default 1)
input_aktivitas = input("Pilih tingkat aktivitas (1-5):")
if input_aktivitas.strip() == "":
    aktivitas = 1
else:
    try:
        aktivitas = int(input_aktivitas)
        if aktivitas < 1 or aktivitas > 5:
            print("Input aktivitas tidak valid!")
            aktivitas = 1
    except ValueError:
        print("Input aktivitas tidak valid!")
        aktivitas = 1

print("\nKondisi Kesehatan Khusus:")
print("1. Tidak ada")
print("2. Hamil/Menyusui")
print("3. Demam/Infeksi")
print("4. Penyakit Ginjal")
print("5. Penyakit Jantung")

# Boleh dikosongkan (default 1)
input_kondisi = input("Pilih kondisi (1-5):")
if input_kondisi.strip() == "":
    kondisi = 1
else:
    try:
        kondisi = int(input_kondisi)
        if kondisi < 1 or kondisi > 5:
            print("Input kondisi tidak valid!")
            kondisi = 1
    except ValueError:
        print("Input kondisi tidak valid!")
        kondisi = 1


if usia < 18 and jenis_kelamin == "L":
    rekomendasi = 1.6
elif usia < 18 and jenis_kelamin == "P":
    rekomendasi = 1.4
elif usia >= 18 and usia <= 64 and jenis_kelamin == "L":
    rekomendasi = 2.5
elif usia >= 18 and usia <= 64 and jenis_kelamin == "P":
    rekomendasi = 2.0
elif usia >= 65 and jenis_kelamin == "L":
    rekomendasi = 2.0
elif usia >= 65 and jenis_kelamin == "P":
    rekomendasi = 1.8
else:
    print("Input usia atau jenis kelamin salah!")
    rekomendasi = 0


if aktivitas == 1:
    tambahan_aktivitas = 0.0
elif aktivitas == 2:
    tambahan_aktivitas = 0.3
elif aktivitas == 3:
    tambahan_aktivitas = 0.5
elif aktivitas == 4:
    tambahan_aktivitas = 0.8
elif aktivitas == 5:
    tambahan_aktivitas = 1.0
else:
    print("Input aktivitas tidak valid!")
    tambahan_aktivitas = 0

if kondisi == 1:
    tambahan_kondisi = 0.0
elif kondisi == 2:
    tambahan_kondisi = 0.5
elif kondisi == 3:
    tambahan_kondisi = 0.7
elif kondisi == 4:
    tambahan_kondisi = -0.3
elif kondisi == 5:
    tambahan_kondisi = -0.2
else:
    print("Input kondisi tidak valid!")
    tambahan_kondisi = 0

total = rekomendasi + tambahan_aktivitas + tambahan_kondisi

print("\n=== HASIL REKOMENDASI ASUPAN AIR ===")
print(f"Nama: {nama}")
print(f"Usia: {usia} tahun")
print(f"Jenis kelamin: {'Laki-laki' if jenis_kelamin == 'L' else 'Perempuan'}")
print(f"Rekomendasi dasar: {rekomendasi:.1f} liter")
print(f"Tambahan dari aktivitas: {tambahan_aktivitas:+.1f} liter")
print(f"Pengaruh kondisi kesehatan: {tambahan_kondisi:+.1f} liter")
print(f"Total rekomendasi: {total:.1f} liter/hari")