print("Nama Bulan")
print("1. Januari")
print("2. Febuari")
print("3. Maret")
print("4. April")
print("5. Mei")
print("6. Juni")

bulan = input("\nMasukan Nomor Salah Satu Bulan Menggunakan Nomor(1-6): ")

match bulan:
    case "1":
        print("Januari")
    case "2":
        print("Febuari")
    case "3":
        print("Maret")
    case "4":
        print("April")
    case "5":
        print("Mei")
    case "6":
        print("Juni")
    case _:
        print("Bulan Tidak Tersedia")