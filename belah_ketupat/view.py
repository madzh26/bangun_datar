import os

from belah_ketupat import core

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
    
        pilihan: int = int(input("Masukkan Opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            d1 = float(input("Diagonal 1: "))
            d2 = float(input("Diagonal 2: "))
            match pilihan:
                case 1:
                    print(f"Keliling Belah Ketupat = {core.hitung_keliling(d1, d2)}")
                case 2:
                    print(f"Luas Belah Ketupat = {core.hitung_luas(d1, d2)}")
                case _:
                    print("Pilihan Tidak Sesuai. Silahkan Ulangi Lagi.")