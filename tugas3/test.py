hari = input ("Masukan hari:")

match hari:
    case "senin":
        print("Hari senin adalah jadwal kuliah rekayasa perangkat lunak.")
    case "selasa":
        print("Hari selasa adalah jadwal kuliah pemrograman basis data.")
    case "rabu":
        print("hari rabu adalah jadwal kuliah pemrograman dasar.")
    case "kamis":
        print("Hari kamis adalah jadwal kuliah pemrograman web.")
    case "jumat":
        print("Hari jumat adalah jadwal kuliah sistem operasi.")
    case"sabtu"|"minngu":
        print("Akhir pekan!waktu untuk beristirahat.")
    case _:
            print("Masukan hari yang valid.")
    
