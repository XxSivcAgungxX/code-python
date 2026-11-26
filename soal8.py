print("Pilih Kategori Ujian:")
print("1 = Teori")
print("2 = Praktik")

ujian = input("\nPilihlah Kategori Anda: ")
nilai = int(input("\nMasukan Nilai Anda: "))

match ujian:
    case '1':
        if nilai >= 75:
            print("\nKategori: Teori")
            print("Selamat, Anda LULUS")
        else:
            print("\nKategori: Teori")
            print("Maaf, Anda Belum LULUS")
    case '2':
        if nilai >= 75:
            print("\nKategori: Praktik")
            print("Selamat, Anda LULUS")
        else:
            print("\nKategori: Praktik")
            print("Maaf, Anda Belum LULUS")
    case _:
        print("Kategori Ujian Tidak Valid")