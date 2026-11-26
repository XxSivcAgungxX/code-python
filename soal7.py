print("Menu Minuman:")
print("1. Es Teh")
print("2. Es Jeruk")
print("3. Kopi")
print("4. Susu")

bulan = input("\nPilihlah Minuman Dari Menu Tersebut! : ")

match bulan:
    case "1":
        print("Es Teh")
        print("Harga: Rp5.000")
    case "2":
        print("Es Jeruk")
        print("Harga: Rp7.000")
    case "3":
        print("Kopi")
        print("Harga: Rp8.000")
    case "4":
        print("Susu")
        print("Harga: Rp6.000")
    case _:
        print("Menu Tidak Tersedia!")