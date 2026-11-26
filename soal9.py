print("Jenis Pelanggan:")
print("1 = Member")
print("2 = Non Member")

member = input("\nApakah Anda Member?(1/2): ")

match member:
    case '1':
        print("\nAnda Adalah Member!")
        nominal = int(input("Masukan Nominal Belanjaan Anda: "))
        if nominal >= 100000:
            diskon = nominal * 0.1
            total = nominal - diskon
            print("Anda Mendapat Diskon 10%!")
            print(f"Total Belanja: {total}%")
        else:
            print(f"Total Belanjaan Anda: {nominal}")
    case '2':
        print("\nAnda Bukan Member!")
        nominal = int(input("Masukan Nominal Belanjaan Anda: "))
        if nominal >= 100000:
            diskon = nominal * 0.05
            total = nominal - diskon
            print("Anda Mendapat Diskon 5%!")
            print(f"Total Belanja: {total}%")
        else:
            print(f"Total Belanjaan Anda: {nominal}")