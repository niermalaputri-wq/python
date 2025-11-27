nama = input("masukan nama: ")
umur = int(input("masukan umur: "))
status = input("status: ")

hasil= "semoga samawa dan segera memiliki ketrunan" if status == "menikah" and umur > 20  else "segeralah menikah"
print(hasil)