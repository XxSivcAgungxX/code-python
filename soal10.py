usia = int(input("Masukan Usia Anda: "))

if usia >= 17:
    print("\nAnda Layak Umur!")
    print("\nGenre Film")
    print("1. Horror")
    print("2. Komedi")
    print("3. Keluarga")
    print("4. Aksi")
    film = input("\nPilihlah Genre Film Yang Anda Inginkan!(1/2/3/4) : ")
    match film:
        case "1":
            print("\nHorror!")
            genre = input("Film Horror Indonesia/Luar Negeri? (in/ln) : ").lower()
            match genre:
                case "in":
                    print("\nFilm Horror Indonesia!")
                case "ln":
                    print("\nFilm Horror Luar Negeri!")
        case "2":
            print("\nKomedi!")
            genre = input("Film Komedi Indonesia/Luar Negeri? (in/ln) : ").lower()
            match genre:
                case "in":
                    print("\nFilm Komedi Indonesia!")
                case "ln":
                    print("\nFilm Komedi Luar Negeri!")                   
        case "3":
            print("\nKeluarga!")
            genre = input("Film Aksi Indonesia/Luar Negeri? (in/ln) : ").lower()
            match genre:
                case "in":
                    print("\nFilm Keluarga Indonesia!")
                case "ln":
                    print("\nFilm Keluarga Luar Negeri!")         
        case "4":
            print("\nAksi!")
            genre = input("Film Aksi Indonesia/Luar Negeri? (hw/in/bw) : ").lower()
            match genre:
                case "hw":
                    print("\nFilm Aksi Hollywood!")
                case "in":
                    print("\nFilm Aksi Indonesia!")
                case "bw":
                    print("\nFilm Aksi Bollywood!")
        case _:
            print("\nGenre Tidak Tersedia!")
    print("Selamat Menyaksikan")

else:
    print("Anda Belum Dewasa!")
    print("\nGenre Film")
    print("1. 2Dimensi")
    print("2. 3Dimensi")

    film = input("\nPilihlah Genre Film Yang Anda Inginkan!(1/2/3/4) : ")
    match film:
            case "1":
                print("\n2D Film!")
                genre = input("Film 2D Naruto/One Piece? (n/op) : ").lower()
                match genre:
                    case "n":
                        print("\nFilm Naruto!")
                    case "op":
                        print("\nFilm One Piece!")   
            case "2":
                print("\n3D Film!")
                genre = input("Film 3D Nemo/Kung Fu Panda? (n/kfp) : ").lower()
                match genre:
                    case "n":
                        print("\nFilm Nemo Indonesia!")
                    case "kfp":
                        print("\nFilm Kung Fu Panda!")                   
            case _:
                print("\nGenre Tidak Tersedia!")
    print("Selamat Menyaksikan")