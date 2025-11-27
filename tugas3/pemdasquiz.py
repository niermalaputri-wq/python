ulang = 0
while ulang < 3:
    print("\n=== CEK KONDISI KESEHATAN ===")
    nama = input("Masukkan nama pasien: ")
    sistolik = int(input("Tekanan darah sistolik (mmHg): "))
    diastolik = int(input("Tekanan darah diastolik (mmHg): "))
    nadi = int(input("Denyut nadi (bpm): "))

    print("\nHasil untuk", nama, ":")

   
    if sistolik > 180 or diastolik > 120:
        print("- Kondisi: KRISIS HIPERTENSI!")
        print("  Segera cari bantuan medis.")
    elif sistolik > 140 or diastolik > 90:
        print("- Kondisi: Hipertensi.")
        print("  Disarankan konsultasi ke dokter.")
    elif 120 <= sistolik <= 139 or 80 <= diastolik <= 89:
        print("- Kondisi: Prehipertensi.")
        print("  Jaga pola makan dan rutin olahraga.")
    elif sistolik < 120 and diastolik < 80:
        print("- Kondisi: Normal.")
        print("  Tekanan darah kamu dalam batas normal.")
    else:
        print("- Data tidak dikenali, coba cek lagi inputnya.")

   
    if nadi > 100:
        print("- Denyut nadi:", nadi, "bpm → Periksa kondisi jantung ya.")
    elif nadi < 60:
        print("- Denyut nadi:", nadi, "bpm → Cek apakah ada gejala bradikardia.")
    else:
        print("- Denyut nadi:", nadi, "bpm → Normal.")

    ulang += 1

print("\n--- Pemeriksaan selesai untuk 3 pasien ---")