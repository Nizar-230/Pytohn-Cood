def bookingFilm() :
    print("===SELAMAT DATANG DI CINEMA XXI===")
    print("===SILAHKAN LOGIN TERLEBIH DAHULU===")
    user = input("Masukan email anda : ")
    password = input("Masukan kata sandi anda : ")
    daftar_film = [("1.The Running Man", 80000),
                    ("2.Wicked: For God: 70K", 70000), 
                    ("3.Zootopia2: ", 65000),
                    ("4.Superman 2025", 86000), 
                    ("5.Mission Impposibble", 72000), 
                   ("6.Frakier Day ", 91000)
                   ]

    if user == "Nizar234@gmail.com" and password == "123456789" :
        if len(password) <= 8 :
             print("Password kamu terlalu pendek minimal 8 karakter")
        else :
            print("Login berhasil!")
            print("Pilih Film yang Anda Tonton!")
            for f, h in daftar_film :
                print(f"{f} dengan Harga {h}")
            pilihan_film = input("Masukan pilihan film kamu : ")

            for f, h in daftar_film :
                if pilihan_film.lower() in f.lower() :
                    print(f"Selamat menonton {f}!")
                    break
            else:
                print("Daftar film yang kamu cari tidak ada!")
    else : 
        print("Kamu memasukan Email atau Akun salah!")
 
bookingFilm()