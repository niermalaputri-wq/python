usia = int(input("masukan umur: "))
jenis_kelamin = input("jenis kelamin: (P/L)")

if (usia < 18 and jenis_kelamin == "L"):
    print ("Rekomendasi asupan air: 1.6 liter")
elif (jenis_kelamin == "P"):
    print ("Rekomendasi asupan air: 1.4 liter")
elif (usia >= 18 and usia <= 64 and jenis_kelamin == "L"):
    print("Rekomendasi asupan air: 2.5 liter")
elif (usia >= 18 and usia <= 64 and jenis_kelamin == "P"):
    print("Rekomendasi air 2.0 liter")
elif (usia >=65 and jenis_kelamin == "L"):
    print("Rekomendasi asupan air : 2.0 liter")
elif (usia >= 65 and jenis_kelamin =="P"):
    print("Rekomendasi asupan air : 1.8 liter")
else:
    print ("Input salah!")

