print("="*30)
print("    APLIKASI KASIR SEDERHANA      ")
print("="*30)
print("Menu yang tersedia:")
print("1. nasi goreng - Rp.15.000")
print("2. mie ayam - Rp. 10.000")
print("3.es teh - Rp. 3.000")
print("kopi susu - Rp. 5.000")

total = 0

while True:
    pilihan = int(input("pilih menu(1-4): "))
    
    if pilihan == 1:
        harga = 15.000
        menu = "nasi goreng"
    elif pilihan ==2:
        harga = 10.000
        menu = "mie ayam"
    elif pilihan == 3:
        harga = 3.000
        menu = "es teh"
    elif pilihan == 4:
        harga = 5.000
        menu = "kopi susu"
    else:
        print("pilihan tidak valid!")
        continue
    jumlah= float(input("jumlah pesanan:  "))
    subtotal= float(harga * jumlah)
    print(f"{menu}  x  {jumlah} = Rp {subtotal}")

    print(f"\ntotal belanja: Rp {subtotal}")
    bayar = int(input("uang dibayar: Rp "))
    kembalian = bayar - total
    print("kembalian: Rp",kembalian)
    print("\nterima kasih telah berbelanja!")

    lagi = input("tambah pesanan lain? (y/n)  ").lower()
    if lagi == 'n':
        break