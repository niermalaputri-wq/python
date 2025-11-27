# Program: Rekomendasi Asupan Air Harian
# Dibuat oleh: [Nama Kamu]
# Deskripsi: Menghitung rekomendasi air harian berdasarkan usia, jenis kelamin, aktivitas, dan kondisi kesehatan.

print("=== PROGRAM REKOMENDASI AIR HARIAN ===")

try:
    usia = int(input("Masukkan usia (tahun): "))

    # Jika usia di bawah 3 tahun
    if usia < 3:
        print("Rekomendasi: Masih diberi ASI, tidak perlu perhitungan tambahan.")
        exit()

    jenis_kelamin = input("Masukkan jenis kelamin (l/p): ").lower()
    aktivitas = input("Masukkan tingkat aktivitas (sedentari/ringan/sedang/berat/atlet): ").lower()
    kondisi = input("Masukkan kondisi kesehatan (tidak ada/hamil/menyusui/demam/ginjal/jantung): ").lower()

    # Validasi input jenis kelamin
    if jenis_kelamin not in ['l', 'p']:
        print("❌ Error: Jenis kelamin harus 'l' (laki-laki) atau 'p' (perempuan).")
        exit()

    # Tentukan rekomendasi dasar
    if 3 <= usia <= 18:
        rekomendasi_dasar = 1.6 if jenis_kelamin == 'l' else 1.4
    elif 18 < usia < 65:
        rekomendasi_dasar = 2.5 if jenis_kelamin == 'l' else 2.0
    else:
        rekomendasi_dasar = 2.0 if jenis_kelamin == 'l' else 1.8

    # Tambahan aktivitas
    if aktivitas == "sedentari":
        tambahan_aktivitas = 0.0
    elif aktivitas == "ringan":
        tambahan_aktivitas = 0.3
    elif aktivitas == "sedang":
        tambahan_aktivitas = 0.5
    elif aktivitas == "berat":
        tambahan_aktivitas = 0.8
    elif aktivitas == "atlet":
        tambahan_aktivitas = 1.0
    else:
        print("❌ Error: Aktivitas tidak valid! Gunakan: sedentari/ringan/sedang/berat/atlet.")
        exit()

    # Tambahan kondisi kesehatan
    if kondisi == "tidak ada":
        tambahan_kondisi = 0.0
    elif kondisi in ["hamil", "menyusui"]:
        tambahan_kondisi = 0.5
    elif kondisi == "demam":
        tambahan_kondisi = 0.7
    elif kondisi == "ginjal":
        tambahan_kondisi = -0.3
    elif kondisi == "jantung":
        tambahan_kondisi = -0.2
    else:
        print("❌ Error: Kondisi tidak valid! Gunakan: tidak ada/hamil/menyusui/demam/ginjal/jantung.")
        exit()

    # Hitung total rekomendasi
    total = rekomendasi_dasar + tambahan_aktivitas + tambahan_kondisi

    print("\n=== HASIL REKOMENDASI ===")
    print(f"Usia              : {usia} tahun")
    print(f"Jenis kelamin     : {'Laki-laki' if jenis_kelamin == 'l' else 'Perempuan'}")
    print(f"Tingkat aktivitas : {aktivitas.capitalize()}")
    print(f"Kondisi kesehatan : {kondisi.capitalize()}")
    print("------------------------------------")
    print(f"Rekomendasi air harian: {total:.1f} liter/hari 💧")

except ValueError:
    print("❌ Error: Usia harus berupa angka!")
