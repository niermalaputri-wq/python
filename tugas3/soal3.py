# Program menghitung total pendapatan kedai burger selama 5 hari

harga_burger = 25000       # harga satu burger
burger_terjual = 10        # hari pertama
total_pendapatan = 0

# Perulangan selama 5 hari
for hari in range(1, 6):
    pendapatan_hari = burger_terjual * harga_burger
    print(f"Hari ke-{hari}: Terjual {burger_terjual} burger, Pendapatan = Rp{pendapatan_hari:,}")
    
    total_pendapatan += pendapatan_hari
    burger_terjual += 2   # bertambah 2 setiap hari

# Setelah 5 hari
print(f"\nTotal pendapatan selama 5 hari = Rp{total_pendapatan:,}")
