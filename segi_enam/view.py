import os

from segi_enam import core

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Enam")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan Opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            sisi: float = float(input("Sisi: "))
            match pilihan:
                case 1:
                    print(f"Keliling Segi Enam = {core.hitung_keliling(sisi)}")  
                case 2:
                    print(f"Luas Segi Enam = {core.hitung_luas(sisi)}")
                case _:
                    print("Pilihan Tidak Sesuai. Silahkan Ulangi Lagi.")